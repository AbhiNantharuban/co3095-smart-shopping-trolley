"""
Black-box Testing Technique: Equivalence Partitioning (EP)
User Story: BPP-08 - Promotion Conflict Resolution and Optimal Discount Selection
Module Under Test: source/basket/promotion_conflict.py (PromotionConflictResolver)
Tools: Python unittest, coverage.py
Purpose: Verify representative valid and invalid input partitions across registration, conflict resolution, and optimal selection.
Author: dc459
"""
import unittest
from decimal import Decimal
from source.basket.promotion_conflict import PromotionConflictResolver


class TestBPP08EquivalencePartitioning(unittest.TestCase):
    def setUp(self):
        self.resolver = PromotionConflictResolver()
        self.basket = [
            {"name": "Milk", "price": "4.00"},
            {"name": "Bread", "price": "3.00"},
            {"name": "Coffee", "price": "8.00"},
        ]

    # EP-1: Valid fixed and percentage promotion registration
    def test_valid_promotion_registration(self):
        r1 = self.resolver.register_promotion("SAVE5", "fixed", "5.00", min_spend="10.00")
        r2 = self.resolver.register_promotion("PCT20", "percentage", "20", eligible_products=["Coffee"])
        self.assertTrue(r1["success"])
        self.assertTrue(r2["success"])
        self.assertIsNotNone(self.resolver.get_promotion("save5"))

    # EP-2: Invalid discount_type partition
    def test_invalid_discount_type(self):
        r = self.resolver.register_promotion("BAD1", "bogo", "5.00")
        self.assertFalse(r["success"])
        self.assertEqual(r["message"], "discount_type must be 'fixed' or 'percentage'")

    # EP-3: Invalid percentage (> 100) partition
    def test_percentage_over_100(self):
        r = self.resolver.register_promotion("PCT150", "percentage", "150")
        self.assertFalse(r["success"])
        self.assertEqual(r["message"], "Percentage discount cannot exceed 100")

    # EP-4: Duplicate promotion ID partition
    def test_duplicate_promotion_id(self):
        self.resolver.register_promotion("DUP", "fixed", "2.00")
        r = self.resolver.register_promotion("dup", "fixed", "3.00")
        self.assertFalse(r["success"])

    # EP-5: Optimal selection with compatible vs incompatible promotions
    def test_optimal_selection_with_conflict(self):
        self.resolver.register_promotion("P1", "fixed", "5.00", incompatible_with=["P2"])
        self.resolver.register_promotion("P2", "fixed", "3.00", incompatible_with=["P1"])
        self.resolver.register_promotion("P3", "fixed", "2.00", eligible_products=["Coffee"])
        r = self.resolver.select_optimal_promotions(self.basket)
        self.assertTrue(r["success"])
        self.assertEqual(r["applied_promotions"], ["P1", "P3"])
        self.assertEqual(r["discount"], Decimal("7.00"))
        self.assertEqual(r["final_total"], Decimal("8.00"))

    # EP-6: Empty basket partition
    def test_empty_basket(self):
        r = self.resolver.select_optimal_promotions([])
        self.assertTrue(r["success"])
        self.assertEqual(r["applied_promotions"], [])
        self.assertEqual(r["final_total"], Decimal("0.00"))

    # EP-7: Invalid basket partition
    def test_invalid_basket_type(self):
        r = self.resolver.select_optimal_promotions("not-a-list")
        self.assertFalse(r["success"])


if __name__ == "__main__":
    unittest.main()