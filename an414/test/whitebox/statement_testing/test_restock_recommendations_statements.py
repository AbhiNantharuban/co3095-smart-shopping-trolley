# INV-09 - Automated Restock Recommendations
# White-box testing - Statement Testing
# Abhinajan (an414)

import unittest
from datetime import date, timedelta

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager
from source.inventory.stock_analysis import StockAnalysis


class TestRestockRecommendationsStatements(unittest.TestCase):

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

    def test_st01_recommendation_statements(self):
        cases = [
            (10, 0, 1, "NO_RESTOCK_REQUIRED", 0),
            (30, 0, 1, "RESTOCK_REQUIRED", 10),
            (30, 0, 15, "RESTOCK_REQUIRED", 15),
            (30, 0, 81, "CONSTRAINT_CONFLICT", 0),
            (30, 81, 1, "CONSTRAINT_CONFLICT", 0)
        ]

        for target, incoming, minimum, status, quantity in cases:
            with self.subTest(target=target, incoming=incoming, minimum=minimum):
                result = self.analysis.recommend_restock(
                    self.barcode, 1, target,
                    expected_incoming=incoming,
                    minimum_order_quantity=minimum
                )

                self.assertEqual(result.status, status)
                self.assertEqual(result.recommended_quantity, quantity)

        self.catalogue.update_product(self.barcode, active=False)
        result = self.analysis.recommend_restock(self.barcode, 5, 7)

        self.assertEqual(result.status, "INACTIVE")

    def test_st02_validation_statements(self):
        cases = [
            (-1, 4, 0, 0, 1),
            ("5", 4, 0, 0, 1),
            (5, -1, 0, 0, 1),
            (5, 4, -1, 0, 1),
            (5, 4, 0, -1, 1),
            (5, 4, 0, 0, 0)
        ]

        for case in cases:
            with self.subTest(case=case):
                with self.assertRaises(ValueError):
                    self.analysis.recommend_restock(self.barcode, *case)


if __name__ == "__main__":
    unittest.main()