"""
User Story: BPP-04
White-box Testing Technique: Branch Testing (BT)
Module Under Test: source/basket/budget.py (BudgetManager)
Author: Delix Chacko (dc459)
Tools: Python unittest, coverage.py
Purpose: Cover true and false decision outcomes across budget set, update, invalid Infinity, and all status branches.
"""

import unittest
from source.basket.budget import BudgetManager

class TestBPP04BranchTesting(unittest.TestCase):
    # BT: cover initial set, update, and non-finite (Infinity) rejection branches in set_budget()
    def test_bt01_set_and_update_branches(self):
        bm = BudgetManager()
        self.assertIn("set", bm.set_budget("20.00")["message"])
        self.assertIn("updated", bm.set_budget("30.00")["message"])
        self.assertFalse(bm.set_budget("Infinity")["success"])

    # BT: cover all four threshold branches (OK, WARNING, REACHED, EXCEEDED) in calculate_status()
    def test_bt02_status_branches(self):
        bm = BudgetManager("50.00")
        self.assertEqual(bm.calculate_status("0.00")["status"], "OK")
        self.assertEqual(bm.calculate_status("40.00")["status"], "WARNING")
        self.assertEqual(bm.calculate_status("50.00")["status"], "REACHED")
        self.assertEqual(bm.calculate_status("60.00")["status"], "EXCEEDED")

if __name__ == "__main__":
    unittest.main()
