# test_stock_replenishment_bva.py
# INV-03 - Stock Replenishment and Capacity Validation
# Black-box testing - Boundary Value Analysis
# Abhinajan (an414)

import unittest
from datetime import date, timedelta

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager


class TestStockReplenishmentBVA(unittest.TestCase):

    def setUp(self):
        # initialise the catalogue before each test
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

    def assert_accepted(self, expected_stock, **changes):
        # verify that valid boundary values update the stock
        history = self.catalogue.get_replenishment_history()

        delivery = self.delivery.copy()
        delivery.update(changes)

        record = self.manager.replenish_stock(**delivery)

        self.assertEqual(record.stock_after, expected_stock)

        self.assertEqual(
            self.catalogue.get_product(self.barcode).stock,
            expected_stock
        )

        self.assertEqual(
            self.catalogue.get_replenishment_history(),
            history + (record,)
        )

    def assert_rejected(self, message, **changes):
        # verify rejection without modifying existing inventory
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

    def add_existing_stock(self):
        # prepare a product with 20 units already in stock
        self.manager.replenish_stock(**self.delivery)

        self.delivery["delivery_reference"] = "DEL-002"
        self.delivery["batch_id"] = "BATCH-002"

    # minimum replenishment quantity

    def test_bva01_negative_quantity(self):
        self.assert_rejected(
            "Quantity must be a positive integer",
            quantity = -1
        )

    def test_bva02_below_minimum_quantity(self):
        self.assert_rejected(
            "Quantity must be a positive integer",
            quantity = 0
        )

    def test_bva03_minimum_quantity(self):
        self.assert_accepted(1, quantity = 1)

    def test_bva04_above_minimum_quantity(self):
        self.assert_accepted(2, quantity = 2)

    # remaining storage capacity
    # maximum capacity = 100, existing stock = 20

    def test_bva05_below_capacity(self):
        self.add_existing_stock()
        self.assert_accepted(99, quantity = 79)

    def test_bva06_at_capacity(self):
        self.add_existing_stock()
        self.assert_accepted(100, quantity = 80)

    def test_bva07_above_capacity(self):
        self.add_existing_stock()

        self.assert_rejected(
            "Maximum stock capacity exceeded",
            quantity = 81
        )

    # expiry date

    def test_bva08_expiry_yesterday(self):
        self.assert_rejected(
            "Product batch has expired",
            expiry_date = date.today() - timedelta(days = 1)
        )

    def test_bva09_expiry_today(self):
        self.assert_accepted(
            20,
            expiry_date = date.today()
        )

    def test_bva10_expiry_tomorrow(self):
        self.assert_accepted(
            20,
            expiry_date = date.today() + timedelta(days = 1)
        )

    # minimum batch identifier length

    def test_bva11_empty_batch_identifier(self):
        self.assert_rejected(
            "Invalid batch identifier",
            batch_id = ""
        )

    def test_bva12_minimum_batch_identifier(self):
        self.assert_accepted(20, batch_id = "A")

    def test_bva13_above_minimum_batch_identifier(self):
        self.assert_accepted(20, batch_id = "AB")


if __name__ == "__main__":
    unittest.main()