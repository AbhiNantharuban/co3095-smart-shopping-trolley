# INV-09 - Automated Restock Recommendations
# White-box testing - Manual Symbolic Execution
# Abhinajan (an414)

import unittest
from datetime import date, timedelta

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager
from source.inventory.stock_analysis import StockAnalysis


class TestRestockRecommendationsSymbolic(unittest.TestCase):

    def test_se01_recommendation_paths(self):
        catalogue = ProductCatalogue()
        manager = StockManager(catalogue)
        analysis = StockAnalysis(catalogue)
        barcode = "1234567890123"

        catalogue.register_product(
            barcode, "Milk", "dairy", 1.50, 100, True, True
        )

        manager.replenish_stock(
            barcode, 20, "Supplier", "DEL-001",
            "BATCH-001", date.today() + timedelta(days=7)
        )

        paths = [
            (20, 0, 1, "NO_RESTOCK_REQUIRED", 0),
            (21, 0, 1, "RESTOCK_REQUIRED", 1),
            (30, 0, 15, "RESTOCK_REQUIRED", 15),
            (101, 0, 1, "CONSTRAINT_CONFLICT", 0),
            (30, 0, 81, "CONSTRAINT_CONFLICT", 0),
            (20, 81, 1, "CONSTRAINT_CONFLICT", 0)
        ]

        for target, incoming, minimum, status, quantity in paths:
            with self.subTest(target=target, incoming=incoming, minimum=minimum):
                result = analysis.recommend_restock(
                    barcode, 1, target,
                    expected_incoming=incoming,
                    minimum_order_quantity=minimum
                )

                self.assertEqual(result.status, status)
                self.assertEqual(result.recommended_quantity, quantity)

        catalogue.update_product(barcode, active=False)

        result = analysis.recommend_restock(barcode, 1, 30)
        self.assertEqual(result.status, "INACTIVE")
        self.assertEqual(result.recommended_quantity, 0)


if __name__ == "__main__":
    unittest.main()