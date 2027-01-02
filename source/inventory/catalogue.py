# catalogue.py
# INV-01 - Product Registration and Validation
# INV-02 - Controlled Product Information Updates
# INV-03 - Stock Replenishment Support
# Abhinajan (an414)

from dataclasses import dataclass, replace
from decimal import Decimal, InvalidOperation
from datetime import datetime, timezone


@dataclass(frozen = True)
class Product:
    # stores all the information for a product
    barcode: str
    name: str
    category: str
    price: Decimal
    max_stock: int
    is_perishable: bool
    expiry_required: bool
    stock: int = 0
    reserved_stock: int = 0
    active: bool = True


@dataclass(frozen = True)
class ProductUpdate:
    # stores the product details before and after an update
    before: Product
    after: Product
    updated_at: datetime


class ProductCatalogue:

    # categories that are accepted by the system
    VALID_CATEGORIES = {
        "fruit and vegetables",
        "dairy",
        "meat and fish",
        "bakery",
        "frozen",
        "drinks",
        "snacks",
        "pantry",
        "household",
        "health and beauty",
        "other"
    }

    # fields that can be modified through product updates
    EDITABLE_FIELDS = {
        "barcode",
        "name",
        "category",
        "price",
        "max_stock",
        "is_perishable",
        "expiry_required",
        "active"
    }

    def __init__(self):
        # initialise the catalogue and operation histories
        self._products = {}
        self._update_history = []
        self._delivery_records = {}
        self._batches = {}
        self._reservations = {}
        self._write_off_records = {}
        self._reconciliation_history = []

    def _validate_product(
        self,
        barcode,
        name,
        category,
        price,
        max_stock,
        is_perishable,
        expiry_required,
        stock = 0,
        reserved_stock = 0,
        active = True
    ):
        # shared validation for registration and product updates

        # barcode must contain numbers and have a valid length
        if (
            not isinstance(barcode, str)
            or not barcode.isascii()
            or not barcode.isdigit()
            or len(barcode) not in (8, 12, 13, 14)
        ):
            raise ValueError("Invalid barcode format")

        # product name cannot be empty
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Product name cannot be empty")

        # product must belong to a valid category
        if (
            not isinstance(category, str)
            or category.strip().lower() not in self.VALID_CATEGORIES
        ):
            raise ValueError("Invalid product category")

        # convert the price and make sure it is valid
        try:
            validated_price = Decimal(str(price))
        except (InvalidOperation, ValueError):
            raise ValueError("Invalid product price")

        if not validated_price.is_finite() or validated_price <= 0:
            raise ValueError("Price must be positive and finite")

        # maximum stock must be a positive whole number
        if type(max_stock) is not int or max_stock <= 0:
            raise ValueError("Maximum stock must be a positive integer")

        # maximum capacity cannot be lower than current stock
        if max_stock < stock:
            raise ValueError("Capacity cannot be below existing stock")

        # check whether the product is perishable
        if type(is_perishable) is not bool:
            raise ValueError("Invalid perishable status")

        # validate the expiry requirements
        if type(expiry_required) is not bool:
            raise ValueError("Invalid expiry requirement")

        if is_perishable and not expiry_required:
            raise ValueError(
                "Perishable products require expiry tracking"
            )

        # check whether the product is active
        if type(active) is not bool:
            raise ValueError("Invalid active status")

        # create the product after all validation checks pass
        return Product(
            barcode = barcode,
            name = name.strip(),
            category = category.strip().lower(),
            price = validated_price,
            max_stock = max_stock,
            is_perishable = is_perishable,
            expiry_required = expiry_required,
            stock = stock,
            reserved_stock = reserved_stock,
            active = active
        )

    # INV-01 - register a new product
    def register_product(
        self,
        barcode,
        name,
        category,
        price,
        max_stock,
        is_perishable,
        expiry_required
    ):
        # validate the product details
        product = self._validate_product(
            barcode,
            name,
            category,
            price,
            max_stock,
            is_perishable,
            expiry_required
        )

        # prevent duplicate barcodes
        if product.barcode in self._products:
            raise ValueError("Barcode already registered")

        # add the valid product to the catalogue
        self._products[product.barcode] = product

        return product

    # INV-02 - update an existing product
    def update_product(self, current_barcode, **changes):

        # check that the product exists
        if (
            not isinstance(current_barcode, str)
            or current_barcode not in self._products
        ):
            raise ValueError("Product not found")

        original = self._products[current_barcode]

        # reject empty updates
        if not changes:
            raise ValueError("No product updates provided")

        # prevent updates to fields controlled by stock operations
        if not set(changes).issubset(self.EDITABLE_FIELDS):
            raise ValueError("Invalid product update field")

        # combine existing details with the requested changes
        updated = self._validate_product(
            barcode = changes.get("barcode", original.barcode),
            name = changes.get("name", original.name),
            category = changes.get("category", original.category),
            price = changes.get("price", original.price),
            max_stock = changes.get("max_stock", original.max_stock),
            is_perishable = changes.get(
                "is_perishable", original.is_perishable
            ),
            expiry_required = changes.get(
                "expiry_required", original.expiry_required
            ),
            stock = original.stock,
            reserved_stock = original.reserved_stock,
            active = changes.get("active", original.active)
        )

        # check whether the barcode is being changed
        if updated.barcode != current_barcode:

            # new barcode must not already belong to another product
            if updated.barcode in self._products:
                raise ValueError("Barcode already registered")

            # prevent barcode changes while stock is reserved
            if original.reserved_stock > 0:
                raise ValueError(
                    "Cannot change barcode while stock is reserved"
                )

        # prevent product deactivation while stock is reserved
        if (
            original.active
            and not updated.active
            and original.reserved_stock > 0
        ):
            raise ValueError(
                "Cannot deactivate product while stock is reserved"
            )

        # reject updates that do not change any product details
        if updated == original:
            raise ValueError("No product information changed")

        # prepare a record of the product update
        record = ProductUpdate(
            before = original,
            after = updated,
            updated_at = datetime.now(timezone.utc)
        )

        # all checks passed - save the updated product
        self._products[updated.barcode] = updated

        # remove the old barcode if it has changed
        if updated.barcode != current_barcode:
            del self._products[current_barcode]

            # maintain batch associations after a barcode change
            for reference, batch in self._batches.items():
                if batch.barcode == current_barcode:
                    self._batches[reference] = replace(
                        batch,
                        barcode=updated.barcode
                    )

        # record the successful update
        self._update_history.append(record)

        return updated

    def get_update_history(self):
        # return the recorded product updates
        return tuple(self._update_history)

    # INV-03 - check for duplicate deliveries
    def has_delivery_reference(self, delivery_reference):
        # check whether the delivery has already been processed
        return delivery_reference in self._delivery_records

    # INV-03 / INV-04 - record a successful stock replenishment
    def _record_replenishment(self, record, batch):
        # retrieve the existing product
        product = self.get_product(record.barcode)

        # create an updated product with the new stock level
        updated = replace(
            product,
            stock=record.stock_after
        )

        # save the updated product in the catalogue
        self._products[record.barcode] = updated

        # store the historical delivery record
        self._delivery_records[record.delivery_reference] = record

        # store the current batch inventory
        self._batches[record.delivery_reference] = batch

    def get_replenishment_history(self):
        # return all successful stock replenishment records
        return tuple(self._delivery_records.values())

    def get_batches(self, barcode):
        # validate that the product exists
        if (
                not isinstance(barcode, str)
                or barcode not in self._products
        ):
            raise ValueError("Product not found")

        # return all current batches belonging to the product
        return tuple(
            batch
            for batch in self._batches.values()
            if batch.barcode == barcode
        )

    # INV-04 - retrieve a trolley's existing reservation
    def get_reservation(self, barcode, trolley_id):
        return self._reservations.get(
            (barcode, trolley_id)
        )

    # INV-05 - retrieve all reservations for a product
    def get_reservations(self, barcode):
        self.get_batches(barcode)

        return tuple(
            reservation
            for reservation in self._reservations.values()
            if reservation.barcode == barcode
        )

    # record a stock reservation
    def _record_reservation(self, reservation, updated_batches):

        key = (reservation.barcode, reservation.trolley_id)

        # retrieve the existing reservation
        previous = self._reservations.get(key)
        previous_quantity = previous.quantity if previous else 0

        # retrieve the current product
        product = self.get_product(reservation.barcode)

        # update the total reserved stock
        updated_product = replace(
            product,
            reserved_stock = product.reserved_stock
            - previous_quantity + reservation.quantity
        )

        # prepare the updated batch records
        batch_changes = {
            batch.delivery_reference: batch
            for batch in updated_batches
        }

        # save the updated inventory
        self._batches.update(batch_changes)
        self._products[reservation.barcode] = updated_product

        # remove reservations that have been fully released
        if reservation.quantity == 0:
            self._reservations.pop(key, None)
        else:
            self._reservations[key] = reservation

    # INV-07 - check for duplicate write-off transactions
    def has_write_off_reference(self, reference):
        return reference in self._write_off_records

    # record a successful write-off
    def _record_write_off(self, record, updated_batch):
        product = self.get_product(record.barcode)

        updated_product = replace(
            product, stock=record.stock_after
        )

        self._products[record.barcode] = updated_product
        self._batches[record.delivery_reference] = updated_batch
        self._write_off_records[record.write_off_reference] = record

    def get_write_off_history(self):
        return tuple(self._write_off_records.values())


    # INV-08 - record an authorised inventory correction
    def _record_reconciliation(self, record, updated_batch):
        product = self.get_product(record.barcode)

        self._products[record.barcode] = replace(
            product, stock=record.stock_after
        )

        self._batches[record.delivery_reference] = updated_batch
        self._reconciliation_history.append(record)

    def get_reconciliation_history(self):
        return tuple(self._reconciliation_history)


    def get_product(self, barcode):
        # find and return a product using its barcode
        return self._products[barcode]

    def __len__(self):
        # return the number of products in the catalogue
        return len(self._products)