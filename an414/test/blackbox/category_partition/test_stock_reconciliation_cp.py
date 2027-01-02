# INV-08 - Inventory Discrepancy Reconciliation
# Black-box testing - Category Partitioning
# Abhinajan (an414)

import unittest
from datetime import date, timedelta

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager


class TestStockReconciliationCP(unittest.TestCase):

    def test_cp01_reconciliation_categories(self):

        cases = [
            (20, 0, False, True),
            (18, 0, False, True),
            (22, 0, False, True),
            (10, 0, False, False),
            (30, 0, False, False),
            (10, 0, True, True),
            (30, 0, True, True),
            (5, 6, True, False),
            (6, 6, True, True),
            (101, 0, True, False)
        ]

        for count, reserved, approved, success in cases:
            with self.subTest(count=count, reserved=reserved,
                              approved=approved):

                catalogue = ProductCatalogue()
                manager = StockManager(catalogue)
                barcode = "1234567890123"

                catalogue.register_product(
                    barcode, "Milk", "dairy",
                    1.50, 100, True, True
                )

                manager.replenish_stock(
                    barcode, 20, "Supplier", "DEL-001",
                    "BATCH-001", date.today() + timedelta(days=7)
                )

                if reserved:
                    manager.reserve_stock(barcode, "TROLLEY-01", reserved)

                if success:
                    manager.reconcile_stock(
                        barcode, "BATCH-001", "DEL-001",
                        count, approved=approved
                    )
                    expected = count
                else:
                    with self.assertRaises(ValueError):
                        manager.reconcile_stock(
                            barcode, "BATCH-001", "DEL-001",
                            count, approved=approved
                        )
                    expected = 20

                self.assertEqual(
                    catalogue.get_product(barcode).stock, expected
                )


if __name__ == "__main__":
    unittest.main()