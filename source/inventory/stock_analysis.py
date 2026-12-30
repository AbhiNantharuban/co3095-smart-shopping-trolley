# INV-05 - Batch Expiry Tracking and Stock Rotation
# Abhinajan (an414)

import re
from dataclasses import dataclass
from datetime import date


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