import unittest
from datetime import date
from z3 import Int, Solver, sat
from source.basket.promotions import PromotionManager


class TestBPP05SymbolicExecution(unittest.TestCase):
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