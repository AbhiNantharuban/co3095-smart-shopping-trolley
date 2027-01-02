# INV-06 - Intelligent Stock Availability Classification
# White-box testing - Manual Symbolic Execution
# Abhinajan (an414)

import unittest
from dataclasses import replace

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager
from source.inventory.stock_analysis import StockAnalysis


class TestStockClassificationSymbolic(unittest.TestCase):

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

    def test_se01_classification_paths(self):
        # q = available stock, c = critical, r = reorder
        # P1: inactive
        # P2: active and q = 0
        # P3: active and 0 < q <= c
        # P4: active and c < q < r
        # P5: active and q >= r

        for quantity, active, expected in [
            (10, False, "INACTIVE"),
            (0, True, "OUT_OF_STOCK"),
            (5, True, "CRITICALLY_LOW"),
            (15, True, "BELOW_REORDER_THRESHOLD"),
            (25, True, "SUFFICIENT")
        ]:
            self.assertEqual(
                self.analysis._classify_availability(
                    quantity, 10, 25, active
                ),
                expected
            )

    def test_se02_threshold_paths(self):
        # valid constraint: 1 <= r <= 100 and 0 <= c < r

        self.assertEqual(
            self.analysis._validate_thresholds(
                self.product, 5, 20
            ),
            (5, 20)
        )

        for critical, reorder in [
            (5, 0), (5, 101), (-1, 20), (20, 20)
        ]:
            with self.assertRaises(ValueError):
                self.analysis._validate_thresholds(
                    self.product, critical, reorder
                )

    def test_se03_inventory_integrity_paths(self):
        # q >= 0, reserved >= 0, damaged >= 0
        # reserved + damaged <= q
        # sum of batch quantities = recorded stock

        self.analysis._validate_stock_information(
            self.product, (self.batch,)
        )

        for product, batch in [
            (replace(self.product, max_stock=0), self.batch),
            (replace(self.product, reserved_stock=-1), self.batch),
            (self.product, replace(self.batch, quantity=-1)),
            (self.product, replace(self.batch, damaged_quantity=11)),
            (replace(self.product, stock=9), self.batch)
        ]:
            with self.assertRaises(ValueError):
                self.analysis._validate_stock_information(
                    product, (batch,)
                )

    def test_se04_forecast_paths(self):
        # f = available + incoming - demand
        # available = 10

        for incoming, demand, projected, shortfall in [
            (20, 5, 25, 0),
            (0, 10, 0, 0),
            (0, 11, 0, 1),
            (91, 0, 101, 0)
        ]:
            report = self.analysis.get_stock_availability(
                self.barcode,
                expected_incoming=incoming,
                expected_demand=demand
            )

            self.assertEqual(
                report.projected_available_stock, projected
            )
            self.assertEqual(report.projected_shortfall, shortfall)

        for changes in [
            {"expected_incoming": -1},
            {"expected_demand": -1}
        ]:
            with self.assertRaises(ValueError):
                self.analysis.get_stock_availability(
                    self.barcode, **changes
                )

        self.catalogue.update_product(self.barcode, active=False)

        report = self.analysis.get_stock_availability(
            self.barcode, expected_incoming=20
        )

        self.assertEqual(report.projected_status, "INACTIVE")
        self.assertEqual(report.projected_available_stock, 0)


if __name__ == "__main__":
    unittest.main()