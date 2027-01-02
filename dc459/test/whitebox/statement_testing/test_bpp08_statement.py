"""
User Story: BPP-08 - Promotion Conflict Resolution and Optimal Discount Selection
White-box Testing Technique: Statement Testing
Module Under Test: source/basket/promotion_conflict.py (PromotionConflictResolver)
Tools: Python unittest, coverage.py
Author: dc459
Purpose: Execute every statement in PromotionConflictResolver including validation failures, valid registration, lookup, and optimal selection.
"""
import unittest
from source.basket.promotion_conflict import PromotionConflictResolver


class TestBPP08StatementTesting(unittest.TestCase):
    def test_all_core_statements(self):
        resolver = PromotionConflictResolver()
        # Trigger validation error statements
        self.assertFalse(resolver.register_promotion("", "fixed", "1")["success"])
        self.assertFalse(resolver.register_promotion("A", "fixed", None)["success"])
        self.assertFalse(resolver.register_promotion("A", "fixed", "inf")["success"])
        self.assertFalse(resolver.register_promotion("A", "fixed", "-1")["success"])
        self.assertFalse(resolver.register_promotion("A", "fixed", "1", min_spend="-1")["success"])
        self.assertFalse(resolver.register_promotion("A", "fixed", "1", eligible_products=[])["success"])
        self.assertFalse(resolver.register_promotion("A", "fixed", "1", eligible_products=[""])["success"])
        self.assertFalse(resolver.register_promotion("A", "fixed", "1", stackable="yes")["success"])
        self.assertFalse(resolver.register_promotion("A", "fixed", "1", incompatible_with="B")["success"])
        self.assertFalse(resolver.register_promotion("A", "fixed", "1", incompatible_with=[""])["success"])
        self.assertFalse(resolver.register_promotion("A", "fixed", "1", active="yes")["success"])

        # Valid statements + self-conflict ignored
        self.assertTrue(resolver.register_promotion("A", "fixed", "5.00", incompatible_with=["A"])["success"])
        self.assertIsNone(resolver.get_promotion(""))
        self.assertIsNone(resolver.get_promotion("MISSING"))

        # Basket validation error statements
        self.assertFalse(resolver.select_optimal_promotions(["bad"])["success"])
        self.assertFalse(resolver.select_optimal_promotions([{"name": "", "price": "1"}])["success"])
        self.assertFalse(resolver.select_optimal_promotions([{"name": "X", "price": "bad"}])["success"])

        # No eligible promotions statement
        self.assertEqual(resolver.select_optimal_promotions([{"name": "X", "price": "0.00"}])["eligible_promotions"], [])


if __name__ == "__main__":
    unittest.main()