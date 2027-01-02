# INV-09 - Automated Restock Recommendations
# White-box testing - Condition Testing
# Abhinajan (an414)

import unittest
from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock_analysis import StockAnalysis


class TestRestockRecommendationsConditions(unittest.TestCase):

    def setUp(self):
        self.catalogue = ProductCatalogue()
        self.analysis = StockAnalysis(self.catalogue)
        self.barcode = "1234567890123"

        self.catalogue.register_product(
            self.barcode, "Milk", "dairy", 1.50, 100, True, True
        )

        self.details = {
            "barcode": self.barcode,
            "average_daily_sales": 5,
            "lead_time_days": 4,
            "safety_stock": 5,
            "expected_incoming": 0,
            "minimum_order_quantity": 1
        }

    def assert_rejected(self, field, values):
        for value in values:
            with self.subTest(field=field, value=value):
                details = self.details.copy()
                details[field] = value

                with self.assertRaises(ValueError):
                    self.analysis.recommend_restock(**details)

    def test_ct01_demand_conditions(self):
        self.assert_rejected(
            "average_daily_sales",
            [None, True, "5", -1, float("nan"), float("inf")]
        )

    def test_ct02_quantity_conditions(self):
        for field in [
            "lead_time_days", "safety_stock", "expected_incoming"
        ]:
            self.assert_rejected(field, [-1, True, 2.5])

    def test_ct03_supplier_conditions(self):
        self.assert_rejected(
            "minimum_order_quantity", [0, -1, True, 2.5]
        )

    def test_ct04_valid_conditions(self):
        result = self.analysis.recommend_restock(**self.details)
        self.assertEqual(result.status, "RESTOCK_REQUIRED")
        self.assertEqual(result.recommended_quantity, 25)


if __name__ == "__main__":
    unittest.main()