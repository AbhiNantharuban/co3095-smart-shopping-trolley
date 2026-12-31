"""
White-box Testing Technique: Loop Testing (LT)
Module Under Test: source/basket/meal_deal.py (MealDealManager)
Tools: Python unittest, coverage.py
Purpose: Verify 0, 1, and multiple iterations for both the item-validation loop and the combo-pairing loop.
"""
import unittest
from decimal import Decimal
from source.basket.meal_deal import MealDealManager


class TestBPP06LoopTesting(unittest.TestCase):
    # LT: 0 iterations (empty basket)
    def test_lt01_zero_items(self):
        mgr = MealDealManager("3.50")
        r = mgr.evaluate_basket([])
        self.assertTrue(r["success"])
        self.assertEqual(r["deals_applied"], 0)
        self.assertEqual(r["final_total"], Decimal("0.00"))

    # LT: 1 deal iteration
    def test_lt02_single_deal(self):
        mgr = MealDealManager("3.50")
        items = [
            {"name": "Wrap", "category": "main", "price": "2.50"},
            {"name": "Crisps", "category": "snack", "price": "1.00"},
            {"name": "Water", "category": "drink", "price": "1.00"},
        ]
        self.assertEqual(mgr.evaluate_basket(items)["deals_applied"], 1)

    # LT: 3 deal iterations in one basket
    def test_lt03_multiple_deals(self):
        mgr = MealDealManager("3.50")
        items = []
        for i in range(3):
            items.append({"name": f"Main{i}", "category": "main", "price": "3.00"})
            items.append({"name": f"Snack{i}", "category": "snack", "price": "1.00"})
            items.append({"name": f"Drink{i}", "category": "drink", "price": "1.50"})
        r = mgr.evaluate_basket(items)
        self.assertEqual(r["deals_applied"], 3)
        self.assertEqual(r["final_total"], Decimal("10.50"))


if __name__ == "__main__":
    unittest.main()