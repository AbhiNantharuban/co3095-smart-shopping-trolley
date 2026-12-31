"""
User Story: BPP-04
White-box Testing Technique: Mutation Testing (MT)
Module Under Test: source/basket/budget.py (BudgetManager)
Author: Delix Chacko (dc459)
Tools: Python unittest, coverage.py
Purpose: Kill threshold, arithmetic, and relational operator mutants in budget validation and status calculations.
"""

import unittest
from decimal import Decimal
from source.basket.budget import BudgetManager


class TestBPP04MutationTesting(unittest.TestCase):
    # MT: kills mutant changing the WARNING threshold constant from 80% to 90%
    def test_mt01_warning_threshold_is_80_not_90(self):
        bm = BudgetManager("100.00")
        self.assertEqual(bm.calculate_status("80.00")["status"], "WARNING")

    # MT: kills mutant replacing subtraction with addition in remaining budget calculation (100 - 40 != 140)
    def test_mt02_remaining_subtracts_not_adds(self):
        bm = BudgetManager("100.00")
        r = bm.calculate_status("40.00")
        self.assertEqual(r["remaining"], Decimal("60.00"))
        self.assertNotEqual(r["remaining"], Decimal("140.00"))

    # MT: kills mutant failing to subtract discount from basket_total (50 - 10 must equal 40)
    def test_mt03_discount_subtracts_from_total(self):
        bm = BudgetManager("100.00")
        r = bm.calculate_status("50.00", discount="10.00")
        self.assertEqual(r["basket_total"], Decimal("40.00"))

    # MT: kills relational operator mutant changing (budget <= 0) to (budget < 0)
    def test_mt04_zero_budget_rejected(self):
        bm = BudgetManager()
        self.assertFalse(bm.set_budget("0.00")["success"])


if __name__ == "__main__":
    unittest.main()
