"""
Black-Box Testing Technique: Boundary Value Analysis (BVA)
User Story: BPP-08 - Promotion Conflict Resolution and Optimal Discount Selection
Module Under Test: source/basket/promotion_conflict.py (PromotionConflictResolver)
Tools: Python unittest, coverage.py
Purpose: Verify behaviour at minimum, exact, and maximum boundaries for discount values, percentages, minimum spend, and capped basket totals.
Author: dc459
"""
import unittest
from decimal import Decimal
from source.basket.promotion_conflict import PromotionConflictResolver


class TestBPP08BoundaryValueAnalysis(unittest.TestCase):
    def setUp(self):
        self.resolver = PromotionConflictResolver()

    # BVA-1: Minimum discount value (0.00 invalid, 0.01 valid)
    def test_value_boundaries(self):
        r_zero = self.resolver.register_promotion("ZERO", "fixed", "0.00")
        r_min = self.resolver.register_promotion("MIN", "fixed", "0.01")
        self.assertFalse(r_zero["success"])
        self.assertTrue(r_min["success"])

    # BVA-2: Percentage upper boundary (100.00 valid, 100.01 invalid)
    def test_percentage_upper_boundaries(self):
        r_100 = self.resolver.register_promotion("MAX", "percentage", "100.00")
        r_over = self.resolver.register_promotion("OVER", "percentage", "100.01")
        self.assertTrue(r_100["success"])
        self.assertFalse(r_over["success"])

    # BVA-3: min_spend exact boundary (9.99 ineligible, 10.00 eligible)
    def test_min_spend_exact_boundary(self):
        self.resolver.register_promotion("TEN", "fixed", "2.00", min_spend="10.00")
        r_below = self.resolver.select_optimal_promotions([{"name": "Item", "price": "9.99"}])
        r_exact = self.resolver.select_optimal_promotions([{"name": "Item", "price": "10.00"}])
        self.assertEqual(r_below["applied_promotions"], [])
        self.assertEqual(r_exact["applied_promotions"], ["TEN"])

    # BVA-4: Discount capped at basket total (no negative final_total)
    def test_discount_capped_at_total(self):
        self.resolver.register_promotion("BIG", "fixed", "50.00")
        r = self.resolver.select_optimal_promotions([{"name": "Pen", "price": "3.00"}])
        self.assertEqual(r["discount"], Decimal("3.00"))
        self.assertEqual(r["final_total"], Decimal("0.00"))


if __name__ == "__main__":
    unittest.main()