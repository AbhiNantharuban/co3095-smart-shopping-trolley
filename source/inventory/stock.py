# stock.py
# INV-03 - Stock Replenishment and Capacity Validation
# Abhinajan (an414)

import re
from dataclasses import dataclass, replace
from datetime import date, datetime, timezone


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


