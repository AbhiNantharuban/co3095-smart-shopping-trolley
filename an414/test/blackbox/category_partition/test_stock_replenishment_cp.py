# test_stock_replenishment_cp.py
# INV-03 - Stock Replenishment and Capacity Validation
# Black-box testing - Category Partition Testing
# Abhinajan (an414)

import unittest
from datetime import date, timedelta

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager


class TestStockReplenishmentCP(unittest.TestCase):

    def setUp(self):
        # prepare products representing different input categories
        self.catalogue = ProductCatalogue()

        self.perishable = "1234567890123"
        self.non_perishable = "9876543210987"
        self.tracked = "1111111111111"
        self.inactive = "2222222222222"

        self.catalogue.register_product(
            self.perishable, "Milk", "dairy",
            1.50, 100, True, True
        )

        self.catalogue.register_product(
            self.non_perishable, "Rice", "pantry",
            2.50, 100, False, False
        )

        self.catalogue.register_product(
            self.tracked, "Juice", "drinks",
            2.00, 100, False, True
        )

        self.catalogue.register_product(
            self.inactive, "Bread", "bakery",
            1.20, 100, True, True
        )

        self.catalogue.update_product(
            self.inactive, active = False
        )

        self.manager = StockManager(self.catalogue)

        self.delivery = {
            "barcode": self.perishable,
            "quantity": 20,
            "supplier": "Test Supplier",
            "delivery_reference": "DEL-001",
            "batch_id": "BATCH-001",
            "expiry_date": date.today() + timedelta(days = 7)
        }

    def assert_accepted(self, expected_stock, **changes):
        # verify the stock level and successful delivery recording
        delivery = self.delivery.copy()
        delivery.update(changes)

        history = self.catalogue.get_replenishment_history()
        record = self.manager.replenish_stock(**delivery)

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
        # capture the current inventory before attempting a delivery
        barcodes = [
            self.perishable,
            self.non_perishable,
            self.tracked,
            self.inactive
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

        self.assertEqual(after, before)

        self.assertEqual(
            self.catalogue.get_replenishment_history(), history
        )

    def test_cp01_active_perishable_valid_delivery(self):
        # active + perishable + valid expiry + available capacity
        self.assert_accepted(20)

    def test_cp02_non_perishable_no_expiry(self):
        # active + non-perishable + optional expiry
        self.assert_accepted(
            20,
            barcode = self.non_perishable,
            expiry_date = None
        )

    def test_cp03_tracked_product_missing_expiry(self):
        # non-perishable + expiry required + missing expiry
        self.assert_rejected(
            "Expiry date is required",
            barcode = self.tracked,
            expiry_date = None
        )

    def test_cp04_perishable_missing_expiry(self):
        # perishable + valid quantity + missing expiry
        self.assert_rejected(
            "Expiry date is required",
            expiry_date = None
        )

    def test_cp05_existing_stock_within_capacity(self):
        # existing stock + new delivery + sufficient capacity
        self.assert_accepted(60, quantity = 60)

        self.assert_accepted(
            90,
            quantity = 30,
            delivery_reference = "DEL-002"
        )

    def test_cp06_existing_stock_exceeds_capacity(self):
        # existing stock + valid quantity + insufficient capacity
        self.assert_accepted(60, quantity = 60)

        self.assert_rejected(
            "Maximum stock capacity exceeded",
            quantity = 50,
            delivery_reference = "DEL-002"
        )

    def test_cp07_inactive_product_valid_delivery(self):
        # inactive product + otherwise valid delivery information
        self.assert_rejected(
            "Cannot replenish an inactive product",
            barcode = self.inactive
        )

    def test_cp08_duplicate_reference_different_product(self):
        # existing delivery + different product + duplicate reference
        self.assert_accepted(20)

        self.assert_rejected(
            "Duplicate delivery reference",
            barcode = self.non_perishable,
            expiry_date = None
        )

    def test_cp09_invalid_delivery_then_valid_delivery(self):
        # rejected delivery must not consume its delivery reference
        self.assert_rejected(
            "Invalid batch identifier",
            batch_id = ""
        )

        self.assert_accepted(20)

    def test_cp10_optional_expiry_already_expired(self):
        # non-perishable + optional expiry + expired date supplied
        self.assert_rejected(
            "Product batch has expired",
            barcode = self.non_perishable,
            expiry_date = date.today() - timedelta(days = 1)
        )

    def test_cp11_same_batch_different_delivery(self):
        # same batch + unique delivery reference + sufficient capacity
        self.assert_accepted(20)

        self.assert_accepted(
            40,
            delivery_reference = "DEL-002"
        )


if __name__ == "__main__":
    unittest.main()