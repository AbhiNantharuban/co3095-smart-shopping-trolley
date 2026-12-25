import unittest
from z3 import Real, Solver, sat
from source.basket.budget import BudgetManager


class TestBPP04SymbolicExecution(unittest.TestCase):
    def _solve_amount(self, *constraints):
        t = Real("t")
        s = Solver()
        for c in constraints:
            s.add(c(t))
        self.assertEqual(s.check(), sat)
        val = s.model()[t].as_decimal(2).replace("?", "")
        return val

    def test_se01_ok_region(self):
        bm = BudgetManager("100.00")
        t = self._solve_amount(lambda x: x >= 0, lambda x: x < 80)
        self.assertEqual(bm.calculate_status(t)["status"], "OK")

    def test_se02_warning_region(self):
        bm = BudgetManager("100.00")
        t = self._solve_amount(lambda x: x >= 80, lambda x: x < 100)
        self.assertEqual(bm.calculate_status(t)["status"], "WARNING")

    def test_se03_exceeded_region(self):
        bm = BudgetManager("100.00")
        t = self._solve_amount(lambda x: x > 100)
        self.assertEqual(bm.calculate_status(t)["status"], "EXCEEDED")


if __name__ == "__main__":
    unittest.main()