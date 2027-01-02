"""
White-box Testing Technique: Statement Testing (ST)
Module Under Test: source/basket/meal_deal.py (MealDealManager)
Tools: Python unittest, coverage.py
Purpose: Ensure every executable statement in initialization, price updates, item validation, and basket evaluation is reached.
"""
import unittest
from decimal import Decimal
from source.basket.meal_deal import MealDealManager


class TestBPP06StatementTesting(unittest.TestCase):
    # ST: execute the ValueError raise statement in __init__() for invalid deal prices
    def test_st01_init_invalid_raises(self):
        with self.assertRaises(ValueError):
            MealDealManager("-3.50")

    # ST: execute valid and invalid return statements in set_deal_price() and _validate_amount()
    def test_st02_set_deal_price_and_validation_paths(self):
        mgr = MealDealManager()
        self.assertFalse(mgr.set_deal_price(True)["success"])
        self.assertFalse(mgr.set_deal_price(None)["success"])
        self.assertFalse(mgr.set_deal_price("bad")["success"])
        self.assertFalse(mgr.set_deal_price("NaN")["success"])
        self.assertFalse(mgr.set_deal_price("0.00")["success"])
        self.assertTrue(mgr.set_deal_price("4.00")["success"])
        self.assertEqual(mgr.deal_price, Decimal("4.00"))

    # ST: execute all validation failure statements in evaluate_basket() and _validate_item()
    def test_st03_evaluate_invalid_inputs(self):
        mgr = MealDealManager()
        self.assertFalse(mgr.evaluate_basket("not-a-list")["success"])
        self.assertFalse(mgr.evaluate_basket(["not-a-dict"])["success"])
        self.assertFalse(mgr.evaluate_basket([{"name": "", "category": "main", "price": "2.00"}])["success"])
        self.assertFalse(mgr.evaluate_basket([{"name": "Wrap", "category": "   ", "price": "2.00"}])["success"])
        self.assertFalse(mgr.evaluate_basket([{"name": "Wrap", "category": "main", "price": "-1.00"}])["success"])

    # ST: execute all category append statements, sorting, combo savings, and return dict construction
    def test_st04_evaluate_all_categories_and_combo(self):
        mgr = MealDealManager("3.50")
        items = [
            {"name": "Sandwich", "category": "main", "price": "3.00"},
            {"name": "Crisps", "category": "snack", "price": "1.00"},
            {"name": "Cola", "category": "drink", "price": "1.25"},
            {"name": "Soap", "category": "other", "price": "2.00"},
        ]
        r = mgr.evaluate_basket(items)
        self.assertTrue(r["success"])
        self.assertEqual(r["deals_applied"], 1)
        self.assertEqual(r["ineligible_count"], 1)


if __name__ == "__main__":
    unittest.main()