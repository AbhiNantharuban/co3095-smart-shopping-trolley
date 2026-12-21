# test_stock_replenishment_conditions.py
# INV-03 - Stock Replenishment and Capacity Validation
# White-box testing - Condition Testing
# Abhinajan (an414)

import unittest
from datetime import date, timedelta

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager


class TestStockReplenishmentConditions(unittest.TestCase):

    def setUp(self):
        self.catalogue = ProductCatalogue()

        self.barcode = "1234567890123"
        self.dry_barcode = "9876543210987"
        self.tracked_barcode = "1111111111111"

        self.catalogue.register_product(
            self.barcode, "Milk", "dairy",
            1.50, 100, True, True
        )

        self.catalogue.register_product(
            self.dry_barcode, "Rice", "pantry",
            2.50, 100, False, False
        )

        self.catalogue.register_product(
            self.tracked_barcode, "Juice", "drinks",
            2.00, 100, False, True
        )

        self.manager = StockManager(self.catalogue)

        self.delivery = {
            "barcode": self.barcode,
            "quantity": 20,
            "supplier": "Test Supplier",
            "delivery_reference": "DEL-001",
            "batch_id": "BATCH-001",
            "expiry_date": date.today() + timedelta(days = 7)
        }

    def assert_accepted(self, **changes):
        delivery = self.delivery.copy()
        delivery.update(changes)

        before = self.catalogue.get_product(delivery["barcode"])
        history = self.catalogue.get_replenishment_history()

        record = self.manager.replenish_stock(**delivery)

        expected_stock = before.stock + delivery["quantity"]

        self.assertEqual(record.stock_after, expected_stock)

        self.assertEqual(
            self.catalogue.get_product(delivery["barcode"]).stock,
            expected_stock
        )

        self.assertEqual(
            self.catalogue.get_replenishment_history(),
            history + (record,)
        )

    def assert_rejected(self, message, **changes):
        # capture the complete test inventory before rejection
        barcodes = [
            self.barcode,
            self.dry_barcode,
            self.tracked_barcode
        ]

        before = [
            self.catalogue.get_product(barcode)
            for barcode in barcodes
        ]

        history = self.catalogue.get_replenishment_history()

        delivery = self.delivery.copy()
        delivery.update(changes)

        with self.assertRaisesRegex(ValueError, message):
            self.manager.replenish_stock(**delivery)

        after = [
            self.catalogue.get_product(barcode)
            for barcode in barcodes
        ]

        self.assertEqual(before, after)

        self.assertEqual(
            self.catalogue.get_replenishment_history(), history
        )

    def test_ct01_quantity_conditions(self):
        # condition A: quantity is not an integer
        # condition B: quantity is less than or equal to zero

        # A = True, B = not evaluated
        self.assert_rejected(
            "Quantity must be a positive integer",
            quantity = 2.5
        )

        # A = False, B = True
        self.assert_rejected(
            "Quantity must be a positive integer",
            quantity = 0
        )

        # A = False, B = False
        self.assert_accepted(quantity = 1)

    def test_ct02_supplier_conditions(self):
        # A: supplier is not a string
        # B: supplier is empty after stripping whitespace

        # A = True, B = not evaluated
        self.assert_rejected(
            "Invalid supplier information",
            supplier = None
        )

        # A = False, B = True
        self.assert_rejected(
            "Invalid supplier information",
            supplier = "   "
        )

        # A = False, B = False
        self.assert_accepted(supplier = "Valid Supplier")

    def test_ct03_delivery_reference_conditions(self):
        # A: reference is not a string
        # B: reference is empty after stripping whitespace

        # A = True, B = not evaluated
        self.assert_rejected(
            "Invalid delivery reference",
            delivery_reference = None
        )

        # A = False, B = True
        self.assert_rejected(
            "Invalid delivery reference",
            delivery_reference = " "
        )

        # A = False, B = False
        self.assert_accepted()

    def test_ct04_batch_identifier_conditions(self):
        # A: batch identifier is not a string
        # B: batch identifier does not match the required format

        # A = True, B = not evaluated
        self.assert_rejected(
            "Invalid batch identifier",
            batch_id = None
        )

        # A = False, B = True
        self.assert_rejected(
            "Invalid batch identifier",
            batch_id = "@INVALID"
        )

        # A = False, B = False
        self.assert_accepted(batch_id = "BATCH-VALID")

    def test_ct05_expiry_requirement_conditions(self):
        # A: product is perishable
        # B: product requires expiry tracking

        # A = True, B = not evaluated
        self.assert_rejected(
            "Expiry date is required",
            expiry_date = None
        )

        # A = False, B = True
        self.assert_rejected(
            "Expiry date is required",
            barcode = self.tracked_barcode,
            expiry_date = None
        )

        # A = False, B = False
        self.assert_accepted(
            barcode = self.dry_barcode,
            expiry_date = None
        )

        # expiry required and supplied
        self.assert_accepted(
            delivery_reference = "DEL-002"
        )

    def test_ct06_barcode_and_active_conditions(self):
        # invalid barcode type
        self.assert_rejected(
            "Invalid product barcode",
            barcode = None
        )

        # valid barcode type but unknown product
        self.assert_rejected(
            "Product not found",
            barcode = "9999999999999"
        )

        # product.active = False
        self.catalogue.update_product(
            self.barcode, active = False
        )

        self.assert_rejected(
            "Cannot replenish an inactive product"
        )

        # product.active = True
        self.catalogue.update_product(
            self.barcode, active = True
        )

        self.assert_accepted()

    def test_ct07_capacity_condition(self):
        # new stock exceeds capacity = True
        self.assert_rejected(
            "Maximum stock capacity exceeded",
            quantity = 101
        )

        # new stock exceeds capacity = False
        self.assert_accepted(quantity = 100)

    def test_ct08_duplicate_reference_condition(self):
        # reference already exists = False
        self.assert_accepted()

        # reference already exists = True
        self.assert_rejected(
            "Duplicate delivery reference"
        )

    def test_ct09_expiry_date_conditions(self):
        # expiry supplied but invalid type
        self.assert_rejected(
            "Invalid expiry date",
            expiry_date = "invalid"
        )

        # valid date type but expiry is in the past
        self.assert_rejected(
            "Product batch has expired",
            expiry_date = date.today() - timedelta(days = 1)
        )

        # valid date type and expiry is not in the past
        self.assert_accepted(
            expiry_date = date.today()
        )


if __name__ == "__main__":
    unittest.main()