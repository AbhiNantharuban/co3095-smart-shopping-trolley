# INV-05 - Batch Expiry Tracking and Stock Rotation
# White-box testing - Manual Concolic Testing
# Abhinajan (an414)

import unittest
from dataclasses import replace
from datetime import date, timedelta

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager
from source.inventory.stock_analysis import StockAnalysis


class TestBatchExpiryConcolic(unittest.TestCase):

    def setUp(self):
        self.catalogue = ProductCatalogue()
        self.manager = StockManager(self.catalogue)
        self.analysis = StockAnalysis(self.catalogue)

        self.barcode = "1234567890123"
        self.expiry = date.today() + timedelta(days=7)

        self.catalogue.register_product(
            self.barcode, "Milk", "dairy",
            1.50, 100, True, True
        )

        self.manager.replenish_stock(
            self.barcode, 10, "Supplier", "DEL-001",
            "BATCH-001", self.expiry
        )

    def test_ce01_expiry_path_negation(self):
        # initial concrete input: d = 7, w = 3
        # path: d >= 0 and d > w
        days = 7
        warning = 3

        def execute(d):
            result = self.analysis.get_expiry_statuses(
                self.barcode,
                warning_days=warning,
                as_of=self.expiry - timedelta(days=d)
            )[0]

            print(f"d={d}, w={warning}: {result.status}")
            return result.status

        self.assertEqual(execute(days), "VALID")

        # negate d > w while preserving d >= 0
        days = warning
        self.assertEqual(execute(days), "APPROACHING_EXPIRY")

        # negate d >= 0
        days = -1
        self.assertEqual(execute(days), "EXPIRED")

    def test_ce02_availability_path_negation(self):
        self.manager.reserve_stock(
            self.barcode, "TROLLEY-01", 3
        )

        self.catalogue._batches["DEL-001"] = replace(
            self.catalogue._batches["DEL-001"],
            damaged_quantity=2
        )

        # initial path: q - damaged - reserved > 0
        # 10 - 2 - 3 = 5
        report = self.analysis.get_expiry_report(self.barcode)
        self.assertEqual(report.available_stock, 5)
        self.assertTrue(
            self.analysis.get_rotation_batches(self.barcode)
        )

        # negate the availability condition
        # solve 10 - 2 - r <= 0, giving r = 8
        self.manager.reserve_stock(
            self.barcode, "TROLLEY-01", 5
        )

        report = self.analysis.get_expiry_report(self.barcode)
        self.assertEqual(report.available_stock, 0)
        self.assertEqual(
            self.analysis.get_rotation_batches(self.barcode), ()
        )


if __name__ == "__main__":
    unittest.main()