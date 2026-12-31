"""
User Story: BPP-04
White-box Testing Technique: Concolic Testing (CC)
Module Under Test: source/basket/budget.py (BudgetManager)
Author: Delix Chacko (dc459)
Tools: Python unittest, coverage.py
Purpose: Combine concrete executions with negated path constraints for budget validation, percentage thresholds, and discount recalculation.
"""

import unittest
from decimal import Decimal
from source.basket.budget import BudgetManager


class TestBPP04ConcolicTesting(unittest.TestCase):
    # CC: concrete valid budget (100.00) followed by negated budget > 0 constraints (0.00, -1.00)
    def test_cc01_concrete_and_negated_budget_paths(self):
        bm = BudgetManager()
        self.assertTrue(bm.set_budget("100.00")["success"])
        self.assertFalse(bm.set_budget("0.00")["success"])
        self.assertFalse(bm.set_budget("-1.00")["success"])
        self.assertEqual(bm.budget, Decimal("100.00"))

    # CC: concrete OK path followed by negated 80% warning and 100% reached/exceeded threshold constraints
    def test_cc02_concrete_and_negated_threshold_paths(self):
        bm = BudgetManager("100.00")
        self.assertEqual(bm.calculate_status("50.00")["status"], "OK")
        self.assertEqual(bm.calculate_status("79.99")["status"], "OK")
        self.assertEqual(bm.calculate_status("80.00")["status"], "WARNING")
        self.assertEqual(bm.calculate_status("99.99")["status"], "WARNING")
        self.assertEqual(bm.calculate_status("100.00")["status"], "REACHED")
        self.assertEqual(bm.calculate_status("100.01")["status"], "EXCEEDED")

    # CC: concrete WARNING path (90.00) followed by discount-adjusted path shifting status to OK
    def test_cc03_discount_recalculation_path(self):
        bm = BudgetManager("100.00")
        self.assertEqual(bm.calculate_status("90.00")["status"], "WARNING")
        self.assertEqual(bm.calculate_status("90.00", discount="15.00")["status"], "OK")


if __name__ == "__main__":
    unittest.main()
