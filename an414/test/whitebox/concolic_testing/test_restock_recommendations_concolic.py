# INV-09 - Automated Restock Recommendations
# White-box testing - Manual Concolic Testing
# Abhinajan (an414)

import unittest
from datetime import date, timedelta

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager
from source.inventory.stock_analysis import StockAnalysis


class TestRestockRecommendationsConcolic(unittest.TestCase):

    def test_cc01_replenishment_paths(self):
        stock = 20
        capacity = 100
        remaining = capacity - stock
        barcode = "1234567890123"

        catalogue = ProductCatalogue()
        manager = StockManager(catalogue)
        analysis = StockAnalysis(catalogue)

        catalogue.register_product(
            barcode, "Milk", "dairy", 1.50, capacity, True, True
        )

        manager.replenish_stock(
            barcode, stock, "Supplier", "DEL-001",
            "BATCH-001", date.today() + timedelta(days=7)
        )

        paths = [
            (stock, 0, 1, "NO_RESTOCK_REQUIRED"),
            (stock + 1, 0, 1, "RESTOCK_REQUIRED"),
            (capacity + 1, 0, 1, "CONSTRAINT_CONFLICT"),
            (stock + 1, 0, remaining + 1, "CONSTRAINT_CONFLICT"),
            (stock, remaining + 1, 1, "CONSTRAINT_CONFLICT"),
            (capacity, 0, 1, "RESTOCK_REQUIRED")
        ]

        for target, incoming, minimum, status in paths:
            with self.subTest(target=target, incoming=incoming, minimum=minimum):
                result = analysis.recommend_restock(
                    barcode, 1, target,
                    expected_incoming=incoming,
                    minimum_order_quantity=minimum
                )

                self.assertEqual(result.status, status)

                print(
                    f"Target={target}, incoming={incoming}, "
                    f"minimum={minimum}: {status} - PASS"
                )

        self.assertEqual(catalogue.get_product(barcode).stock, stock)


if __name__ == "__main__":
    unittest.main()