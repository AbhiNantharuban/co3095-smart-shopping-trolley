"""
White-box Testing Technique: Branch Testing (BT)
Module Under Test: source/basket/meal_deal.py (MealDealManager)
Tools: Python unittest, coverage.py
Purpose: Exercise both True and False outcomes for every decision branch in MealDealManager.
"""
import unittest
from decimal import Decimal
from source.basket.meal_deal import MealDealManager


class TestBPP06BranchTesting(unittest.TestCase):
    # BT: exercise True/False branches in _validate_amount() and set_deal_price()
    def test_bt01_deal_price_branches(self):
        mgr = MealDealManager("3.50")
        self.assertFalse(mgr.set_deal_price("Infinity")["success"])
        self.assertTrue(mgr.set_deal_price("4.50")["success"])
        self.assertEqual(mgr.deal_price, Decimal("4.50"))

    # BT: exercise combo_price > deal_price (True) and combo_price <= deal_price (False)
    def test_bt02_combo_saving_branches(self):
        mgr = MealDealManager("3.50")
        cheap_combo = [
            {"name": "Roll", "category": "main", "price": "1.50"},
            {"name": "Apple", "category": "snack", "price": "0.50"},
            {"name": "Water", "category": "drink", "price": "1.00"},
        ]
        expensive_combo = [
            {"name": "Wrap", "category": "main", "price": "3.00"},
            {"name": "Brownie", "category": "snack", "price": "1.50"},
            {"name": "Juice", "category": "drink", "price": "1.50"},
        ]
        self.assertEqual(mgr.evaluate_basket(cheap_combo)["deals_applied"], 0)
        self.assertEqual(mgr.evaluate_basket(expensive_combo)["deals_applied"], 1)

    # BT: exercise _failure() with deal_price=None and deal_price provided
    def test_bt03_failure_helper_branches(self):
        mgr = MealDealManager("3.50")
        r_no_price = mgr.evaluate_basket("bad")
        r_with_price = mgr.set_deal_price("0.00")
        self.assertNotIn("deal_price", r_no_price)
        self.assertIn("deal_price", r_with_price)


if __name__ == "__main__":
    unittest.main()