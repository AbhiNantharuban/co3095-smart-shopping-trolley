"""Loop tests for BPP-03.

User Story: BPP-03 - Dynamic Pricing and Weight-Based Calculations
Testing Technique: White-box Loop Testing
Author: Delix Chacko (dc459)
"""

import unittest
from decimal import Decimal
from source.basket.pricing import calculate_basket_pricing


class TestBPP03LoopTesting(unittest.TestCase):
    def test_lt01_zero_items(self):
        # 0 loop iterations: empty basket returns a total of 0.00
        r = calculate_basket_pricing([])
        self.assertTrue(r["success"])
        self.assertEqual(r["total"], Decimal("0.00"))

    def test_lt02_single_item(self):
        # 1 loop iteration: single fixed-price item
        r = calculate_basket_pricing([{"pricing_type": "fixed", "unit_price": "2.00", "quantity": 1}])
        self.assertTrue(r["success"])
        self.assertEqual(r["total"], Decimal("2.00"))

    def test_lt03_multiple_items(self):
        # Multiple loop iterations: mix of fixed and weight-based items
        items = [
            {"pricing_type": "fixed", "unit_price": "1.50", "quantity": 2},
            {"pricing_type": "weight", "price_per_kg": "4.00", "weight_kg": "0.5"},
            {"pricing_type": "fixed", "unit_price": "0.99", "quantity": 3},
        ]
        r = calculate_basket_pricing(items)
        self.assertTrue(r["success"])
        self.assertEqual(r["total"], Decimal("7.97"))

    def test_lt04_early_exit_on_invalid_item(self):
        # Early exit: loop terminates and fails on the invalid middle item (weight_kg = 0)
        items = [
            {"pricing_type": "fixed", "unit_price": "1.50", "quantity": 1},
            {"pricing_type": "weight", "price_per_kg": "4.00", "weight_kg": "0"},
            {"pricing_type": "fixed", "unit_price": "2.00", "quantity": 1},
        ]
        self.assertFalse(calculate_basket_pricing(items)["success"])


if __name__ == "__main__":
    unittest.main()
