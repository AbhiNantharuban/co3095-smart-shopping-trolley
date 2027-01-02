# INV-07 - Damaged Stock Processing and Write Offs
# White-box testing - Statement Testing
# Abhinajan (an414)

import unittest
from decimal import Decimal
from datetime import date, timedelta

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager


class TestStockWriteOffStatements(unittest.TestCase):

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

    def test_st01_successful_write_off_statements(self):
        record = self.manager.write_off_stock(
            self.barcode, "BATCH-001", "DEL-001",
            5, "damaged", "WO-001"
        )

        self.assertEqual(record.financial_value, Decimal("7.50"))
        self.assertEqual(record.stock_before, 20)
        self.assertEqual(record.stock_after, 15)
        self.assertEqual(self.manager.get_available_stock(self.barcode), 15)
        self.assertIn(record, self.catalogue.get_write_off_history())

    def test_st02_validation_statements(self):
        self.manager.reserve_stock(self.barcode, "TROLLEY-01", 5)

        cases = [
            ("INVALID", "DEL-001", 1, "damaged", "WO-001"),
            ("BATCH-001", "INVALID", 1, "damaged", "WO-001"),
            ("BATCH-001", "DEL-001", 0, "damaged", "WO-001"),
            ("BATCH-001", "DEL-001", 1, "invalid", "WO-001"),
            ("BATCH-001", "DEL-001", 1, "damaged", ""),
            ("BATCH-001", "DEL-001", 21, "damaged", "WO-001"),
            ("BATCH-001", "DEL-001", 16, "damaged", "WO-001")
        ]

        for case in cases:
            with self.subTest(case=case):
                with self.assertRaises(ValueError):
                    self.manager.write_off_stock(self.barcode, *case)

                self.assertEqual(
                    self.catalogue.get_product(self.barcode).stock, 20
                )
                self.assertEqual(
                    len(self.catalogue.get_write_off_history()), 0
                )


if __name__ == "__main__":
    unittest.main()