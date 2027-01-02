"""
User Story: BPP-08 - Promotion Conflict Resolution and Optimal Discount Selection
White-box Testing Technique: Concolic Testing
Module Under Test: source/basket/promotion_conflict.py (PromotionConflictResolver)
Tools: Python unittest, coverage.py
Author: dc459
Purpose: Combine concrete execution with systematic condition flipping across minimum spend, active status, and stackability rules.
"""
import unittest
from decimal import Decimal
from source.basket.promotion_conflict import PromotionConflictResolver


class TestBPP08ConcolicTesting(unittest.TestCase):
    def test_concolic_condition_flips(self):
        # Run 1 (seed): active=True, eligible_total >= min_spend, stackable=True
        r = PromotionConflictResolver()
        r.register_promotion("C1", "fixed", "4.00", min_spend="10.00", stackable=True, active=True)
        res1 = r.select_optimal_promotions([{"name": "Item", "price": "15.00"}])
        self.assertEqual(res1["discount"], Decimal("4.00"))

        # Run 2 (flip eligible_total >= min_spend -> False)
        res2 = r.select_optimal_promotions([{"name": "Item", "price": "9.00"}])
        self.assertEqual(res2["discount"], Decimal("0.00"))

        # Run 3 (flip active -> False)
        r_inactive = PromotionConflictResolver()
        r_inactive.register_promotion("C1", "fixed", "4.00", active=False)
        res3 = r_inactive.select_optimal_promotions([{"name": "Item", "price": "15.00"}])
        self.assertEqual(res3["discount"], Decimal("0.00"))

        # Run 4 (flip stackable -> False with second promo)
        r_conflict = PromotionConflictResolver()
        r_conflict.register_promotion("C1", "fixed", "4.00", stackable=False)
        r_conflict.register_promotion("C2", "fixed", "6.00", stackable=True)
        res4 = r_conflict.select_optimal_promotions([{"name": "Item", "price": "15.00"}])
        self.assertEqual(res4["applied_promotions"], ["C2"])


if __name__ == "__main__":
    unittest.main()