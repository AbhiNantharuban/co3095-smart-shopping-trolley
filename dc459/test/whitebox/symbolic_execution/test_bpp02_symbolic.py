"""Symbolic execution tests for BPP-02.

User Story: BPP-02 - Basket Modification and Automatic Recalculation
Testing Technique: White-box Symbolic Execution
Author: Delix Chacko (dc459)
"""

import unittest
from z3 import Int, Solver, sat
from source.basket.basket import Basket


class TestBPP02SymbolicExecution(unittest.TestCase):
    """Use Z3 to derive inputs for update_quantity() path constraints."""

    def setUp(self):
        self.catalogue = {
            "1001": {
                "name": "Milk",
                "unit_price": "1.50",
                "stock": 10,
                "max_quantity": 5,
                "available": True
            },
            "1002": {
                "name": "Bread",
                "unit_price": "1.20",
                "stock": 4,
                "max_quantity": 10,
                "available": True
            }
        }
        self.basket = Basket(self.catalogue)
        self.basket.add_product("1001", 2)
        self.basket.add_product("1002", 2)

    def _solve(self, *constraints):
        q = Int("q")
        solver = Solver()
        for constraint in constraints:
            solver.add(constraint(q))
        self.assertEqual(solver.check(), sat)
        return solver.model()[q].as_long()

    def test_se01_valid_quantity_within_limits(self):
        """SE-01: q > 0 AND q <= stock (10) AND q <= max_quantity (5)."""
        q_val = self._solve(lambda q: q > 0, lambda q: q <= 10, lambda q: q <= 5)
        result = self.basket.update_quantity("1001", q_val)
        self.assertTrue(result["success"])
        self.assertEqual(result["product"]["quantity"], q_val)

    def test_se02_invalid_non_positive_quantity(self):
        """SE-02: Negated positivity constraint (q <= 0)."""
        q_val = self._solve(lambda q: q <= 0)
        before = self.basket.get_items()
        result = self.basket.update_quantity("1001", q_val)
        self.assertFalse(result["success"])
        self.assertEqual(result["message"], "Quantity must be a positive integer.")
        self.assertEqual(self.basket.get_items(), before)

    def test_se03_exceeds_stock_constraint(self):
        """SE-03: q > 0 AND q > stock (4) AND q <= max_quantity (10)."""
        q_val = self._solve(lambda q: q > 0, lambda q: q > 4, lambda q: q <= 10)
        before = self.basket.get_items()
        result = self.basket.update_quantity("1002", q_val)
        self.assertFalse(result["success"])
        self.assertEqual(result["message"], "Insufficient product stock.")
        self.assertEqual(self.basket.get_items(), before)

    def test_se04_exceeds_max_quantity_constraint(self):
        """SE-04: q > 0 AND q <= stock (10) AND q > max_quantity (5)."""
        q_val = self._solve(lambda q: q > 0, lambda q: q <= 10, lambda q: q > 5)
        before = self.basket.get_items()
        result = self.basket.update_quantity("1001", q_val)
        self.assertFalse(result["success"])
        self.assertEqual(result["message"], "Maximum quantity exceeded.")
        self.assertEqual(self.basket.get_items(), before)

    def test_se05_exact_stock_boundary(self):
        """SE-05: q == stock (4) AND q <= max_quantity (10)."""
        q_val = self._solve(lambda q: q == 4, lambda q: q <= 10)
        result = self.basket.update_quantity("1002", q_val)
        self.assertTrue(result["success"])
        self.assertEqual(result["product"]["quantity"], 4)

    def test_se06_exact_max_quantity_boundary(self):
        """SE-06: q == max_quantity (5) AND q <= stock (10)."""
        q_val = self._solve(lambda q: q == 5, lambda q: q <= 10)
        result = self.basket.update_quantity("1001", q_val)
        self.assertTrue(result["success"])
        self.assertEqual(result["product"]["quantity"], 5)


if __name__ == "__main__":
    unittest.main()
