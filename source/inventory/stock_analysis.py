# INV-05 - Batch Expiry Tracking and Stock Rotation
# Abhinajan (an414)

import re
from dataclasses import dataclass
from datetime import date
from decimal import Decimal, ROUND_CEILING

@dataclass(frozen = True)
class BatchExpiry:
    # stores the expiry information for a stock batch
    barcode: str
    batch_id: str
    delivery_reference: str
    expiry_date: date | None
    status: str
    days_until_expiry: int | None
    warning: str | None

@dataclass(frozen = True)
class AffectedReservation:
    barcode: str
    trolley_id: str
    batch_id: str
    delivery_reference: str
    quantity: int
    status: str


@dataclass(frozen = True)
class StockExpiryReport:
    barcode: str
    is_perishable: bool
    total_stock: int
    usable_stock: int
    unusable_stock: int
    reserved_stock: int
    available_stock: int
    affected_reservations: tuple[AffectedReservation, ...]
    warnings: tuple[str, ...]


@dataclass(frozen = True)
class StockAvailability:
    barcode: str
    current_status: str
    projected_status: str
    physical_stock: int
    reserved_stock: int
    unusable_stock: int
    available_stock: int
    critical_threshold: int
    reorder_threshold: int
    expected_incoming: int
    expected_demand: int
    projected_available_stock: int
    projected_shortfall: int
    warnings: tuple[str, ...]

@dataclass(frozen = True)
class RestockRecommendation:
    barcode: str
    available_stock: int
    lead_time_demand: int
    safety_stock: int
    expected_incoming: int
    target_stock: int
    required_quantity: int
    minimum_order_quantity: int
    remaining_capacity: int
    recommended_quantity: int
    status: str
    warning: str | None


class StockAnalysis:

    def __init__(self, catalogue):
        self.catalogue = catalogue

    def _classify_batch(self, product, batch, today, warning_days):
        # identify batches without an expiry date
        if batch.expiry_date is None:
            days = None

            if product.expiry_required or product.is_perishable:
                status = "MISSING_EXPIRY"
                warning = "Required expiry date is missing"
            else:
                status = "NON_PERISHABLE"
                warning = None

        else:
            # validate the stored expiry date
            if type(batch.expiry_date) is not date:
                raise ValueError("Invalid expiry date")

            days = (batch.expiry_date - today).days

            # classify the batch based on its remaining shelf life
            if days < 0:
                status = "EXPIRED"
                warning = "Batch has expired"

            elif days <= warning_days:
                status = "APPROACHING_EXPIRY"
                warning = "Batch is approaching expiry"

            else:
                status = "VALID"
                warning = None

        return BatchExpiry(
            barcode = batch.barcode,
            batch_id = batch.batch_id,
            delivery_reference = batch.delivery_reference,
            expiry_date = batch.expiry_date,
            status = status,
            days_until_expiry = days,
            warning = warning
        )

    # retrieve expiry information for all batches of a product
    def get_expiry_statuses(
        self, barcode, warning_days = 3, as_of = None
    ):
        batches = self.catalogue.get_batches(barcode)
        product = self.catalogue.get_product(barcode)

        if type(warning_days) is not int or warning_days < 0:
            raise ValueError("Invalid expiry warning period")

        today = date.today() if as_of is None else as_of

        if type(today) is not date:
            raise ValueError("Invalid analysis date")

        return tuple(
            self._classify_batch(
                product, batch, today, warning_days
            )
            for batch in batches
        )

    # retrieve expiry information for a specific batch identifier
    def get_batch_expiry(
        self, barcode, batch_id, warning_days = 3, as_of = None
    ):
        if (
            not isinstance(batch_id, str)
            or not re.fullmatch(
                r"[A-Za-z0-9][A-Za-z0-9_-]*", batch_id.strip()
            )
        ):
            raise ValueError("Invalid batch identifier")

        results = tuple(
            result
            for result in self.get_expiry_statuses(
                barcode, warning_days, as_of
            )
            if result.batch_id == batch_id.strip()
        )

        if not results:
            raise ValueError("Batch not found")

        return results

    def _batch_quantities(self, product, batch, status):
        # expired, inactive or untracked required stock is unusable
        if not product.active or status in (
            "EXPIRED", "MISSING_EXPIRY"
        ):
            return 0, 0

        # usable stock excludes damaged units
        usable = max(
            0, batch.quantity - batch.damaged_quantity
        )

        # available stock excludes reserved units
        available = max(
            0, usable - batch.reserved_quantity
        )

        return usable, available

    # INV-05 - retrieve eligible batches in FEFO order
    def get_rotation_batches(self, barcode, as_of = None):

        statuses = {
            result.delivery_reference: result.status
            for result in self.get_expiry_statuses(
                barcode, as_of = as_of
            )
        }

        product = self.catalogue.get_product(barcode)
        eligible = []

        for batch in self.catalogue.get_batches(barcode):

            _, available = self._batch_quantities(
                product, batch,
                statuses[batch.delivery_reference]
            )

            if available > 0:
                eligible.append(batch)

        # prioritise the earliest expiry date
        return tuple(sorted(
            eligible,
            key = lambda batch: (
                batch.expiry_date is None,
                batch.expiry_date or date.max,
                batch.received_at,
                batch.delivery_reference
            )
        ))

    def _affected_reservations(self, barcode, statuses):

        affected = []

        for reservation in self.catalogue.get_reservations(barcode):

            for reference, quantity in reservation.allocations:

                result = statuses.get(reference)

                if result is not None and result.status in (
                    "EXPIRED", "MISSING_EXPIRY"
                ):
                    affected.append(
                        AffectedReservation(
                            barcode = barcode,
                            trolley_id = reservation.trolley_id,
                            batch_id = result.batch_id,
                            delivery_reference = reference,
                            quantity = quantity,
                            status = result.status
                        )
                    )

        return tuple(affected)

    def get_affected_reservations(self, barcode, as_of = None):

        statuses = {
            result.delivery_reference: result
            for result in self.get_expiry_statuses(
                barcode, as_of = as_of
            )
        }

        return self._affected_reservations(barcode, statuses)

    # generate a product expiry and stock report
    def get_expiry_report(
        self, barcode, warning_days = 3, as_of = None
    ):
        statuses = {
            result.delivery_reference: result
            for result in self.get_expiry_statuses(
                barcode, warning_days, as_of
            )
        }

        product = self.catalogue.get_product(barcode)

        total = 0
        usable = 0
        available = 0
        reserved = 0
        warnings = []

        for batch in self.catalogue.get_batches(barcode):

            result = statuses[batch.delivery_reference]

            batch_usable, batch_available = self._batch_quantities(
                product, batch, result.status
            )

            total += batch.quantity
            usable += batch_usable
            available += batch_available
            reserved += batch.reserved_quantity

            if result.warning is not None:
                warnings.append(
                    f"{batch.delivery_reference}: {result.warning}"
                )

        affected = self._affected_reservations(barcode, statuses)

        if affected:
            warnings.append("Reservations affected by expiry")

        if not product.active:
            warnings.append("Product is inactive")

        return StockExpiryReport(
            barcode = barcode,
            is_perishable = product.is_perishable,
            total_stock = total,
            usable_stock = usable,
            unusable_stock = total - usable,
            reserved_stock = reserved,
            available_stock = available,
            affected_reservations = affected,
            warnings = tuple(warnings)
        )

    # INV-06 - validate current inventory information
    def _validate_stock_information(self, product, batches):

        if type(product.max_stock) is not int or product.max_stock <= 0:
            raise ValueError("Invalid maximum stock capacity")

        if (
            type(product.stock) is not int
            or type(product.reserved_stock) is not int
            or not 0 <= product.reserved_stock <= product.stock
            or product.stock > product.max_stock
        ):
            raise ValueError("Invalid product stock information")

        total = 0
        reserved = 0

        for batch in batches:

            quantities = (
                batch.quantity,
                batch.reserved_quantity,
                batch.damaged_quantity
            )

            if any(
                type(value) is not int or value < 0
                for value in quantities
            ):
                raise ValueError("Invalid batch stock information")

            if batch.reserved_quantity + batch.damaged_quantity > batch.quantity:
                raise ValueError("Invalid batch stock allocation")

            total += batch.quantity
            reserved += batch.reserved_quantity

        if total != product.stock or reserved != product.reserved_stock:
            raise ValueError("Inconsistent inventory records")

    # determine valid critical and reorder thresholds
    def _validate_thresholds(
        self, product, critical_threshold, reorder_threshold
    ):

        if reorder_threshold is None:
            reorder_threshold = max(
                1, (product.max_stock + 3) // 4
            )

        if (
            type(reorder_threshold) is not int
            or not 1 <= reorder_threshold <= product.max_stock
        ):
            raise ValueError("Invalid reorder threshold")

        if critical_threshold is None:
            critical_threshold = min(
                product.max_stock // 10,
                reorder_threshold - 1
            )

        if (
            type(critical_threshold) is not int
            or not 0 <= critical_threshold < reorder_threshold
        ):
            raise ValueError("Invalid critical stock threshold")

        return critical_threshold, reorder_threshold

    def _classify_availability(
        self, quantity, critical_threshold, reorder_threshold, active
    ):

        if not active:
            return "INACTIVE"

        if quantity == 0:
            return "OUT_OF_STOCK"

        if quantity <= critical_threshold:
            return "CRITICALLY_LOW"

        if quantity < reorder_threshold:
            return "BELOW_REORDER_THRESHOLD"

        return "SUFFICIENT"

    # analyse current and projected stock availability
    def get_stock_availability(
        self,
        barcode,
        critical_threshold = None,
        reorder_threshold = None,
        expected_incoming = 0,
        expected_demand = 0,
        as_of = None
    ):

        batches = self.catalogue.get_batches(barcode)
        product = self.catalogue.get_product(barcode)

        self._validate_stock_information(product, batches)

        critical, reorder = self._validate_thresholds(
            product, critical_threshold, reorder_threshold
        )

        if type(expected_incoming) is not int or expected_incoming < 0:
            raise ValueError("Invalid expected incoming stock")

        if type(expected_demand) is not int or expected_demand < 0:
            raise ValueError("Invalid expected demand")

        # reuse INV-05 stock calculations
        expiry_report = self.get_expiry_report(
            barcode, as_of=as_of
        )

        available = expiry_report.available_stock

        current_status = self._classify_availability(
            available, critical, reorder, product.active
        )

        # incoming stock is not currently available for purchase
        incoming = expected_incoming if product.active else 0

        forecast = available + incoming - expected_demand

        projected = max(0, forecast)
        shortfall = max(0, -forecast)

        projected_status = self._classify_availability(
            projected, critical, reorder, product.active
        )

        warnings = []

        messages = {
            "INACTIVE": "Product is inactive",
            "OUT_OF_STOCK": "Product is out of stock",
            "CRITICALLY_LOW": "Stock is critically low",
            "BELOW_REORDER_THRESHOLD": "Stock is below reorder threshold"
        }

        if current_status in messages:
            warnings.append(messages[current_status])

        if projected_status not in ("SUFFICIENT", "INACTIVE"):
            warnings.append(
                f"Projected availability: {projected_status}"
            )

        if shortfall > 0:
            warnings.append("Expected demand exceeds forecast stock")

        if projected > product.max_stock:
            warnings.append("Projected stock exceeds maximum capacity")

        if not product.active and expected_incoming > 0:
            warnings.append(
                "Incoming stock excluded for inactive product"
            )

        return StockAvailability(
            barcode = barcode,
            current_status = current_status,
            projected_status = projected_status,
            physical_stock = product.stock,
            reserved_stock = product.reserved_stock,
            unusable_stock = expiry_report.unusable_stock,
            available_stock = available,
            critical_threshold = critical,
            reorder_threshold = reorder,
            expected_incoming = expected_incoming,
            expected_demand = expected_demand,
            projected_available_stock = projected,
            projected_shortfall = shortfall,
            warnings = tuple(warnings)
        )

    # INV-09 - generate automated replenishment recommendations
    def recommend_restock(
        self, barcode, average_daily_sales, lead_time_days,
        safety_stock=0, expected_incoming=0,
        minimum_order_quantity=1, as_of=None
    ):
        batches = self.catalogue.get_batches(barcode)
        product = self.catalogue.get_product(barcode)
        self._validate_stock_information(product, batches)

        if type(average_daily_sales) not in (int, float, Decimal):
            raise ValueError("Invalid average daily sales")

        sales = Decimal(str(average_daily_sales))

        if not sales.is_finite() or sales < 0:
            raise ValueError("Invalid average daily sales")

        for value in (lead_time_days, safety_stock, expected_incoming):
            if type(value) is not int or value < 0:
                raise ValueError("Invalid replenishment information")

        if type(minimum_order_quantity) is not int or minimum_order_quantity < 1:
            raise ValueError("Invalid minimum order quantity")

        expiry_report = self.get_expiry_report(barcode, as_of=as_of)
        available = expiry_report.available_stock

        lead_time_demand = int(
            (sales * lead_time_days).to_integral_value(rounding=ROUND_CEILING)
        )

        target = lead_time_demand + safety_stock
        required = max(0, target - available - expected_incoming)

        capacity = product.max_stock - product.stock - expected_incoming
        recommended = 0
        warning = None

        if not product.active:
            status = "INACTIVE"
            warning = "Product is inactive"

        elif capacity < 0:
            status = "CONSTRAINT_CONFLICT"
            warning = "Incoming stock exceeds storage capacity"

        elif required == 0:
            status = "NO_RESTOCK_REQUIRED"

        elif max(required, minimum_order_quantity) > capacity:
            status = "CONSTRAINT_CONFLICT"
            warning = "Required order exceeds available storage capacity"

        else:
            status = "RESTOCK_REQUIRED"
            recommended = max(required, minimum_order_quantity)

        return RestockRecommendation(
            barcode=barcode,
            available_stock=available,
            lead_time_demand=lead_time_demand,
            safety_stock=safety_stock,
            expected_incoming=expected_incoming,
            target_stock=target,
            required_quantity=required,
            minimum_order_quantity=minimum_order_quantity,
            remaining_capacity=max(0, capacity),
            recommended_quantity=recommended,
            status=status,
            warning=warning
        )