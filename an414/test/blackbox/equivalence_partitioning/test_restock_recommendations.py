# INV-09 - Automated Restock Recommendations
# Black-box testing - Equivalence Partitioning
# Abhinajan (an414)

import unittest
from dataclasses import replace
from datetime import date, timedelta

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager
from source.inventory.stock_analysis import StockAnalysis


class TestRestockRecommendationsEP(unittest.TestCase):

    def setUp(self):
        self.catalogue = ProductCatalogue()
        self.manager = StockManager(self.catalogue)
        self.analysis = StockAnalysis(self.catalogue)
        self.barcode = "1234567890123"

        self.catalogue.register_product(
            self.barcode, "Milk", "dairy", 1.50, 100, True, True
        )

        self.manager.replenish_stock(
            self.barcode, 20, "Supplier", "DEL-001",
            "BATCH-001", date.today() + timedelta(days=7)
        )

        self.details = {
            "barcode": self.barcode,
            "average_daily_sales": 5,
            "lead_time_days": 4,
            "safety_stock": 10
        }

    def recommend(self, **changes):
        details = self.details.copy()
        details.update(changes)
        return self.analysis.recommend_restock(**details)

    def test_ep01_restock_required(self):
        result = self.recommend(expected_incoming=5)

        self.assertEqual(result.status, "RESTOCK_REQUIRED")
        self.assertEqual(result.target_stock, 30)
        self.assertEqual(result.recommended_quantity, 5)
        self.assertEqual(
            self.catalogue.get_product(self.barcode).stock, 20
        )

    def test_ep02_sufficient_stock(self):
        result = self.recommend(safety_stock=0)
        self.assertEqual(result.status, "NO_RESTOCK_REQUIRED")
        self.assertEqual(result.recommended_quantity, 0)

    def test_ep03_fractional_demand(self):
        result = self.recommend(
            average_daily_sales=2.5, lead_time_days=9, safety_stock=0
        )
        self.assertEqual(result.lead_time_demand, 23)
        self.assertEqual(result.recommended_quantity, 3)

    def test_ep04_minimum_supplier_order(self):
        result = self.recommend(minimum_order_quantity=15)
        self.assertEqual(result.recommended_quantity, 15)

    def test_ep05_conflicting_constraints(self):
        for changes in [
            {"average_daily_sales": 30},
            {"minimum_order_quantity": 81},
            {"expected_incoming": 81}
        ]:
            with self.subTest(changes=changes):
                result = self.recommend(**changes)
                self.assertEqual(result.status, "CONSTRAINT_CONFLICT")
                self.assertEqual(result.recommended_quantity, 0)
                self.assertIsNotNone(result.warning)

    def test_ep06_unavailable_stock_excluded(self):
        self.manager.reserve_stock(self.barcode, "TROLLEY-01", 5)

        batch = self.catalogue.get_batches(self.barcode)[0]
        self.catalogue._batches["DEL-001"] = replace(
            batch, damaged_quantity=2
        )

        self.manager.replenish_stock(
            self.barcode, 10, "Supplier", "DEL-002",
            "BATCH-002", date.today() + timedelta(days=1)
        )

        result = self.recommend(as_of=date.today() + timedelta(days=2))

        self.assertEqual(result.available_stock, 13)
        self.assertEqual(result.recommended_quantity, 17)

    def test_ep07_inactive_product(self):
        self.catalogue.update_product(self.barcode, active=False)
        result = self.recommend()
        self.assertEqual(result.status, "INACTIVE")
        self.assertEqual(result.recommended_quantity, 0)

    def test_ep08_invalid_product_and_demand(self):
        for changes in [
            {"barcode": "9999999999999"},
            {"barcode": None},
            {"average_daily_sales": -1},
            {"average_daily_sales": True},
            {"average_daily_sales": "5"},
            {"average_daily_sales": float("nan")},
            {"average_daily_sales": float("inf")}
        ]:
            with self.subTest(changes=changes):
                with self.assertRaises(ValueError):
                    self.recommend(**changes)

    def test_ep09_invalid_supplier_information(self):
        for changes in [
            {"lead_time_days": -1},
            {"lead_time_days": 2.5},
            {"safety_stock": -1},
            {"expected_incoming": -1},
            {"minimum_order_quantity": 0},
            {"minimum_order_quantity": True}
        ]:
            with self.subTest(changes=changes):
                with self.assertRaises(ValueError):
                    self.recommend(**changes)


if __name__ == "__main__":
    unittest.main()