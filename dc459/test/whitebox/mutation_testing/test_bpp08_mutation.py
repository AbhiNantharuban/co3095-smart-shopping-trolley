"""
User Story: BPP-08 - Promotion Conflict Resolution and Optimal Discount Selection
White-box Testing Technique: Mutation Testing
Module Under Test: source/basket/promotion_conflict.py (PromotionConflictResolver)
Tools: Python unittest, coverage.py
Author: dc459
Purpose: Kill relational and tie-breaking mutants across minimum spend boundaries and single-versus-combined promotion selection.
"""
import unittest
from decimal import Decimal
from source.basket.promotion_conflict import PromotionConflictResolver


class TestBPP08MutationTesting(unittest.TestCase):
    def test_kills_relational_and_tiebreak_mutants(self):
        r = PromotionConflictResolver()
        # Distinguishes `<` vs `<=` on min_spend
        r.register_promotion("EXACT", "fixed", "5.00", min_spend="10.00")
        res = r.select_optimal_promotions([{"name": "Item", "price": "10.00"}])
        self.assertEqual(res["discount"], Decimal("5.00"))

        # Distinguishes single promo vs pair of equal total
        r2 = PromotionConflictResolver()
        r2.register_promotion("SINGLE", "fixed", "6.00", stackable=False)
        r2.register_promotion("PAIR1", "fixed", "3.00")
        r2.register_promotion("PAIR2", "fixed", "3.00")
        res2 = r2.select_optimal_promotions([{"name": "Item", "price": "10.00"}])
        self.assertEqual(res2["applied_promotions"], ["SINGLE"])


if __name__ == "__main__":
    unittest.main()