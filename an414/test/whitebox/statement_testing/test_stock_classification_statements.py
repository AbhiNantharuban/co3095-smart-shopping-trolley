# INV-06 - Intelligent Stock Availability Classification
# White-box testing - Statement Testing
# Abhinajan (an414)

import unittest
from dataclasses import replace

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager
from source.inventory.stock_analysis import StockAnalysis


class TestStockClassificationStatements(unittest.TestCase):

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

        self.product = self.catalogue.get_product(self.barcode)
        self.batch = self.catalogue.get_batches(self.barcode)[0]

    def test_st01_classification_statements(self):
        for quantity, active, expected in [
            (0, True, "OUT_OF_STOCK"),
            (10, True, "CRITICALLY_LOW"),
            (11, True, "BELOW_REORDER_THRESHOLD"),
            (25, True, "SUFFICIENT"),
            (10, False, "INACTIVE")
        ]:
            self.assertEqual(
                self.analysis._classify_availability(
                    quantity, 10, 25, active
                ),
                expected
            )

    def test_st02_forecast_statements(self):
        report = self.analysis.get_stock_availability(
            self.barcode, expected_incoming=20
        )

        self.assertEqual(report.projected_status, "SUFFICIENT")

        report = self.analysis.get_stock_availability(
            self.barcode, expected_demand=11
        )

        self.assertEqual(report.projected_shortfall, 1)

        report = self.analysis.get_stock_availability(
            self.barcode, expected_incoming=100
        )

        self.assertIn(
            "Projected stock exceeds maximum capacity",
            report.warnings
        )

        self.catalogue.update_product(self.barcode, active=False)

        report = self.analysis.get_stock_availability(
            self.barcode, expected_incoming=10
        )

        self.assertIn(
            "Incoming stock excluded for inactive product",
            report.warnings
        )

    def test_st03_validation_statements(self):
        for changes in [
            {"critical_threshold": -1},
            {"reorder_threshold": 0},
            {"expected_incoming": -1},
            {"expected_demand": -1}
        ]:
            with self.subTest(changes=changes):
                with self.assertRaises(ValueError):
                    self.analysis.get_stock_availability(
                        self.barcode, **changes
                    )

    def test_st04_stock_integrity_statements(self):
        cases = [
            (replace(self.product, max_stock=0), self.batch),
            (replace(self.product, reserved_stock=11), self.batch),
            (self.product, replace(self.batch, quantity=-1)),
            (self.product, replace(self.batch, damaged_quantity=11)),
            (replace(self.product, stock=9), self.batch)
        ]

        for product, batch in cases:
            with self.subTest(product=product, batch=batch):
                with self.assertRaises(ValueError):
                    self.analysis._validate_stock_information(
                        product, (batch,)
                    )

        self.analysis._validate_stock_information(
            self.product, (self.batch,)
        )


if __name__ == "__main__":
    unittest.main()