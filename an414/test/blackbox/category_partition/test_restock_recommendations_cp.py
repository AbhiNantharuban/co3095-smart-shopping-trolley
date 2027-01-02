# INV-09 - Automated Restock Recommendations
# Black-box testing - Category Partitioning
# Abhinajan (an414)

import unittest
from datetime import date, timedelta

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager
from source.inventory.stock_analysis import StockAnalysis


class TestRestockRecommendationsCP(unittest.TestCase):

    def test_cp01_replenishment_categories(self):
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

        # sales, lead time, safety, incoming, minimum, status, order
        cases = [
            (0, 5, 0, 0, 1, "NO_RESTOCK_REQUIRED", 0),
            (5, 4, 10, 0, 1, "RESTOCK_REQUIRED", 10),
            (5, 4, 10, 5, 1, "RESTOCK_REQUIRED", 5),
            (5, 4, 10, 10, 1, "NO_RESTOCK_REQUIRED", 0),
            (5, 4, 10, 0, 15, "RESTOCK_REQUIRED", 15),
            (30, 4, 0, 0, 1, "CONSTRAINT_CONFLICT", 0),
            (5, 4, 10, 0, 81, "CONSTRAINT_CONFLICT", 0),
            (5, 4, 10, 81, 1, "CONSTRAINT_CONFLICT", 0)
        ]

        for sales, lead, safety, incoming, minimum, status, order in cases:
            with self.subTest(sales=sales, incoming=incoming, minimum=minimum):
                result = analysis.recommend_restock(
                    barcode, sales, lead, safety, incoming, minimum
                )

                self.assertEqual(result.status, status)
                self.assertEqual(result.recommended_quantity, order)

        self.assertEqual(catalogue.get_product(barcode).stock, 20)


if __name__ == "__main__":
    unittest.main()