"""
User Story: BPP-07
White-box Testing Technique: Symbolic Execution (SE)
Module Under Test: source/basket/voucher.py (VoucherManager)
Author: Delix Chacko (dc459)
Tools: Python unittest, coverage.py, z3-solver
Purpose: Solve path conditions for percentage bounds and min_spend thresholds using Z3.
"""

import unittest
from z3 import Real, Solver, sat
from source.basket.voucher import VoucherManager


class TestBPP07SymbolicExecution(unittest.TestCase):
    # SE helper: solve a set of Z3 Real constraints and return a concrete decimal string model
    def _solve_amount(self, *constraints):
        x = Real("x")
        s = Solver()
        for c in constraints:
            s.add(c(x))
        self.assertEqual(s.check(), sat)
        return s.model()[x].as_decimal(2).replace("?", "")

    # SE: Z3 solves PC (0 < p <= 100) and verifies percentage voucher creation succeeds
    def test_se01_valid_percentage_range(self):
        p = self._solve_amount(lambda x: x > 0, lambda x: x <= 100)
        vm = VoucherManager()
        self.assertTrue(vm.create_voucher("SEP1", "percentage", p)["success"])

    # SE: Z3 solves negated PC (p > 100) and verifies percentage voucher creation fails
    def test_se02_invalid_percentage_above_100(self):
        p = self._solve_amount(lambda x: x > 100)
        vm = VoucherManager()
        self.assertFalse(vm.create_voucher("SEP2", "percentage", p)["success"])


if __name__ == "__main__":
    unittest.main()