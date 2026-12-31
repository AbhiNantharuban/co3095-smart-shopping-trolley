"""
White-box Testing Technique: Condition Testing (CT)
Module Under Test: source/basket/meal_deal.py (MealDealManager)
Tools: Python unittest, coverage.py
Purpose: Test individual atomic boolean validation conditions (bool, None, NaN, Infinity, non-string name/category, zero, negative).
"""
import unittest
from source.basket.meal_deal import MealDealManager


class TestBPP06ConditionTesting(unittest.TestCase):
    # CT: verify each atomic invalid condition in _validate_amount() and _validate_item() evaluates to failure
    def test_ct01_validation_conditions(self):
        mgr = MealDealManager("3.50")
        self.assertFalse(mgr.set_deal_price(False)["success"])
        self.assertFalse(mgr.set_deal_price(None)["success"])
        self.assertFalse(mgr.set_deal_price("NaN")["success"])
        self.assertFalse(mgr.set_deal_price("Infinity")["success"])
        self.assertFalse(mgr.set_deal_price("0.00")["success"])
        self.assertFalse(mgr.set_deal_price("-0.01")["success"])
        self.assertFalse(mgr.evaluate_basket([{"name": 123, "category": "main", "price": "1.00"}])["success"])
        self.assertFalse(mgr.evaluate_basket([{"name": "Wrap", "category": None, "price": "1.00"}])["success"])
        self.assertFalse(mgr.evaluate_basket([{"name": "Wrap", "category": "main", "price": "bad"}])["success"])


if __name__ == "__main__":
    unittest.main()