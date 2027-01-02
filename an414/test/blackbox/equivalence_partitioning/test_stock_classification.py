# INV-06 - Intelligent Stock Availability Classification
# Black-box testing - Equivalence Partitioning
# Abhinajan (an414)

import unittest
from dataclasses import replace
from datetime import date, timedelta

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager
from source.inventory.stock_analysis import StockAnalysis


class TestStockClassificationEP(unittest.TestCase):

    def setUp(self):
        self.catalogue = ProductCatalogue()
        self.manager = StockManager(self.catalogue)
        self.analysis = StockAnalysis(self.catalogue)

        self.today = date.today()
        self.barcode = "1234567890123"
        self.delivery_count = 0

        self.catalogue.register_product(
            self.barcode, "Milk", "dairy",
            1.50, 100, True, True
        )

    def deliver(self, quantity, days=7):
        self.delivery_count += 1

        return self.manager.replenish_stock(
            self.barcode, quantity, "Supplier",
            f"DEL-{self.delivery_count}",
            f"BATCH-{self.delivery_count}",
            self.today + timedelta(days=days)
        )

    def test_ep01_stock_classifications(self):
        cases = [
            (0, "OUT_OF_STOCK"),
            (5, "CRITICALLY_LOW"),
            (10, "BELOW_REORDER_THRESHOLD"),
            (10, "SUFFICIENT")
        ]

        for delivery, expected in cases:
            with self.subTest(expected=expected):
                if delivery:
                    self.deliver(delivery)

                report = self.analysis.get_stock_availability(
                    self.barcode
                )

                self.assertEqual(report.current_status, expected)

    def test_ep02_custom_thresholds(self):
        self.deliver(12)

        report = self.analysis.get_stock_availability(
            self.barcode,
            critical_threshold=3,
            reorder_threshold=15
        )

        self.assertEqual(report.current_status, "BELOW_REORDER_THRESHOLD")
        self.assertEqual(report.critical_threshold, 3)
        self.assertEqual(report.reorder_threshold, 15)

    def test_ep03_expected_incoming_stock(self):
        report = self.analysis.get_stock_availability(
            self.barcode,
            expected_incoming=30,
            expected_demand=5
        )

        self.assertEqual(report.available_stock, 0)
        self.assertEqual(report.current_status, "OUT_OF_STOCK")
        self.assertEqual(report.projected_available_stock, 25)
        self.assertEqual(report.projected_status, "SUFFICIENT")

    def test_ep04_expected_demand_shortfall(self):
        self.deliver(30)

        report = self.analysis.get_stock_availability(
            self.barcode,
            expected_incoming=5,
            expected_demand=40
        )

        self.assertEqual(report.current_status, "SUFFICIENT")
        self.assertEqual(report.projected_status, "OUT_OF_STOCK")
        self.assertEqual(report.projected_available_stock, 0)
        self.assertEqual(report.projected_shortfall, 5)

        self.assertIn(
            "Expected demand exceeds forecast stock",
            report.warnings
        )

    def test_ep05_expired_damaged_reserved_stock(self):
        self.deliver(10, days=1)
        self.deliver(30, days=7)

        self.manager.reserve_stock(
            self.barcode, "TROLLEY-01", 15
        )

        self.catalogue._batches["DEL-2"] = replace(
            self.catalogue._batches["DEL-2"],
            damaged_quantity=4
        )

        before = self.catalogue.get_batches(self.barcode)

        report = self.analysis.get_stock_availability(
            self.barcode,
            as_of=self.today + timedelta(days=2)
        )

        self.assertEqual(report.physical_stock, 40)
        self.assertEqual(report.reserved_stock, 15)
        self.assertEqual(report.unusable_stock, 14)
        self.assertEqual(report.available_stock, 21)
        self.assertEqual(report.current_status, "BELOW_REORDER_THRESHOLD")

        self.assertEqual(
            self.catalogue.get_batches(self.barcode), before
        )

    def test_ep06_inactive_product(self):
        self.deliver(10)

        self.catalogue.update_product(
            self.barcode, active=False
        )

        report = self.analysis.get_stock_availability(
            self.barcode, expected_incoming=40
        )

        self.assertEqual(report.current_status, "INACTIVE")
        self.assertEqual(report.projected_status, "INACTIVE")
        self.assertEqual(report.available_stock, 0)
        self.assertEqual(report.projected_available_stock, 0)

    def test_ep07_invalid_product(self):
        for barcode in ["9999999999999", None, 123, ""]:
            with self.subTest(barcode=barcode):
                with self.assertRaises(ValueError):
                    self.analysis.get_stock_availability(barcode)

    def test_ep08_invalid_thresholds(self):
        for threshold in [-1, 25, True, 2.5, "3"]:
            with self.subTest(critical=threshold):
                with self.assertRaises(ValueError):
                    self.analysis.get_stock_availability(
                        self.barcode,
                        critical_threshold=threshold
                    )

        for threshold in [0, 101, True, 2.5, "25"]:
            with self.subTest(reorder=threshold):
                with self.assertRaises(ValueError):
                    self.analysis.get_stock_availability(
                        self.barcode,
                        reorder_threshold=threshold
                    )

    def test_ep09_invalid_forecast_quantities(self):
        for value in [-1, True, 2.5, "10", None]:
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    self.analysis.get_stock_availability(
                        self.barcode, expected_incoming=value
                    )

                with self.assertRaises(ValueError):
                    self.analysis.get_stock_availability(
                        self.barcode, expected_demand=value
                    )

    def test_ep10_projected_capacity_warning(self):
        self.deliver(95)

        report = self.analysis.get_stock_availability(
            self.barcode, expected_incoming=10
        )

        self.assertEqual(report.projected_available_stock, 105)

        self.assertIn(
            "Projected stock exceeds maximum capacity",
            report.warnings
        )

    def test_ep11_small_capacity_product(self):
        barcode = "9876543210987"

        self.catalogue.register_product(
            barcode, "Rice", "pantry",
            2.50, 1, False, False
        )

        report = self.analysis.get_stock_availability(barcode)

        self.assertEqual(report.critical_threshold, 0)
        self.assertEqual(report.reorder_threshold, 1)
        self.assertEqual(report.current_status, "OUT_OF_STOCK")


if __name__ == "__main__":
    unittest.main()