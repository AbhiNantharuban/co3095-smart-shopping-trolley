# INV-06 - Intelligent Stock Availability Classification
# Black-box testing - Boundary Value Analysis
# Abhinajan (an414)

import unittest

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager
from source.inventory.stock_analysis import StockAnalysis


class TestStockClassificationBVA(unittest.TestCase):

    def setUp(self):
        self.catalogue = ProductCatalogue()
        self.manager = StockManager(self.catalogue)
        self.analysis = StockAnalysis(self.catalogue)

        self.barcode = "1234567890123"

        self.catalogue.register_product(
            self.barcode, "Rice", "pantry",
            2.50, 100, False, False
        )

    def test_bva01_classification_boundaries(self):
        cases = [
            (0, "OUT_OF_STOCK"),
            (1, "CRITICALLY_LOW"),
            (9, "CRITICALLY_LOW"),
            (10, "CRITICALLY_LOW"),
            (11, "BELOW_REORDER_THRESHOLD"),
            (24, "BELOW_REORDER_THRESHOLD"),
            (25, "SUFFICIENT"),
            (26, "SUFFICIENT")
        ]

        previous = 0

        for quantity, expected in cases:
            with self.subTest(quantity=quantity):
                if quantity > previous:
                    self.manager.replenish_stock(
                        self.barcode, quantity - previous,
                        "Supplier", f"DEL-{quantity}",
                        f"BATCH-{quantity}"
                    )

                report = self.analysis.get_stock_availability(
                    self.barcode
                )

                self.assertEqual(report.current_status, expected)
                previous = quantity

    def test_bva02_reorder_threshold_boundaries(self):
        for threshold in [0, 101]:
            with self.assertRaisesRegex(
                ValueError, "Invalid reorder threshold"
            ):
                self.analysis.get_stock_availability(
                    self.barcode, reorder_threshold=threshold
                )

        for threshold in [1, 100]:
            report = self.analysis.get_stock_availability(
                self.barcode, reorder_threshold=threshold
            )

            self.assertEqual(report.reorder_threshold, threshold)

    def test_bva03_critical_threshold_boundaries(self):
        for threshold in [-1, 25]:
            with self.assertRaises(ValueError):
                self.analysis.get_stock_availability(
                    self.barcode,
                    critical_threshold=threshold,
                    reorder_threshold=25
                )

        for threshold in [0, 24]:
            report = self.analysis.get_stock_availability(
                self.barcode,
                critical_threshold=threshold,
                reorder_threshold=25
            )

            self.assertEqual(report.critical_threshold, threshold)

    def test_bva04_forecast_shortfall_boundary(self):
        self.manager.replenish_stock(
            self.barcode, 10, "Supplier",
            "DEL-001", "BATCH-001"
        )

        for demand, projected, shortfall in [
            (9, 1, 0),
            (10, 0, 0),
            (11, 0, 1)
        ]:
            with self.subTest(demand=demand):
                report = self.analysis.get_stock_availability(
                    self.barcode, expected_demand=demand
                )

                self.assertEqual(
                    report.projected_available_stock, projected
                )

                self.assertEqual(
                    report.projected_shortfall, shortfall
                )

    def test_bva05_projected_capacity_boundary(self):
        for incoming in [99, 100, 101]:
            report = self.analysis.get_stock_availability(
                self.barcode, expected_incoming=incoming
            )

            self.assertEqual(
                "Projected stock exceeds maximum capacity" in report.warnings,
                incoming > 100
            )


if __name__ == "__main__":
    unittest.main()