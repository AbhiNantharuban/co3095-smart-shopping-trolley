# INV-08 - Inventory Discrepancy Reconciliation
# White-box testing - Manual Symbolic Execution
# Abhinajan (an414)

import unittest
from datetime import date, timedelta

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager


class TestStockReconciliationSymbolic(unittest.TestCase):

    def test_se01_reconciliation_paths(self):

        paths = [
            (-1, True, None),
            (5, True, None),
            (101, True, None),
            (14, False, None),
            (14, True, "SHORTAGE"),
            (20, False, "MATCHED"),
            (25, False, "SURPLUS")
        ]

        for count, approved, status in paths:
            with self.subTest(count=count, approved=approved):
                catalogue = ProductCatalogue()
                manager = StockManager(catalogue)
                barcode = "1234567890123"

                catalogue.register_product(
                    barcode, "Milk", "dairy", 1.50, 100, True, True
                )

                manager.replenish_stock(
                    barcode, 20, "Supplier", "DEL-001",
                    "BATCH-001", date.today() + timedelta(days=7)
                )

                manager.reserve_stock(barcode, "TROLLEY-01", 6)

                if status is None:
                    with self.assertRaises(ValueError):
                        manager.reconcile_stock(
                            barcode, "BATCH-001", "DEL-001",
                            count, approved=approved
                        )
                    expected = 20
                else:
                    record = manager.reconcile_stock(
                        barcode, "BATCH-001", "DEL-001",
                        count, approved=approved
                    )
                    self.assertEqual(record.status, status)
                    expected = count

                self.assertEqual(
                    catalogue.get_product(barcode).stock, expected
                )


if __name__ == "__main__":
    unittest.main()