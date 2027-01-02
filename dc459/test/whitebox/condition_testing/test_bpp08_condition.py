"""
User Story: BPP-08 - Promotion Conflict Resolution and Optimal Discount Selection
White-box Testing Technique: Condition Testing
Module Under Test: source/basket/promotion_conflict.py (PromotionConflictResolver)
Tools: Python unittest, coverage.py
Author: dc459
Purpose: Test individual boolean sub-conditions for amount validation, code validation, and eligible product filtering.
"""
import unittest
from source.basket.promotion_conflict import PromotionConflictResolver


class TestBPP08ConditionTesting(unittest.TestCase):
    def test_validate_amount_bool_and_none_conditions(self):
        r = PromotionConflictResolver()
        self.assertFalse(r.register_promotion("B1", "fixed", True)["success"])
        self.assertFalse(r.register_promotion("B2", "fixed", None)["success"])

    def test_code_empty_vs_non_string_conditions(self):
        r = PromotionConflictResolver()
        self.assertFalse(r.register_promotion(123, "fixed", "1.00")["success"])
        self.assertFalse(r.register_promotion("   ", "fixed", "1.00")["success"])

    def test_product_filter_matches_and_misses(self):
        r = PromotionConflictResolver()
        r.register_promotion("ONLY", "fixed", "2.00", eligible_products=["Tea"])
        miss = r.select_optimal_promotions([{"name": "Coffee", "price": "5.00"}])
        hit = r.select_optimal_promotions([{"name": "Tea", "price": "5.00"}])
        self.assertEqual(miss["eligible_promotions"], [])
        self.assertEqual(hit["eligible_promotions"], ["ONLY"])


if __name__ == "__main__":
    unittest.main()