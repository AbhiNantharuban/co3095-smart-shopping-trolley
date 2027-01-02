# INV-08 - Inventory Discrepancy Reconciliation
# Black-box testing - Boundary Value Analysis
# Abhinajan (an414)

import unittest
from datetime import date, timedelta

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager


class TestStockReconciliationBVA(unittest.TestCase):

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

    def check_count(self, count, success, approved=False):
        if success:
            record = self.manager.reconcile_stock(
                self.barcode, "BATCH-001", "DEL-001",
                count, approved=approved
            )
            self.assertEqual(record.stock_after, count)
        else:
            with self.assertRaises(ValueError):
                self.manager.reconcile_stock(
                    self.barcode, "BATCH-001", "DEL-001",
                    count, approved=approved
                )

            self.assertEqual(
                self.catalogue.get_product(self.barcode).stock, 20
            )

    def test_bva01_physical_count_boundaries(self):
        for count in [-1, 0, 1, 99, 100, 101]:
            with self.subTest(count=count):
                self.setUp()
                self.check_count(count, 0 <= count <= 100, True)

    def test_bva02_approval_boundaries(self):
        for count in [14, 15, 16, 24, 25, 26]:
            with self.subTest(count=count):
                self.setUp()
                self.check_count(count, abs(count - 20) <= 5)

    def test_bva03_reserved_stock_boundaries(self):
        for count in [5, 6, 7]:
            with self.subTest(count=count):
                self.setUp()
                self.manager.reserve_stock(self.barcode, "TROLLEY-01", 6)
                self.check_count(count, count >= 6, True)


if __name__ == "__main__":
    unittest.main()