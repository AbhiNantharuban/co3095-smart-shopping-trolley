"""
User Story: BPP-08 - Promotion Conflict Resolution and Optimal Discount Selection
White-box Testing Technique: Branch Testing
Module Under Test: source/basket/promotion_conflict.py (PromotionConflictResolver)
Tools: Python unittest, coverage.py
Author: dc459
Purpose: Exercise true and false decision branches across fixed/percentage discounts and promotion incompatibility checks.
"""
import unittest
from decimal import Decimal
from source.basket.promotion_conflict import PromotionConflictResolver


class TestBPP08BranchTesting(unittest.TestCase):
    def test_percentage_and_fixed_branches(self):
        r = PromotionConflictResolver()
        r.register_promotion("PCT", "percentage", "10", eligible_products=["Milk"])
        r.register_promotion("FIX", "fixed", "2.00", eligible_products=["Bread"])
        res = r.select_optimal_promotions([
            {"name": "Milk", "price": "10.00"},
            {"name": "Bread", "price": "5.00"},
        ])
        self.assertEqual(res["discount"], Decimal("3.00"))
        self.assertEqual(res["applied_promotions"], ["FIX", "PCT"])

    def test_incompatible_branch(self):
        r = PromotionConflictResolver()
        r.register_promotion("P1", "fixed", "2.00", incompatible_with=["P2"])
        r.register_promotion("P2", "fixed", "4.00")
        res = r.select_optimal_promotions([{"name": "Milk", "price": "10.00"}])
        self.assertEqual(res["applied_promotions"], ["P2"])


if __name__ == "__main__":
    unittest.main()