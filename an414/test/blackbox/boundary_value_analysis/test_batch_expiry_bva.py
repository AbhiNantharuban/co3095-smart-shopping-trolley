# INV-05 - Batch Expiry Tracking and Stock Rotation
# Black-box testing - Boundary Value Analysis
# Abhinajan (an414)

import unittest
from datetime import date, timedelta

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager
from source.inventory.stock_analysis import StockAnalysis


class TestBatchExpiryBVA(unittest.TestCase):

    def setUp(self):
        self.catalogue = ProductCatalogue()
        self.manager = StockManager(self.catalogue)
        self.analysis = StockAnalysis(self.catalogue)

        self.barcode = "1234567890123"
        self.expiry = date.today() + timedelta(days = 7)

        self.catalogue.register_product(
            self.barcode, "Milk", "dairy",
            1.50, 100, True, True
        )

        self.manager.replenish_stock(
            self.barcode, 10, "Supplier",
            "DEL-001", "BATCH-001", self.expiry
        )

    def test_bva01_expiry_boundary(self):
        # one day before, on and after expiry
        for days, expected in [
            (1, "APPROACHING_EXPIRY"),
            (0, "APPROACHING_EXPIRY"),
            (-1, "EXPIRED")
        ]:
            with self.subTest(days = days):
                result = self.analysis.get_expiry_statuses(
                    self.barcode,
                    as_of = self.expiry - timedelta(days = days)
                )[0]

                self.assertEqual(result.status, expected)

    def test_bva02_warning_boundary(self):
        # below, at and above the warning threshold
        for days, expected in [
            (2, "APPROACHING_EXPIRY"),
            (3, "APPROACHING_EXPIRY"),
            (4, "VALID")
        ]:
            with self.subTest(days = days):
                result = self.analysis.get_expiry_statuses(
                    self.barcode,
                    as_of = self.expiry - timedelta(days = days)
                )[0]

                self.assertEqual(result.status, expected)

    def test_bva03_warning_period_minimum(self):
        with self.assertRaises(ValueError):
            self.analysis.get_expiry_statuses(
                self.barcode, warning_days = -1
            )

        for period, expected in [
            (0, "VALID"),
            (1, "APPROACHING_EXPIRY")
        ]:
            with self.subTest(period = period):
                result = self.analysis.get_expiry_statuses(
                    self.barcode,
                    warning_days = period,
                    as_of = self.expiry - timedelta(days = 1)
                )[0]

                self.assertEqual(result.status, expected)

    def test_bva04_available_stock_boundary(self):
        self.manager.reserve_stock(
            self.barcode, "TROLLEY-01", 8
        )

        for expected in [2, 1, 0]:
            with self.subTest(available = expected):
                report = self.analysis.get_expiry_report(
                    self.barcode
                )

                self.assertEqual(report.available_stock, expected)

                batches = self.analysis.get_rotation_batches(
                    self.barcode
                )

                self.assertEqual(len(batches), int(expected > 0))

                if expected > 0:
                    self.manager.reserve_stock(
                        self.barcode, "TROLLEY-01", 1
                    )


if __name__ == "__main__":
    unittest.main()