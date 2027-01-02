# stock.py
# INV-03 - Stock Replenishment and Capacity Validation
# Abhinajan (an414)

import re
from dataclasses import dataclass, replace
from datetime import date, datetime, timezone
from decimal import Decimal


@dataclass(frozen = True)
class StockReplenishment:
    # stores details of a successful stock delivery
    barcode: str
    quantity: int
    supplier: str
    delivery_reference: str
    batch_id: str
    expiry_date: date | None
    stock_before: int
    stock_after: int
    received_at: datetime

@dataclass(frozen = True)
class StockBatch:
    # stores the current inventory details for a stock batch
    barcode: str
    batch_id: str
    delivery_reference: str
    quantity: int
    expiry_date: date | None
    received_at: datetime
    reserved_quantity: int = 0
    damaged_quantity: int = 0

@dataclass(frozen = True)
class StockReservation:
    # stores stock reserved by an individual trolley
    barcode: str
    trolley_id: str
    allocations: tuple[tuple[str, int], ...]

    @property
    def quantity(self):
        # calculate the total reserved quantity
        return sum(
            quantity for _, quantity in self.allocations
        )

@dataclass(frozen = True)
class StockWriteOff:
    barcode: str
    batch_id: str
    delivery_reference: str
    quantity: int
    reason: str
    write_off_reference: str
    unit_price: Decimal
    financial_value: Decimal
    stock_before: int
    stock_after: int
    batch_quantity_before: int
    batch_quantity_after: int
    recorded_at: datetime

@dataclass(frozen = True)
class StockReconciliation:
    barcode: str
    batch_id: str
    delivery_reference: str
    recorded_quantity: int
    physical_count: int
    discrepancy: int
    financial_value: Decimal
    status: str
    stock_before: int
    stock_after: int
    approval_threshold: int
    approved: bool
    recorded_at: datetime


class StockManager:

    def __init__(self, catalogue):
        # connect the stock manager to the product catalogue
        self.catalogue = catalogue

    def replenish_stock(
        self,
        barcode,
        quantity,
        supplier,
        delivery_reference,
        batch_id,
        expiry_date = None
    ):
        # validate the delivery before changing existing stock levels

        # check that the product exists
        if not isinstance(barcode, str):
            raise ValueError("Invalid product barcode")

        try:
            product = self.catalogue.get_product(barcode)
        except KeyError:
            raise ValueError("Product not found")

        # inactive products cannot receive new stock
        if not product.active:
            raise ValueError("Cannot replenish an inactive product")

        # delivery quantity must be a positive whole number
        if type(quantity) is not int or quantity <= 0:
            raise ValueError("Quantity must be a positive integer")

        # calculate the new stock level after replenishment
        new_stock = product.stock + quantity

        # prevent stock from exceeding maximum storage capacity
        if new_stock > product.max_stock:
            raise ValueError("Maximum stock capacity exceeded")

        # supplier information must not be empty
        if not isinstance(supplier, str) or not supplier.strip():
            raise ValueError("Invalid supplier information")

        # check that the delivery reference is valid
        if (
            not isinstance(delivery_reference, str)
            or not delivery_reference.strip()
        ):
            raise ValueError("Invalid delivery reference")

        delivery_reference = delivery_reference.strip()

        # prevent the same delivery from being processed twice
        if self.catalogue.has_delivery_reference(delivery_reference):
            raise ValueError("Duplicate delivery reference")

        # validate the format of the batch identifier
        if (
            not isinstance(batch_id, str)
            or not re.fullmatch(
                r"[A-Za-z0-9][A-Za-z0-9_-]*", batch_id.strip()
            )
        ):
            raise ValueError("Invalid batch identifier")

        # products requiring expiry tracking must have an expiry date
        if product.is_perishable or product.expiry_required:
            if expiry_date is None:
                raise ValueError("Expiry date is required")

        # validate the supplied expiry date
        if expiry_date is not None:

            # expiry date must be a valid date object
            if type(expiry_date) is not date:
                raise ValueError("Invalid expiry date")

            # prevent expired batches from entering the inventory
            if expiry_date < date.today():
                raise ValueError("Product batch has expired")

        # all validation checks passed - create the delivery record
        record = StockReplenishment(
            barcode = barcode,
            quantity = quantity,
            supplier = supplier.strip(),
            delivery_reference = delivery_reference,
            batch_id = batch_id.strip(),
            expiry_date = expiry_date,
            stock_before = product.stock,
            stock_after = new_stock,
            received_at = datetime.now(timezone.utc)
        )

        # create the current batch inventory record
        batch = StockBatch(
            barcode=record.barcode,
            batch_id=record.batch_id,
            delivery_reference=record.delivery_reference,
            quantity=record.quantity,
            expiry_date=record.expiry_date,
            received_at=record.received_at
        )

        # update stock and store the delivery and batch records
        self.catalogue._record_replenishment(record, batch)

        return record

    def _get_product(self, barcode):
        # validate the product identifier
        if not isinstance(barcode, str):
            raise ValueError("Invalid product barcode")

        # retrieve the existing product
        try:
            return self.catalogue.get_product(barcode)
        except KeyError:
            raise ValueError("Product not found")

    def _batch_availability(self, product, batch, today):
        # exclude batches missing a required expiry date
        if batch.expiry_date is None and product.expiry_required:
            return 0

        # exclude expired batches
        if (
            batch.expiry_date is not None
            and batch.expiry_date < today
        ):
            return 0

        # exclude reserved and damaged stock
        return max(
            0,
            batch.quantity
            - batch.reserved_quantity
            - batch.damaged_quantity
        )

    # INV-04 - calculate available sellable stock
    def get_available_stock(self, barcode):

        product = self._get_product(barcode)

        # inactive products are unavailable
        if not product.active:
            return 0

        today = date.today()

        # calculate available stock across eligible batches
        return sum(
            self._batch_availability(product, batch, today)
            for batch in self.catalogue.get_batches(barcode)
        )


    def _validate_reservation_request(
        self, barcode, trolley_id, quantity
    ):
        # validate the product
        product = self._get_product(barcode)

        # validate the trolley identifier
        if (
            not isinstance(trolley_id, str)
            or not re.fullmatch(
                r"[A-Za-z0-9][A-Za-z0-9_-]*",
                trolley_id.strip()
            )
        ):
            raise ValueError("Invalid trolley identifier")

        # validate the requested quantity
        if type(quantity) is not int or quantity <= 0:
            raise ValueError("Quantity must be a positive integer")

        return product, trolley_id.strip()

    # reserve stock for an individual trolley
    def reserve_stock(self, barcode, trolley_id, quantity):

        product, trolley_id = self._validate_reservation_request(
            barcode, trolley_id, quantity
        )

        # inactive products cannot be reserved
        if not product.active:
            raise ValueError("Cannot reserve an inactive product")

        # retrieve any existing reservation
        previous = self.catalogue.get_reservation(
            barcode, trolley_id
        )

        allocations = dict(previous.allocations) if previous else {}

        today = date.today()

        # prioritise batches with the earliest expiry date
        batches = sorted(
            self.catalogue.get_batches(barcode),
            key = lambda batch: (
                batch.expiry_date is None,
                batch.expiry_date or date.max,
                batch.received_at,
                batch.delivery_reference
            )
        )

        remaining = quantity
        updated_batches = []

        # allocate the requested stock from eligible batches
        for batch in batches:

            available = self._batch_availability(
                product, batch, today
            )

            allocated = min(remaining, available)

            if allocated == 0:
                continue

            reference = batch.delivery_reference

            # update the proposed trolley allocation
            allocations[reference] = (
                allocations.get(reference, 0) + allocated
            )

            # prepare the updated batch record
            updated_batches.append(
                replace(
                    batch,
                    reserved_quantity = (
                        batch.reserved_quantity + allocated
                    )
                )
            )

            remaining -= allocated

            if remaining == 0:
                break

        # reject reservations exceeding available stock
        if remaining > 0:
            raise ValueError("Insufficient available stock")

        # create the updated reservation
        reservation = StockReservation(
            barcode = barcode,
            trolley_id = trolley_id,
            allocations = tuple(allocations.items())
        )

        # all validation passed - save the reservation
        self.catalogue._record_reservation(
            reservation, updated_batches
        )

        return reservation

    # release stock reserved by an individual trolley
    def release_stock(self, barcode, trolley_id, quantity):

        _, trolley_id = self._validate_reservation_request(
            barcode, trolley_id, quantity
        )

        # retrieve the trolley's existing reservation
        previous = self.catalogue.get_reservation(
            barcode, trolley_id
        )

        # prevent releases exceeding the reserved quantity
        if previous is None or quantity > previous.quantity:
            raise ValueError("Release exceeds reserved quantity")

        allocations = dict(previous.allocations)

        # retrieve the current batch inventory
        batches = {
            batch.delivery_reference: batch
            for batch in self.catalogue.get_batches(barcode)
        }

        remaining = quantity
        updated_batches = []

        # release allocations in reverse order
        for reference, reserved in reversed(previous.allocations):

            released = min(remaining, reserved)
            batch = batches.get(reference)

            # validate the existing batch
            if batch is None:
                raise ValueError("Reserved batch not found")

            # prevent inconsistent batch reservation quantities
            if released > batch.reserved_quantity:
                raise ValueError("Invalid batch reservation quantity")

            # prepare the updated batch record
            updated_batches.append(
                replace(
                    batch,
                    reserved_quantity = (
                        batch.reserved_quantity - released
                    )
                )
            )

            # update the trolley allocation
            allocations[reference] -= released

            if allocations[reference] == 0:
                del allocations[reference]

            remaining -= released

            if remaining == 0:
                break

        # create the updated reservation
        reservation = StockReservation(
            barcode = barcode,
            trolley_id = trolley_id,
            allocations = tuple(allocations.items())
        )

        # save the updated reservation and batch records
        self.catalogue._record_reservation(
            reservation, updated_batches
        )

        return reservation

    # INV-07 - process damaged or unsellable stock
    def write_off_stock(
        self,
        barcode,
        batch_id,
        delivery_reference,
        quantity,
        reason,
        write_off_reference
    ):

        product = self._get_product(barcode)

        # validate the batch identifier
        if (
            not isinstance(batch_id, str)
            or not re.fullmatch(
                r"[A-Za-z0-9][A-Za-z0-9_-]*", batch_id.strip()
            )
        ):
            raise ValueError("Invalid batch identifier")

        if (
            not isinstance(delivery_reference, str)
            or not delivery_reference.strip()
        ):
            raise ValueError("Invalid delivery reference")

        batch_id = batch_id.strip()
        delivery_reference = delivery_reference.strip()

        # identify the exact delivery batch
        batch = next(
            (
                item
                for item in self.catalogue.get_batches(barcode)
                if item.batch_id == batch_id
                and item.delivery_reference == delivery_reference
            ),
            None
        )

        if batch is None:
            raise ValueError("Batch not found")

        # validate the write-off quantity
        if type(quantity) is not int or quantity <= 0:
            raise ValueError("Quantity must be a positive integer")

        # validate the reason
        valid_reasons = {
            "damaged",
            "expired",
            "spoiled",
            "contaminated",
            "unsellable"
        }

        if (
            not isinstance(reason, str)
            or reason.strip().lower() not in valid_reasons
        ):
            raise ValueError("Invalid write-off reason")

        if (
            not isinstance(write_off_reference, str)
            or not write_off_reference.strip()
        ):
            raise ValueError("Invalid write-off reference")

        write_off_reference = write_off_reference.strip()

        if self.catalogue.has_write_off_reference(
            write_off_reference
        ):
            raise ValueError("Duplicate write-off reference")

        # prevent removing more stock than physically exists
        if quantity > batch.quantity or quantity > product.stock:
            raise ValueError("Write-off exceeds physical stock")

        # protect existing reservations
        if (
            quantity > batch.quantity - batch.reserved_quantity
            or quantity > product.stock - product.reserved_stock
        ):
            raise ValueError("Write-off conflicts with reserved stock")

        # prepare updated stock quantities
        updated_batch = replace(
            batch,
            quantity=batch.quantity - quantity,
            damaged_quantity=max(
                0, batch.damaged_quantity - quantity
            )
        )

        record = StockWriteOff(
            barcode=barcode,
            batch_id=batch_id,
            delivery_reference=delivery_reference,
            quantity=quantity,
            reason=reason.strip().lower(),
            write_off_reference=write_off_reference,
            unit_price=product.price,
            financial_value=product.price * quantity,
            stock_before=product.stock,
            stock_after=product.stock - quantity,
            batch_quantity_before=batch.quantity,
            batch_quantity_after=updated_batch.quantity,
            recorded_at=datetime.now(timezone.utc)
        )

        # only modify inventory after validation succeeds
        self.catalogue._record_write_off(record, updated_batch)

        return record

    # INV-08 - reconcile recorded and physical inventory
    def reconcile_stock(
        self, barcode, batch_id, delivery_reference,
        physical_count, approval_threshold=5, approved=False
    ):
        product = self._get_product(barcode)

        if (
            not isinstance(batch_id, str)
            or not re.fullmatch(
                r"[A-Za-z0-9][A-Za-z0-9_-]*", batch_id.strip()
            )
        ):
            raise ValueError("Invalid batch identifier")

        if (
            not isinstance(delivery_reference, str)
            or not delivery_reference.strip()
        ):
            raise ValueError("Invalid delivery reference")

        batch = next(
            (
                item for item in self.catalogue.get_batches(barcode)
                if item.batch_id == batch_id.strip()
                and item.delivery_reference == delivery_reference.strip()
            ),
            None
        )

        if batch is None:
            raise ValueError("Batch not found")

        if type(physical_count) is not int or physical_count < 0:
            raise ValueError("Invalid physical stock count")

        if type(approval_threshold) is not int or approval_threshold < 0:
            raise ValueError("Invalid approval threshold")

        if type(approved) is not bool:
            raise ValueError("Invalid approval status")

        discrepancy = physical_count - batch.quantity
        new_stock = product.stock + discrepancy

        # protect stock already reserved or marked as damaged
        if (
            physical_count < batch.reserved_quantity + batch.damaged_quantity
            or new_stock < product.reserved_stock
        ):
            raise ValueError("Correction conflicts with reserved or damaged stock")

        if new_stock > product.max_stock:
            raise ValueError("Maximum stock capacity exceeded")

        if abs(discrepancy) > approval_threshold and not approved:
            raise ValueError("Discrepancy requires approval")

        if discrepancy == 0:
            status = "MATCHED"
        elif discrepancy < 0:
            status = "SHORTAGE"
        else:
            status = "SURPLUS"

        updated_batch = replace(batch, quantity=physical_count)

        record = StockReconciliation(
            barcode=barcode,
            batch_id=batch.batch_id,
            delivery_reference=batch.delivery_reference,
            recorded_quantity=batch.quantity,
            physical_count=physical_count,
            discrepancy=discrepancy,
            financial_value=product.price * discrepancy,
            status=status,
            stock_before=product.stock,
            stock_after=new_stock,
            approval_threshold=approval_threshold,
            approved=approved,
            recorded_at=datetime.now(timezone.utc)
        )

        self.catalogue._record_reconciliation(record, updated_batch)

        return record