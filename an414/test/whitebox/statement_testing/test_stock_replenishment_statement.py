# test_stock_replenishment_statement.py
# INV-03 - Stock Replenishment and Capacity Validation
# White-box testing - Statement Testing
# Abhinajan (an414)

import unittest
from datetime import date, timedelta

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager


class TestStockReplenishmentStatement(unittest.TestCase):

    def setUp(self):
        self.catalogue = ProductCatalogue()
        self.barcode = "1234567890123"

        self.catalogue.register_product(
            self.barcode, "Milk", "dairy",
            1.50, 100, True, True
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

    def assert_rejected(self, message, **changes):
        # exercise an error statement without modifying stock
        before = self.catalogue.get_product(self.barcode)
        history = self.catalogue.get_replenishment_history()

        delivery = self.delivery.copy()
        delivery.update(changes)

        with self.assertRaisesRegex(ValueError, message):
            self.manager.replenish_stock(**delivery)

        self.assertEqual(
            self.catalogue.get_product(self.barcode), before
        )

        self.assertEqual(
            self.catalogue.get_replenishment_history(), history
        )

    def test_st01_successful_execution(self):
        # execute the successful validation and stock-recording statements
        record = self.manager.replenish_stock(**self.delivery)

        self.assertIs(self.manager.catalogue, self.catalogue)
        self.assertEqual(record.stock_before, 0)
        self.assertEqual(record.stock_after, 20)

        self.assertEqual(
            self.catalogue.get_product(self.barcode).stock, 20
        )

        self.assertEqual(
            self.catalogue.get_replenishment_history(),
            (record,)
        )

    def test_st02_invalid_barcode_statement(self):
        # execute the invalid barcode raise statement
        self.assert_rejected(
            "Invalid product barcode",
            barcode = 123
        )

    def test_st03_product_not_found_statement(self):
        # execute the exception handler for an unknown product
        self.assert_rejected(
            "Product not found",
            barcode = "9999999999999"
        )

    def test_st04_inactive_product_statement(self):
        self.catalogue.update_product(
            self.barcode, active = False
        )

        self.assert_rejected(
            "Cannot replenish an inactive product"
        )

    def test_st05_invalid_quantity_statement(self):
        self.assert_rejected(
            "Quantity must be a positive integer",
            quantity = 0
        )

    def test_st06_capacity_statement(self):
        self.assert_rejected(
            "Maximum stock capacity exceeded",
            quantity = 101
        )

    def test_st07_supplier_statement(self):
        self.assert_rejected(
            "Invalid supplier information",
            supplier = ""
        )

    def test_st08_delivery_reference_statement(self):
        self.assert_rejected(
            "Invalid delivery reference",
            delivery_reference = ""
        )

    def test_st09_duplicate_delivery_statement(self):
        self.manager.replenish_stock(**self.delivery)

        self.assert_rejected(
            "Duplicate delivery reference"
        )

    def test_st10_batch_identifier_statement(self):
        self.assert_rejected(
            "Invalid batch identifier",
            batch_id = "@INVALID"
        )

    def test_st11_missing_expiry_statement(self):
        self.assert_rejected(
            "Expiry date is required",
            expiry_date = None
        )

    def test_st12_invalid_expiry_statement(self):
        self.assert_rejected(
            "Invalid expiry date",
            expiry_date = "invalid"
        )

    def test_st13_expired_batch_statement(self):
        self.assert_rejected(
            "Product batch has expired",
            expiry_date = date.today() - timedelta(days = 1)
        )


if __name__ == "__main__":
    unittest.main()