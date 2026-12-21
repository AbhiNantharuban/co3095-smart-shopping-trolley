import unittest
from decimal import Decimal
from source.basket.pricing import calculate_basket_pricing


class TestBPP03LoopTesting(unittest.TestCase):
    def test_lt01_zero_items(self):
        r = calculate_basket_pricing([])
        self.assertTrue(r["success"])
        self.assertEqual(r["total"], Decimal("0.00"))

    def test_lt02_single_item(self):
        r = calculate_basket_pricing([{"pricing_type": "fixed", "unit_price": "2.00", "quantity": 1}])
        self.assertTrue(r["success"])
        self.assertEqual(r["total"], Decimal("2.00"))

    def test_lt03_multiple_items(self):
        items = [
            {"pricing_type": "fixed", "unit_price": "1.50", "quantity": 2},
            {"pricing_type": "weight", "price_per_kg": "4.00", "weight_kg": "0.5"},
            {"pricing_type": "fixed", "unit_price": "0.99", "quantity": 3},
        ]
        r = calculate_basket_pricing(items)
        self.assertTrue(r["success"])
        self.assertEqual(r["total"], Decimal("7.97"))

    def test_lt04_early_exit_on_invalid_item(self):
        items = [
            {"pricing_type": "fixed", "unit_price": "1.50", "quantity": 1},
            {"pricing_type": "weight", "price_per_kg": "4.00", "weight_kg": "0"},
            {"pricing_type": "fixed", "unit_price": "2.00", "quantity": 1},
        ]
        self.assertFalse(calculate_basket_pricing(items)["success"])


if __name__ == "__main__":
    unittest.main()
