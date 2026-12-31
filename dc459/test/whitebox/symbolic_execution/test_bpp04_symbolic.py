"""
User Story: BPP-04
White-box Testing Technique: Symbolic Execution (SE)
Module Under Test: source/basket/budget.py (BudgetManager)
Author: Delix Chacko (dc459)
Tools: Python unittest, coverage.py, z3-solver
Purpose: Solve path conditions for budget threshold regions (OK, WARNING, EXCEEDED) using Z3 and feed generated models into unit tests.
"""

import unittest
from z3 import Real, Solver, sat
from source.basket.budget import BudgetManager


class TestBPP04SymbolicExecution(unittest.TestCase):
    # SE helper: solve a set of Z3 Real constraints and return a concrete decimal string model
    def _solve_amount(self, *constraints):
        t = Real("t")
        s = Solver()
        for c in constraints:
            s.add(c(t))
        self.assertEqual(s.check(), sat)
        val = s.model()[t].as_decimal(2).replace("?", "")
        return val

    # SE: Z3 solves PC (0 <= t < 80) and verifies calculate_status() returns OK
    def test_se01_ok_region(self):
        bm = BudgetManager("100.00")
        t = self._solve_amount(lambda x: x >= 0, lambda x: x < 80)
        self.assertEqual(bm.calculate_status(t)["status"], "OK")

    # SE: Z3 solves PC (80 <= t < 100) and verifies calculate_status() returns WARNING
    def test_se02_warning_region(self):
        bm = BudgetManager("100.00")
        t = self._solve_amount(lambda x: x >= 80, lambda x: x < 100)
        self.assertEqual(bm.calculate_status(t)["status"], "WARNING")

    # SE: Z3 solves PC (t > 100) and verifies calculate_status() returns EXCEEDED
    def test_se03_exceeded_region(self):
        bm = BudgetManager("100.00")
        t = self._solve_amount(lambda x: x > 100)
        self.assertEqual(bm.calculate_status(t)["status"], "EXCEEDED")


if __name__ == "__main__":
    unittest.main()
