# INV-09 - Automated Restock Recommendations
# White-box testing - Branch Testing
# Abhinajan (an414)

import unittest
from datetime import date, timedelta

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager
from source.inventory.stock_analysis import StockAnalysis


class TestRestockRecommendationsBranches(unittest.TestCase):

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

    def test_br01_active_product_branches(self):
        result = self.analysis.recommend_restock(self.barcode, 5, 6)
        self.assertEqual(result.status, "RESTOCK_REQUIRED")

        self.catalogue.update_product(self.barcode, active=False)
        result = self.analysis.recommend_restock(self.barcode, 5, 6)
        self.assertEqual(result.status, "INACTIVE")

    def test_br02_restock_required_branches(self):
        for target, status in [
            (19, "NO_RESTOCK_REQUIRED"),
            (21, "RESTOCK_REQUIRED"),
            (101, "CONSTRAINT_CONFLICT")
        ]:
            with self.subTest(target=target):
                result = self.analysis.recommend_restock(
                    self.barcode, 1, target
                )
                self.assertEqual(result.status, status)

    def test_br03_incoming_capacity_branches(self):
        for incoming, status in [
            (80, "NO_RESTOCK_REQUIRED"),
            (81, "CONSTRAINT_CONFLICT")
        ]:
            with self.subTest(incoming=incoming):
                result = self.analysis.recommend_restock(
                    self.barcode, 1, 20,
                    expected_incoming=incoming
                )
                self.assertEqual(result.status, status)

    def test_br04_supplier_constraint_branches(self):
        for minimum, expected in [(80, 80), (81, 0)]:
            with self.subTest(minimum=minimum):
                result = self.analysis.recommend_restock(
                    self.barcode, 5, 6,
                    minimum_order_quantity=minimum
                )
                self.assertEqual(result.recommended_quantity, expected)


if __name__ == "__main__":
    unittest.main()