# INV-08 - Inventory Discrepancy Reconciliation
# White-box testing - Statement Testing
# Abhinajan (an414)

import unittest
from datetime import date, timedelta
from decimal import Decimal

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager


class TestStockReconciliationStatements(unittest.TestCase):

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

    def test_st01_correction_statements(self):
        for count, status in [
            (20, "MATCHED"), (15, "SHORTAGE"), (25, "SURPLUS")
        ]:
            with self.subTest(status=status):
                self.setUp()

                record = self.manager.reconcile_stock(
                    self.barcode, "BATCH-001", "DEL-001", count
                )

                self.assertEqual(record.status, status)
                self.assertEqual(record.stock_after, count)
                self.assertEqual(
                    record.financial_value, Decimal("1.50") * (count - 20)
                )
                self.assertEqual(
                    self.catalogue.get_batches(self.barcode)[0].quantity,
                    count
                )
                self.assertIn(
                    record, self.catalogue.get_reconciliation_history()
                )

    def test_st02_validation_statements(self):
        cases = [
            ("", "DEL-001", 20, 5, False),
            ("BATCH-001", "", 20, 5, False),
            ("BATCH-999", "DEL-001", 20, 5, False),
            ("BATCH-001", "DEL-001", -1, 5, False),
            ("BATCH-001", "DEL-001", 20, -1, False),
            ("BATCH-001", "DEL-001", 20, 5, "yes"),
            ("BATCH-001", "DEL-001", 101, 5, True),
            ("BATCH-001", "DEL-001", 10, 5, False)
        ]

        for case in cases:
            with self.subTest(case=case):
                with self.assertRaises(ValueError):
                    self.manager.reconcile_stock(self.barcode, *case)

                self.assertEqual(
                    self.catalogue.get_product(self.barcode).stock, 20
                )


if __name__ == "__main__":
    unittest.main()