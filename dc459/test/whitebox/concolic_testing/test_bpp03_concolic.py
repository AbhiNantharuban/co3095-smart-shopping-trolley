"""Concolic tests for BPP-03.

User Story: BPP-03 - Dynamic Pricing and Weight-Based Calculations
Testing Technique: White-box Concolic Testing
Author: Delix Chacko (dc459)
"""

import unittest
from decimal import Decimal
from source.basket.pricing import calculate_fixed_price, calculate_weight_price, calculate_basket_pricing


class TestBPP03ConcolicTesting(unittest.TestCase):
    def test_cc01_concrete_fixed_and_negated_paths(self):
        # Concrete valid fixed-price execution followed by negated constraint paths
        self.assertEqual(calculate_fixed_price("2.00", 3)["total"], Decimal("6.00"))
        self.assertFalse(calculate_fixed_price("2.00", 0)["success"])
        self.assertFalse(calculate_fixed_price("0.00", 3)["success"])
        self.assertFalse(calculate_fixed_price("2.00", -1)["success"])

    def test_cc02_concrete_weight_and_negated_paths(self):
        # Concrete valid weight-based execution followed by negated constraint paths
        self.assertEqual(calculate_weight_price("4.00", "1.50")["total"], Decimal("6.00"))
        self.assertFalse(calculate_weight_price("4.00", "0")["success"])
        self.assertFalse(calculate_weight_price("0.00", "1.50")["success"])
        self.assertFalse(calculate_weight_price("4.00", "-0.5")["success"])

    def test_cc03_rounding_boundary_path(self):
        # Boundary paths verifying ROUND_HALF_UP behaviour (1.004 -> 1.00, 1.005 -> 1.01)
        self.assertEqual(calculate_weight_price("1.00", "1.004")["total"], Decimal("1.00"))
        self.assertEqual(calculate_weight_price("1.00", "1.005")["total"], Decimal("1.01"))

    def test_cc04_mixed_basket_path(self):
        # Concrete execution combining both fixed and weight-priced items in one basket
        items = [
            {"pricing_type": "fixed", "unit_price": "1.50", "quantity": 2},
            {"pricing_type": "weight", "price_per_kg": "4.00", "weight_kg": "0.5"},
        ]
        r = calculate_basket_pricing(items)
        self.assertTrue(r["success"])
        self.assertEqual(r["total"], Decimal("5.00"))


if __name__ == "__main__":
    unittest.main()
