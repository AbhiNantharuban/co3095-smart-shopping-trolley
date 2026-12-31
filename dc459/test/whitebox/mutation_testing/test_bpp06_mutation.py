"""
White-box Testing Technique: Mutation Testing (MT)
Module Under Test: source/basket/meal_deal.py (MealDealManager)
Tools: Python unittest, coverage.py
Purpose: Kill arithmetic, relational, and sorting-order mutants in meal deal discount logic.
"""
import unittest
from decimal import Decimal
from source.basket.meal_deal import MealDealManager


class TestBPP06MutationTesting(unittest.TestCase):
    # MT: kills mutant changing saving = combo_price - deal_price to addition
    def test_mt01_saving_subtracts_not_adds(self):
        mgr = MealDealManager("3.50")
        items = [
            {"name": "Wrap", "category": "main", "price": "3.00"},
            {"name": "Crisps", "category": "snack", "price": "1.00"},
            {"name": "Cola", "category": "drink", "price": "1.00"},
        ]
        r = mgr.evaluate_basket(items)
        self.assertEqual(r["discount"], Decimal("1.50"))
        self.assertNotEqual(r["discount"], Decimal("8.50"))

    # MT: kills mutant changing reverse=True to reverse=False in optimal pairing sort
    def test_mt02_sorts_highest_price_first(self):
        mgr = MealDealManager("3.50")
        items = [
            {"name": "Cheap Main", "category": "main", "price": "1.00"},
            {"name": "Expensive Main", "category": "main", "price": "4.00"},
            {"name": "Snack", "category": "snack", "price": "1.00"},
            {"name": "Drink", "category": "drink", "price": "1.00"},
        ]
        r = mgr.evaluate_basket(items)
        self.assertEqual(r["deals_applied"], 1)
        self.assertEqual(r["combos"][0]["main"], "Expensive Main")

    # MT: kills relational mutant changing (combo_price > deal_price) to (>=)
    def test_mt03_equal_combo_price_does_not_apply_deal(self):
        mgr = MealDealManager("3.50")
        items = [
            {"name": "Main", "category": "main", "price": "2.00"},
            {"name": "Snack", "category": "snack", "price": "0.75"},
            {"name": "Drink", "category": "drink", "price": "0.75"},
        ]
        self.assertEqual(mgr.evaluate_basket(items)["deals_applied"], 0)

    # MT: kills relational mutant changing (deal_price <= 0) to (< 0)
    def test_mt04_zero_deal_price_rejected(self):
        mgr = MealDealManager()
        self.assertFalse(mgr.set_deal_price("0.00")["success"])


if __name__ == "__main__":
    unittest.main()