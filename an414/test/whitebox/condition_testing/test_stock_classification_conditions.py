# INV-06 - Intelligent Stock Availability Classification
# White-box testing - Condition Testing
# Abhinajan (an414)

import unittest
from dataclasses import replace

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager
from source.inventory.stock_analysis import StockAnalysis


class TestStockClassificationConditions(unittest.TestCase):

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

    def test_ct01_product_stock_conditions(self):
        for changes in [
            {"max_stock": True},
            {"max_stock": 0},
            {"stock": "10"},
            {"reserved_stock": False},
            {"reserved_stock": -1},
            {"reserved_stock": 11},
            {"stock": 101}
        ]:
            with self.subTest(changes=changes):
                with self.assertRaises(ValueError):
                    self.analysis._validate_stock_information(
                        replace(self.product, **changes),
                        (self.batch,)
                    )

        self.analysis._validate_stock_information(
            self.product, (self.batch,)
        )

    def test_ct02_batch_stock_conditions(self):
        for changes in [
            {"quantity": True},
            {"reserved_quantity": -1},
            {"damaged_quantity": -1},
            {"damaged_quantity": 11},
            {"quantity": 9}
        ]:
            with self.subTest(changes=changes):
                with self.assertRaises(ValueError):
                    self.analysis._validate_stock_information(
                        self.product,
                        (replace(self.batch, **changes),)
                    )

        with self.assertRaises(ValueError):
            self.analysis._validate_stock_information(
                replace(self.product, reserved_stock=1),
                (self.batch,)
            )

    def test_ct03_threshold_and_forecast_conditions(self):
        for changes in [
            {"reorder_threshold": True},
            {"reorder_threshold": 0},
            {"reorder_threshold": 101},
            {"critical_threshold": True},
            {"critical_threshold": -1},
            {"critical_threshold": 25},
            {"expected_incoming": True},
            {"expected_incoming": -1},
            {"expected_demand": True},
            {"expected_demand": -1}
        ]:
            with self.subTest(changes=changes):
                with self.assertRaises(ValueError):
                    self.analysis.get_stock_availability(
                        self.barcode, **changes
                    )

        self.assertEqual(
            self.analysis.get_stock_availability(
                self.barcode
            ).available_stock,
            10
        )

    def test_ct04_inactive_incoming_conditions(self):
        warning = "Incoming stock excluded for inactive product"

        for incoming in [0, 10]:
            report = self.analysis.get_stock_availability(
                self.barcode, expected_incoming=incoming
            )
            self.assertNotIn(warning, report.warnings)

        self.catalogue.update_product(self.barcode, active=False)

        for incoming in [0, 10]:
            report = self.analysis.get_stock_availability(
                self.barcode, expected_incoming=incoming
            )

            self.assertEqual(
                warning in report.warnings,
                incoming > 0
            )


if __name__ == "__main__":
    unittest.main()