"""
User Story: BPP-08 - Promotion Conflict Resolution and Optimal Discount Selection
White-box Testing Technique: Loop Testing
Module Under Test: source/basket/promotion_conflict.py (PromotionConflictResolver)
Tools: Python unittest, coverage.py
Author: dc459
Purpose: Verify loop behaviour for zero, single, and multiple promotion evaluations during optimal discount selection.
"""
import unittest
from decimal import Decimal
from source.basket.promotion_conflict import PromotionConflictResolver


class TestBPP08LoopTesting(unittest.TestCase):
    def test_loop_zero_one_and_multiple_promotions(self):
        r = PromotionConflictResolver()
        basket = [{"name": "Item", "price": "20.00"}]

        # 0 promotions
        res0 = r.select_optimal_promotions(basket)
        self.assertEqual(res0["applied_promotions"], [])

        # 1 promotion
        r.register_promotion("P1", "fixed", "3.00")
        res1 = r.select_optimal_promotions(basket)
        self.assertEqual(res1["applied_promotions"], ["P1"])

        # 3 promotions
        r.register_promotion("P2", "fixed", "4.00")
        r.register_promotion("P3", "fixed", "5.00")
        res3 = r.select_optimal_promotions(basket)
        self.assertEqual(res3["discount"], Decimal("12.00"))


if __name__ == "__main__":
    unittest.main()