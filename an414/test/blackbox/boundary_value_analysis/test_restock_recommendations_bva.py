# INV-09 - Automated Restock Recommendations
# Black-box testing - Boundary Value Analysis
# Abhinajan (an414)

import unittest
from datetime import date, timedelta

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager
from source.inventory.stock_analysis import StockAnalysis


class TestRestockRecommendationsBVA(unittest.TestCase):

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

    def recommend(self, target, **changes):
        return self.analysis.recommend_restock(
            self.barcode, 1, target, **changes
        )

    def test_bva01_restock_threshold(self):
        for target in [19, 20, 21]:
            with self.subTest(target=target):
                result = self.recommend(target)
                self.assertEqual(
                    result.recommended_quantity, max(0, target - 20)
                )

    def test_bva02_storage_capacity(self):
        for target in [99, 100, 101]:
            with self.subTest(target=target):
                result = self.recommend(target)

                if target <= 100:
                    self.assertEqual(result.recommended_quantity, target - 20)
                else:
                    self.assertEqual(result.status, "CONSTRAINT_CONFLICT")

    def test_bva03_minimum_order_boundaries(self):
        for minimum in [79, 80, 81]:
            with self.subTest(minimum=minimum):
                result = self.recommend(
                    21, minimum_order_quantity=minimum
                )

                if minimum <= 80:
                    self.assertEqual(result.recommended_quantity, minimum)
                else:
                    self.assertEqual(result.status, "CONSTRAINT_CONFLICT")

        with self.assertRaises(ValueError):
            self.recommend(21, minimum_order_quantity=0)

    def test_bva04_incoming_stock_boundaries(self):
        for incoming in [79, 80, 81]:
            with self.subTest(incoming=incoming):
                result = self.recommend(20, expected_incoming=incoming)

                expected = (
                    "NO_RESTOCK_REQUIRED" if incoming <= 80
                    else "CONSTRAINT_CONFLICT"
                )

                self.assertEqual(result.status, expected)


if __name__ == "__main__":
    unittest.main()