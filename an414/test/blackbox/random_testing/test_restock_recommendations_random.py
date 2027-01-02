# INV-09 - Automated Restock Recommendations
# Black-box testing - Random Testing
# Abhinajan (an414)

import random
import unittest
from datetime import date, timedelta

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager
from source.inventory.stock_analysis import StockAnalysis


class TestRestockRecommendationsRandom(unittest.TestCase):

    def test_rt01_random_recommendations(self):
        rng = random.Random(42)
        barcode = "1234567890123"

        for _ in range(100):
            stock = rng.randint(1, 100)
            reserved = rng.randint(0, stock)
            sales = rng.randint(0, 20)
            lead = rng.randint(0, 7)
            safety = rng.randint(0, 20)
            incoming = rng.randint(0, 100)
            minimum = rng.randint(1, 20)

            catalogue = ProductCatalogue()
            manager = StockManager(catalogue)
            analysis = StockAnalysis(catalogue)

            catalogue.register_product(
                barcode, "Milk", "dairy", 1.50, 100, True, True
            )

            manager.replenish_stock(
                barcode, stock, "Supplier", "DEL-001",
                "BATCH-001", date.today() + timedelta(days=7)
            )

            if reserved:
                manager.reserve_stock(barcode, "TROLLEY-01", reserved)

            with self.subTest(stock=stock, sales=sales, lead=lead,
                              reserved=reserved, safety=safety,
                              incoming=incoming, minimum=minimum):

                result = analysis.recommend_restock(
                    barcode, sales, lead, safety, incoming, minimum
                )

                required = sales * lead + safety - (stock - reserved) - incoming
                capacity = 100 - stock - incoming

                if capacity < 0:
                    status, expected = "CONSTRAINT_CONFLICT", 0
                elif required <= 0:
                    status, expected = "NO_RESTOCK_REQUIRED", 0
                elif max(required, minimum) > capacity:
                    status, expected = "CONSTRAINT_CONFLICT", 0
                else:
                    status = "RESTOCK_REQUIRED"
                    expected = max(required, minimum)

                self.assertEqual(result.status, status)
                self.assertEqual(result.recommended_quantity, expected)
                self.assertEqual(catalogue.get_product(barcode).stock, stock)


if __name__ == "__main__":
    unittest.main()