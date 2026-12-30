# INV-06 - Intelligent Stock Availability Classification
# White-box testing - Branch Testing
# Abhinajan (an414)

import unittest
from dataclasses import replace

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager
from source.inventory.stock_analysis import StockAnalysis


class TestStockClassificationBranches(unittest.TestCase):

    def setUp(self):
        self.catalogue = ProductCatalogue()
        self.manager = StockManager(self.catalogue)
        self.analysis = StockAnalysis(self.catalogue)

        self.barcode = "1234567890123"

        self.catalogue.register_product(
            self.barcode, "Rice", "pantry",
            2.50, 100, False, False
        )

    def test_br01_classification_branches(self):
        for quantity, active, expected in [
            (0, True, "OUT_OF_STOCK"),
            (5, True, "CRITICALLY_LOW"),
            (15, True, "BELOW_REORDER_THRESHOLD"),
            (25, True, "SUFFICIENT"),
            (25, False, "INACTIVE")
        ]:
            self.assertEqual(
                self.analysis._classify_availability(
                    quantity, 10, 25, active
                ),
                expected
            )

    def test_br02_validation_branches(self):
        for changes in [
            {"critical_threshold": -1},
            {"critical_threshold": "10"},
            {"reorder_threshold": 0},
            {"reorder_threshold": "25"},
            {"expected_incoming": -1},
            {"expected_incoming": True},
            {"expected_demand": -1},
            {"expected_demand": "10"}
        ]:
            with self.subTest(changes=changes):
                with self.assertRaises(ValueError):
                    self.analysis.get_stock_availability(
                        self.barcode, **changes
                    )

        report = self.analysis.get_stock_availability(
            self.barcode,
            critical_threshold=5,
            reorder_threshold=20
        )

        self.assertEqual(report.critical_threshold, 5)

    def test_br03_inventory_validation_branches(self):
        self.manager.replenish_stock(
            self.barcode, 10, "Supplier",
            "DEL-001", "BATCH-001"
        )

        product = self.catalogue.get_product(self.barcode)
        batch = self.catalogue.get_batches(self.barcode)[0]

        cases = [
            (replace(product, max_stock=0), batch),
            (replace(product, stock=101), batch),
            (replace(product, reserved_stock=-1), batch),
            (product, replace(batch, quantity=-1)),
            (product, replace(batch, damaged_quantity=11)),
            (replace(product, stock=9), batch),
            (replace(product, reserved_stock=1), batch)
        ]

        for item, stock_batch in cases:
            with self.assertRaises(ValueError):
                self.analysis._validate_stock_information(
                    item, (stock_batch,)
                )

        self.analysis._validate_stock_information(product, (batch,))

    def test_br04_forecast_warning_branches(self):
        self.manager.replenish_stock(
            self.barcode, 25, "Supplier",
            "DEL-001", "BATCH-001"
        )

        report = self.analysis.get_stock_availability(self.barcode)
        self.assertEqual(report.warnings, ())

        report = self.analysis.get_stock_availability(
            self.barcode, expected_demand=26
        )
        self.assertEqual(report.projected_shortfall, 1)

        report = self.analysis.get_stock_availability(
            self.barcode, expected_incoming=76
        )
        self.assertIn(
            "Projected stock exceeds maximum capacity",
            report.warnings
        )

        self.catalogue.update_product(self.barcode, active=False)

        for incoming in [0, 10]:
            report = self.analysis.get_stock_availability(
                self.barcode, expected_incoming=incoming
            )

            self.assertEqual(report.projected_status, "INACTIVE")


if __name__ == "__main__":
    unittest.main()