"""
Black-box Testing Technique: Equivalence Partitioning (EP)
Module Under Test: source/basket/budget.py (BudgetManager)
Tools: Python unittest, coverage.py
Purpose: Verify representative valid and invalid input partitions for budget configuration, removal, and status alerts.
"""

import unittest
from decimal import Decimal
from source.basket.budget import BudgetManager


class TestBPP04EquivalencePartitioning(unittest.TestCase):
    # EP (Valid partition): setting a valid positive budget succeeds and stores Decimal value
    def test_ep01_set_valid_budget(self):
        bm = BudgetManager()
        r = bm.set_budget("50.00")
        self.assertTrue(r["success"])
        self.assertEqual(r["budget"], Decimal("50.00"))

    # EP (Invalid partition): zero and negative budgets are rejected and preserve existing budget
    def test_ep02_invalid_budget_zero_and_negative(self):
        bm = BudgetManager("40.00")
        self.assertFalse(bm.set_budget("0")["success"])
        self.assertFalse(bm.set_budget("-10.00")["success"])
        self.assertEqual(bm.budget, Decimal("40.00"))

    # EP (Invalid partition): non-numeric string and boolean budget inputs are rejected
    def test_ep03_invalid_budget_type(self):
        bm = BudgetManager("30.00")
        self.assertFalse(bm.set_budget("abc")["success"])
        self.assertFalse(bm.set_budget(True)["success"])
        self.assertEqual(bm.budget, Decimal("30.00"))

    # EP (Valid/Invalid partition): removing an existing budget succeeds; removing again fails
    def test_ep04_remove_budget(self):
        bm = BudgetManager("25.00")
        self.assertTrue(bm.remove_budget()["success"])
        self.assertIsNone(bm.budget)
        self.assertFalse(bm.remove_budget()["success"])

    # EP (Valid partition): spending well below budget returns OK status with remaining amount and no alert
    def test_ep05_status_ok(self):
        bm = BudgetManager("100.00")
        r = bm.calculate_status("50.00")
        self.assertTrue(r["success"])
        self.assertEqual(r["status"], "OK")
        self.assertEqual(r["remaining"], Decimal("50.00"))
        self.assertIsNone(r["alert"])

    # EP (Valid partition): spending in the warning band returns WARNING status with alert message
    def test_ep06_status_warning(self):
        bm = BudgetManager("100.00")
        r = bm.calculate_status("85.00")
        self.assertEqual(r["status"], "WARNING")
        self.assertIsNotNone(r["alert"])

    # EP (Valid partition): spending at or above budget returns REACHED and EXCEEDED statuses
    def test_ep07_status_reached_and_exceeded(self):
        bm = BudgetManager("100.00")
        self.assertEqual(bm.calculate_status("100.00")["status"], "REACHED")
        self.assertEqual(bm.calculate_status("115.00")["status"], "EXCEEDED")

    # EP (Valid partition): calculating status with no configured budget returns NO_BUDGET and None remaining
    def test_ep08_no_budget_configured(self):
        bm = BudgetManager()
        r = bm.calculate_status("20.00")
        self.assertTrue(r["success"])
        self.assertEqual(r["status"], "NO_BUDGET")
        self.assertIsNone(r["remaining"])


if __name__ == "__main__":
    unittest.main()
