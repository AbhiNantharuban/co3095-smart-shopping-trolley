"""
Black-Box Testing Technique: Category Partition (CP)
User Story: BPP-08 - Promotion Conflict Resolution and Optimal Discount Selection
Module Under Test: source/basket/promotion_conflict.py (PromotionConflictResolver)
Tools: Python unittest, coverage.py
Purpose: Verify combinations of promotion categories including stackability, active status, tie-breaking rules, and basket recalculation.
Author: dc459
"""
import unittest
from decimal import Decimal
from source.basket.promotion_conflict import PromotionConflictResolver


class TestBPP08CategoryPartition(unittest.TestCase):
    def setUp(self):
        self.resolver = PromotionConflictResolver()
        self.basket = [{"name": "Apple", "price": "5.00"}, {"name": "Juice", "price": "5.00"}]

    # CP-1: Non-stackable vs stackable promotions
    def test_non_stackable_prevents_combination(self):
        self.resolver.register_promotion("NS", "fixed", "4.00", stackable=False)
        self.resolver.register_promotion("S1", "fixed", "2.50", stackable=True)
        self.resolver.register_promotion("S2", "fixed", "2.50", stackable=True)
        r = self.resolver.select_optimal_promotions(self.basket)
        self.assertEqual(r["applied_promotions"], ["S1", "S2"])
        self.assertEqual(r["discount"], Decimal("5.00"))

    # CP-2: Inactive promotion ignored
    def test_inactive_promotion_excluded(self):
        self.resolver.register_promotion("OFF", "fixed", "5.00", active=False)
        r = self.resolver.select_optimal_promotions(self.basket)
        self.assertEqual(r["eligible_promotions"], [])
        self.assertEqual(r["discount"], Decimal("0.00"))

    # CP-3: Equal-value tie-breaking (fewer promotions, then lexicographic ID)
    def test_tie_breaking_consistency(self):
        self.resolver.register_promotion("B_PROMO", "fixed", "4.00", stackable=False)
        self.resolver.register_promotion("A_PROMO", "fixed", "4.00", stackable=False)
        r = self.resolver.select_optimal_promotions(self.basket)
        self.assertEqual(r["applied_promotions"], ["A_PROMO"])

    # CP-4: Recalculation when basket contents change
    def test_recalculation_on_basket_change(self):
        self.resolver.register_promotion("TENOFF", "fixed", "3.00", min_spend="10.00")
        r1 = self.resolver.select_optimal_promotions(self.basket)
        r2 = self.resolver.select_optimal_promotions([{"name": "Apple", "price": "5.00"}])
        self.assertEqual(r1["discount"], Decimal("3.00"))
        self.assertEqual(r2["discount"], Decimal("0.00"))


if __name__ == "__main__":
    unittest.main()