"""
User Story: BPP-04
Black-box Testing Technique: Category Partition (CP)
Module Under Test: source/basket/budget.py (BudgetManager)
Author: Delix Chacko (dc459)
Tools: Python unittest, coverage.py
Purpose: Test combinations of budget state changes, discount interactions, clamping, and invalid input handling.
"""

import unittest
from decimal import Decimal
from source.basket.budget import BudgetManager


class TestBPP04CategoryPartition(unittest.TestCase):
    # CP: initial budget creation followed by update returns updated message and new Decimal value
    def test_cp01_set_then_update_budget(self):
        bm = BudgetManager()
        self.assertTrue(bm.set_budget("50.00")["success"])
        r = bm.set_budget("75.00")
        self.assertTrue(r["success"])
        self.assertIn("updated", r["message"])
        self.assertEqual(r["budget"], Decimal("75.00"))

    # CP: applying a discount shifts budget status from WARNING down to OK and reduces basket total
    def test_cp02_discount_reduces_warning_to_ok(self):
        bm = BudgetManager("50.00")
        self.assertEqual(bm.calculate_status("45.00")["status"], "WARNING")
        r = bm.calculate_status("45.00", discount="10.00")
        self.assertEqual(r["status"], "OK")
        self.assertEqual(r["basket_total"], Decimal("35.00"))

    # CP: discount exceeding basket total clamps effective total to 0.00 and preserves full remaining budget
    def test_cp03_discount_larger_than_total_clamps_to_zero(self):
        bm = BudgetManager("50.00")
        r = bm.calculate_status("10.00", discount="20.00")
        self.assertEqual(r["basket_total"], Decimal("0.00"))
        self.assertEqual(r["remaining"], Decimal("50.00"))

    # CP: negative basket total and negative discount are both rejected
    def test_cp04_invalid_basket_total_and_discount(self):
        bm = BudgetManager("50.00")
        self.assertFalse(bm.calculate_status("-5.00")["success"])
        self.assertFalse(bm.calculate_status("10.00", discount="-1.00")["success"])


if __name__ == "__main__":
    unittest.main()
