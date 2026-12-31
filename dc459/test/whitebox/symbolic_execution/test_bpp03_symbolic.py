"""Symbolic execution tests for BPP-03.

User Story: BPP-03 - Dynamic Pricing and Weight-Based Calculations
Testing Technique: White-box Symbolic Execution
Author: Delix Chacko (dc459)
"""

import unittest
from decimal import Decimal
from z3 import Int, Solver, sat
from source.basket.pricing import calculate_fixed_price


class TestBPP03SymbolicExecution(unittest.TestCase):
    def _solve(self, *constraints):
        # Solve symbolic integer constraints for quantity (q) using Z3
        q = Int("q")
        s = Solver()
        for c in constraints:
            s.add(c(q))
        self.assertEqual(s.check(), sat)
        return s.model()[q].as_long()

    def test_se01_valid_positive_quantity(self):
        # SE-01: q > 0 AND q <= 10 (valid fixed-price quantity path)
        q = self._solve(lambda x: x > 0, lambda x: x <= 10)
        r = calculate_fixed_price("2.50", q)
        self.assertTrue(r["success"])
        self.assertEqual(r["total"], Decimal("2.50") * q)

    def test_se02_negated_non_positive_quantity(self):
        # SE-02: Negated positivity constraint (q <= 0)
        q = self._solve(lambda x: x <= 0)
        self.assertFalse(calculate_fixed_price("2.50", q)["success"])


if __name__ == "__main__":
    unittest.main()
