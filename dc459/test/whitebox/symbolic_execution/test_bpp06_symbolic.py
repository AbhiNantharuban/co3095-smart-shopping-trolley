"""
White-box Testing Technique: Symbolic Execution (SE)
Module Under Test: source/basket/meal_deal.py (MealDealManager)
Tools: Python unittest, coverage.py, z3-solver
Purpose: Solve path conditions for combo saving vs. no-saving regions using Z3 and feed generated prices into unit tests.
"""
import unittest
from z3 import Real, Solver, sat
from source.basket.meal_deal import MealDealManager


class TestBPP06SymbolicExecution(unittest.TestCase):
    # SE helper: solve a set of Z3 Real constraints for main price m
    def _solve_main_price(self, *constraints):
        m = Real("m")
        s = Solver()
        for c in constraints:
            s.add(c(m))
        self.assertEqual(s.check(), sat)
        return s.model()[m].as_decimal(2).replace("?", "")

    # SE: Z3 solves PC (m >= 0 AND m + 2.00 <= 3.50) -> no deal applied
    def test_se01_no_saving_region(self):
        mgr = MealDealManager("3.50")
        m = self._solve_main_price(lambda x: x >= 0, lambda x: x + 2 <= 3.5)
        items = [
            {"name": "Main", "category": "main", "price": m},
            {"name": "Snack", "category": "snack", "price": "1.00"},
            {"name": "Drink", "category": "drink", "price": "1.00"},
        ]
        self.assertEqual(mgr.evaluate_basket(items)["deals_applied"], 0)

    # SE: Z3 solves PC (m + 2.00 > 3.50) -> deal applied with positive saving
    def test_se02_saving_region(self):
        mgr = MealDealManager("3.50")
        m = self._solve_main_price(lambda x: x + 2 > 3.5)
        items = [
            {"name": "Main", "category": "main", "price": m},
            {"name": "Snack", "category": "snack", "price": "1.00"},
            {"name": "Drink", "category": "drink", "price": "1.00"},
        ]
        self.assertEqual(mgr.evaluate_basket(items)["deals_applied"], 1)


if __name__ == "__main__":
    unittest.main()