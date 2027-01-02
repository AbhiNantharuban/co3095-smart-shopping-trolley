# INV-07 - Damaged Stock Processing and Write Offs
# White-box testing - Branch Testing
# Abhinajan (an414)

import unittest
from datetime import date, timedelta

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager


class TestStockWriteOffBranches(unittest.TestCase):

    def setUp(self):
        self.catalogue = ProductCatalogue()
        self.manager = StockManager(self.catalogue)
        self.barcode = "1234567890123"

        self.catalogue.register_product(
            self.barcode, "Milk", "dairy", 1.50, 100, True, True
        )

        self.manager.replenish_stock(
            self.barcode, 20, "Supplier", "DEL-001",
            "BATCH-001", date.today() + timedelta(days=7)
        )

    def write_off(self, quantity, reference="WO-001"):
        return self.manager.write_off_stock(
            self.barcode, "BATCH-001", "DEL-001",
            quantity, "damaged", reference
        )

    def test_br01_duplicate_reference_branches(self):
        self.write_off(5)

        with self.assertRaises(ValueError):
            self.write_off(5)

        self.write_off(5, "WO-002")
        self.assertEqual(
            len(self.catalogue.get_write_off_history()), 2
        )

    def test_br02_stock_quantity_branches(self):
        with self.assertRaises(ValueError):
            self.write_off(21)

        self.write_off(20)
        self.assertEqual(
            self.catalogue.get_product(self.barcode).stock, 0
        )

    def test_br03_reserved_stock_branches(self):
        self.manager.reserve_stock(self.barcode, "TROLLEY-01", 5)

        with self.assertRaises(ValueError):
            self.write_off(16)

        self.write_off(15)
        self.assertEqual(self.manager.get_available_stock(self.barcode), 0)

    def test_br04_batch_lookup_branches(self):
        with self.assertRaises(ValueError):
            self.manager.write_off_stock(
                self.barcode, "BATCH-999", "DEL-001",
                1, "damaged", "WO-001"
            )

        self.write_off(1)
        self.assertEqual(
            self.catalogue.get_product(self.barcode).stock, 19
        )


if __name__ == "__main__":
    unittest.main()