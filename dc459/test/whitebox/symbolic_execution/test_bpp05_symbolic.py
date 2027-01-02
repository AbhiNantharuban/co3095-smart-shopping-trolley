"""
User Story: BPP-05
White-box Testing Technique: Symbolic Execution (SE)
Module Under Test: source/basket/promotions.py (PromotionManager)
Author: Delix Chacko (dc459)
Tools: Python unittest, coverage.py, z3-solver
Purpose: Solve path conditions for BOGOF minimum quantity constraints using Z3 and feed models into unit tests.
"""

import unittest
from datetime import date
from z3 import Int, Solver, sat
from source.basket.promotions import PromotionManager


class TestBPP05SymbolicExecution(unittest.TestCase):
    # SE: Z3 solves PC (q >= 2) and verifies BOGOF creation succeeds
    def test_se01_valid_bogof_quantity(self):
        q = Int("q")
        s = Solver()
        s.add(q >= 2)
        self.assertEqual(s.check(), sat)
        qty = s.model()[q].as_long()
        pm = PromotionManager()
        self.assertTrue(
            pm.create_promotion("S1", "BOGOF", ["A"], qty, date(2026, 12, 1), date(2026, 12, 31))["success"]
        )

    # SE: Z3 solves negated PC (q >= 1 AND q < 2) and verifies BOGOF creation fails
    def test_se02_negated_bogof_quantity(self):
        q = Int("q")
        s = Solver()
        s.add(q < 2, q >= 1)
        self.assertEqual(s.check(), sat)
        qty = s.model()[q].as_long()
        pm = PromotionManager()
        self.assertFalse(
            pm.create_promotion("S2", "BOGOF", ["A"], qty, date(2026, 12, 1), date(2026, 12, 31))["success"]
        )


if __name__ == "__main__":
    unittest.main()
