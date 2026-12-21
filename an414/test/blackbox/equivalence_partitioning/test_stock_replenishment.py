# test_stock_replenishment.py
# INV-03 - Stock Replenishment and Capacity Validation
# Black-box testing - Equivalence Partitioning
# Abhinajan (an414)

import unittest
from datetime import date, timedelta

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager


class TestStockReplenishmentEP(unittest.TestCase):

    def setUp(self):
        # initialise the catalogue before each test
        self.catalogue = ProductCatalogue()

        self.barcode = "1234567890123"
        self.dry_barcode = "9876543210987"

        # register a perishable product
        self.catalogue.register_product(
            self.barcode, "Milk", "dairy",
            1.50, 100, True, True
        )

        # register a non-perishable product
        self.catalogue.register_product(
            self.dry_barcode, "Rice", "pantry",
            2.50, 100, False, False
        )

        self.manager = StockManager(self.catalogue)

        # valid delivery details used throughout the tests
        self.delivery = {
            "barcode": self.barcode,
            "quantity": 20,
            "supplier": "Test Supplier",
            "delivery_reference": "DEL-001",
            "batch_id": "BATCH-001",
            "expiry_date": date.today() + timedelta(days = 7)
        }

    def test_ep01_valid_perishable_delivery(self):
        # valid partition - perishable delivery with a valid expiry date
        record = self.manager.replenish_stock(**self.delivery)

        self.assertEqual(record.stock_before, 0)
        self.assertEqual(record.stock_after, 20)
        self.assertEqual(record.quantity, 20)
        self.assertEqual(
            record.expiry_date, self.delivery["expiry_date"]
        )

        self.assertEqual(
            self.catalogue.get_product(self.barcode).stock, 20
        )

        self.assertEqual(
            self.catalogue.get_replenishment_history(),
            (record,)
        )

    def test_ep02_valid_non_perishable_delivery(self):
        # valid partition - non-perishable delivery without expiry
        self.delivery["barcode"] = self.dry_barcode
        self.delivery["expiry_date"] = None

        record = self.manager.replenish_stock(**self.delivery)

        self.assertIsNone(record.expiry_date)
        self.assertEqual(record.stock_after, 20)

        self.assertEqual(
            self.catalogue.get_product(self.dry_barcode).stock, 20
        )

    def assert_rejected(self, message, **changes):
        # capture existing products and delivery records
        before = self.catalogue.get_product(self.barcode)
        dry_before = self.catalogue.get_product(self.dry_barcode)
        history = self.catalogue.get_replenishment_history()

        delivery = self.delivery.copy()
        delivery.update(changes)

        # check that the expected validation error occurs
        with self.assertRaisesRegex(ValueError, message):
            self.manager.replenish_stock(**delivery)

        # rejected deliveries must not modify inventory
        self.assertEqual(
            self.catalogue.get_product(self.barcode), before
        )

        self.assertEqual(
            self.catalogue.get_product(self.dry_barcode), dry_before
        )

        self.assertEqual(
            self.catalogue.get_replenishment_history(), history
        )

    def test_ep03_unknown_product(self):
        # invalid partition - unregistered barcode
        self.assert_rejected(
            "Product not found",
            barcode = "9999999999999"
        )

    def test_ep04_invalid_barcode_type(self):
        # invalid partition - barcode is not a string
        self.assert_rejected(
            "Invalid product barcode",
            barcode = 1234567890123
        )

    def test_ep05_inactive_product(self):
        # invalid partition - inactive product
        self.catalogue.update_product(
            self.barcode, active = False
        )

        self.assert_rejected(
            "Cannot replenish an inactive product"
        )

    def test_ep06_invalid_quantities(self):
        # representative values from invalid quantity partitions
        for quantity in [-10, 0, 2.5, True, "20", None]:
            with self.subTest(quantity = quantity):
                self.assert_rejected(
                    "Quantity must be a positive integer",
                    quantity = quantity
                )

    def test_ep07_excessive_quantity(self):
        # invalid partition - delivery exceeds capacity
        self.assert_rejected(
            "Maximum stock capacity exceeded",
            quantity = 150
        )

    def test_ep08_invalid_supplier(self):
        # invalid supplier information
        for supplier in ["", "   ", None, 123]:
            with self.subTest(supplier = supplier):
                self.assert_rejected(
                    "Invalid supplier information",
                    supplier = supplier
                )

    def test_ep09_invalid_delivery_reference(self):
        # invalid delivery references
        for reference in ["", "   ", None, 123]:
            with self.subTest(reference = reference):
                self.assert_rejected(
                    "Invalid delivery reference",
                    delivery_reference = reference
                )

if __name__ == "__main__":
    unittest.main()