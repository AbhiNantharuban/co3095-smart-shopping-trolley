"""
White-box Testing Technique: Concolic Testing (CC)
Module Under Test: source/basket/meal_deal.py (MealDealManager)
Tools: Python unittest, coverage.py
Purpose: Combine concrete execution with manual constraint negation to cover valid/invalid deal prices and combo threshold boundaries.
"""
import unittest
from decimal import Decimal
from source.basket.meal_deal import MealDealManager


class TestBPP06ConcolicTesting(unittest.TestCase):
    # CC: concrete valid deal_price="3.50" (B > 0), then negated constraints B <= 0 ("0.00", "-1.00")
    def test_cc01_concrete_and_negated_deal_price_paths(self):
        mgr = MealDealManager("3.50")
        self.assertTrue(mgr.set_deal_price("3.50")["success"])
        self.assertFalse(mgr.set_deal_price("0.00")["success"])
        self.assertFalse(mgr.set_deal_price("-1.00")["success"])
        self.assertEqual(mgr.deal_price, Decimal("3.50"))

    # CC: concrete combo £5.00 > £3.50, then negated combo boundary pair £3.50 (no deal) vs £3.51 (deal)
    def test_cc02_concrete_and_negated_combo_threshold_paths(self):
        mgr = MealDealManager("3.50")
        for main_price, expected_deals in [("3.00", 1), ("1.50", 0), ("1.51", 1)]:
            items = [
                {"name": "Main", "category": "main", "price": main_price},
                {"name": "Snack", "category": "snack", "price": "1.00"},
                {"name": "Drink", "category": "drink", "price": "1.00"},
            ]
            self.assertEqual(mgr.evaluate_basket(items)["deals_applied"], expected_deals)


if __name__ == "__main__":
    unittest.main()