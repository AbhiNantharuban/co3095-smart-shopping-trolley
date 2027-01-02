# INV-08 - Inventory Discrepancy Reconciliation
# White-box testing - Manual Concolic Testing
# Abhinajan (an414)

import unittest
from datetime import date, timedelta

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager


class TestStockReconciliationConcolic(unittest.TestCase):

    def test_cc01_reconciliation_paths(self):
        stock = 20
        reserved = 6
        threshold = 5
        capacity = 100

        paths = [
            (stock, False, True, "Matching stock"),
            (stock - 1, False, True, "Shortage"),
            (stock + 1, False, True, "Surplus"),
            (-1, True, False, "Negate non-negative count"),
            (reserved - 1, True, False, "Negate reservation limit"),
            (capacity + 1, True, False, "Negate capacity limit"),
            (stock - threshold - 1, False, False, "Approval required"),
            (stock - threshold - 1, True, True, "Approval granted")
        ]

        for count, approved, success, path in paths:
            with self.subTest(path=path):
                catalogue = ProductCatalogue()
                manager = StockManager(catalogue)
                barcode = "1234567890123"

                catalogue.register_product(
                    barcode, "Milk", "dairy",
                    1.50, capacity, True, True
                )

                manager.replenish_stock(
                    barcode, stock, "Supplier", "DEL-001",
                    "BATCH-001", date.today() + timedelta(days=7)
                )

                manager.reserve_stock(barcode, "TROLLEY-01", reserved)

                if success:
                    manager.reconcile_stock(
                        barcode, "BATCH-001", "DEL-001",
                        count, threshold, approved
                    )
                    expected = count
                else:
                    with self.assertRaises(ValueError):
                        manager.reconcile_stock(
                            barcode, "BATCH-001", "DEL-001",
                            count, threshold, approved
                        )
                    expected = stock

                self.assertEqual(
                    catalogue.get_product(barcode).stock, expected
                )

                print(f"Count={count}, approved={approved}: {path} - PASS")


if __name__ == "__main__":
    unittest.main()