# INV-06 - Intelligent Stock Availability Classification
# White-box testing - Manual Concolic Testing
# Abhinajan (an414)

import unittest
from dataclasses import replace

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager
from source.inventory.stock_analysis import StockAnalysis


class TestStockClassificationConcolic(unittest.TestCase):

    def setUp(self):
        self.catalogue = ProductCatalogue()
        self.manager = StockManager(self.catalogue)
        self.analysis = StockAnalysis(self.catalogue)
        self.barcode = "1234567890123"

        self.catalogue.register_product(
            self.barcode, "Rice", "pantry",
            2.50, 100, False, False
        )

        self.manager.replenish_stock(
            self.barcode, 10, "Supplier",
            "DEL-001", "BATCH-001"
        )

    def test_ce01_forecast_path_negation(self):
        # initial concrete input: 10 + 20 - 0 = 30
        # negate classification constraints to explore other paths

        cases = [
            (20, 0, "SUFFICIENT"),
            (14, 0, "BELOW_REORDER_THRESHOLD"),
            (0, 0, "CRITICALLY_LOW"),
            (0, 10, "OUT_OF_STOCK"),
            (0, 11, "OUT_OF_STOCK")
        ]

        for incoming, demand, expected in cases:
            report = self.analysis.get_stock_availability(
                self.barcode,
                expected_incoming=incoming,
                expected_demand=demand
            )

            print(
                f"Forecast: 10 + {incoming} - {demand} = "
                f"{10 + incoming - demand}: {report.projected_status}"
            )

            self.assertEqual(report.projected_status, expected)

    def test_ce02_threshold_path_negation(self):
        # initial valid path: 0 <= c < r <= 100
        report = self.analysis.get_stock_availability(
            self.barcode,
            critical_threshold=5,
            reorder_threshold=20
        )

        self.assertEqual(report.reorder_threshold, 20)

        # negate the lower reorder boundary
        with self.assertRaisesRegex(ValueError, "Invalid reorder threshold"):
            self.analysis.get_stock_availability(
                self.barcode, reorder_threshold=0
            )

        # negate c < r
        with self.assertRaisesRegex(ValueError, "Invalid critical"):
            self.analysis.get_stock_availability(
                self.barcode,
                critical_threshold=20,
                reorder_threshold=20
            )

    def test_ce03_inventory_path_negation(self):
        product = self.catalogue.get_product(self.barcode)
        batch = self.catalogue.get_batches(self.barcode)[0]

        self.analysis._validate_stock_information(
            product, (batch,)
        )

        # negate reserved + damaged <= quantity
        # q = 10, reserved = 0, damaged = 11
        with self.assertRaises(ValueError):
            self.analysis._validate_stock_information(
                product,
                (replace(batch, damaged_quantity=11),)
            )

        # negate total batch quantity = recorded stock
        with self.assertRaises(ValueError):
            self.analysis._validate_stock_information(
                replace(product, stock=9),
                (batch,)
            )

    def test_ce04_active_product_path_negation(self):
        report = self.analysis.get_stock_availability(
            self.barcode, expected_incoming=20
        )

        self.assertEqual(report.projected_available_stock, 30)

        # negate active product condition
        self.catalogue.update_product(self.barcode, active=False)

        report = self.analysis.get_stock_availability(
            self.barcode, expected_incoming=20
        )

        self.assertEqual(report.projected_status, "INACTIVE")
        self.assertEqual(report.projected_available_stock, 0)


if __name__ == "__main__":
    unittest.main()