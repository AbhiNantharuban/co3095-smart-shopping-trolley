# INV-09 - Automated Restock Recommendations
# White-box testing - Loop Testing
# Abhinajan (an414)

import unittest
from datetime import date, timedelta

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager
from source.inventory.stock_analysis import StockAnalysis


class TestRestockRecommendationsLoops(unittest.TestCase):

    def test_lt01_batch_iterations(self):
        barcode = "1234567890123"

        for count in [0, 1, 2, 5]:
            with self.subTest(count=count):
                catalogue = ProductCatalogue()
                manager = StockManager(catalogue)
                analysis = StockAnalysis(catalogue)

                catalogue.register_product(
                    barcode, "Milk", "dairy", 1.50, 100, True, True
                )

                for i in range(count):
                    manager.replenish_stock(
                        barcode, 10, "Supplier",
                        f"DEL-{i}", f"BATCH-{i}",
                        date.today() + timedelta(days=7)
                    )

                result = analysis.recommend_restock(barcode, 10, 6)

                self.assertEqual(result.available_stock, count * 10)
                self.assertEqual(
                    result.recommended_quantity, 60 - count * 10
                )

    def test_lt02_validation_loop(self):
        catalogue = ProductCatalogue()
        analysis = StockAnalysis(catalogue)
        barcode = "1234567890123"

        catalogue.register_product(
            barcode, "Milk", "dairy", 1.50, 100, True, True
        )

        for lead, safety, incoming in [
            (-1, 0, 0),
            (4, -1, 0),
            (4, 0, -1)
        ]:
            with self.subTest(lead=lead, safety=safety, incoming=incoming):
                with self.assertRaises(ValueError):
                    analysis.recommend_restock(
                        barcode, 5, lead, safety, incoming
                    )

        result = analysis.recommend_restock(barcode, 5, 4, 0, 0)
        self.assertEqual(result.recommended_quantity, 20)


if __name__ == "__main__":
    unittest.main()