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


if __name__ == "__main__":
    unittest.main()