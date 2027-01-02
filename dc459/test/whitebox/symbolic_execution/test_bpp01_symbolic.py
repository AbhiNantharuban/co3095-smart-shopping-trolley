
"""Symbolic execution testing for BPP-01.

User Story: Basket Management and Product Scanning
Testing Technique: White-box Symbolic Execution
Author: Delix Chacko (dc459)
"""

import unittest

from z3 import Int, Solver, sat
from source.basket.basket import Basket


class TestBPP01SymbolicExecution(unittest.TestCase):
    """Analyse symbolic quantity and stock constraints."""

    def setUp(self):
        self.barcode = "5001234567890"

        # Declare symbolic integer variables.
        self.q = Int("requested_quantity")
        self.e = Int("existing_quantity")
        self.s = Int("available_stock")
        self.m = Int("maximum_quantity")

        self.n = self.e + self.q

    def solve_and_test(
        self, test_id, constraints,
        expected_success, expected_message
    ):
        """Solve path constraints and test generated inputs."""

        solver = Solver()

        # Preconditions for valid product information
        # and a reachable existing basket state.
        solver.add(
            self.e >= 0,
            self.s > 0,
            self.m > 0,
            self.e <= self.s,
            self.e <= self.m
        )

        solver.add(*constraints)

        self.assertEqual(
            solver.check(),
            sat,
            "Path constraints must be satisfiable."
        )

        model = solver.model()

        quantity = model.eval(self.q).as_long()
        existing = model.eval(self.e).as_long()
        stock = model.eval(self.s).as_long()
        maximum = model.eval(self.m).as_long()

        catalogue = {
            self.barcode: {
                "name": "Milk",
                "unit_price": "1.50",
                "stock": stock,
                "max_quantity": maximum,
                "available": True
            }
        }

        basket = Basket(catalogue)

        # Establish the existing basket state.
        if existing > 0:
            setup_result = basket.add_product(
                self.barcode, existing
            )
            self.assertTrue(setup_result["success"])

        before = basket.get_items()

        # Execute the solver-generated input.
        result = basket.add_product(
            self.barcode, quantity
        )

        print(
            f"\n{test_id} | "
            f"q={quantity}, e={existing}, "
            f"s={stock}, m={maximum} | "
            f"Result: {result['message']}",
            flush=True
        )

        self.assertEqual(
            result["success"], expected_success
        )

        self.assertIn(
            expected_message, result["message"]
        )

        if expected_success:
            self.assertEqual(
                basket.get_items()[self.barcode]["quantity"],
                existing + quantity
            )
        else:
            self.assertEqual(
                basket.get_items(), before
            )

    def test_se01_invalid_quantity_path(self):
        """SE-01: Solve the invalid quantity path."""

        self.solve_and_test(
            "SE-01",
            [
                self.q <= 0,
                self.e == 0
            ],
            False,
            "Quantity must be a positive integer."
        )

    def test_se02_insufficient_stock_path(self):
        """SE-02: Solve the insufficient stock path."""

        self.solve_and_test(
            "SE-02",
            [
                self.q > 0,
                self.e == 0,
                self.n > self.s,
                self.n <= self.m
            ],
            False,
            "Insufficient product stock."
        )

    def test_se03_maximum_quantity_path(self):
        """SE-03: Solve the maximum quantity path."""

        self.solve_and_test(
            "SE-03",
            [
                self.q > 0,
                self.e == 0,
                self.n <= self.s,
                self.n > self.m
            ],
            False,
            "Maximum quantity exceeded."
        )

    def test_se04_successful_addition_path(self):
        """SE-04: Solve the successful addition path."""

        self.solve_and_test(
            "SE-04",
            [
                self.q > 0,
                self.e == 0,
                self.n <= self.s,
                self.n <= self.m
            ],
            True,
            "added successfully."
        )

    def test_se05_existing_quantity_success(self):
        """SE-05: Solve a successful repeated scan."""

        self.solve_and_test(
            "SE-05",
            [
                self.q > 0,
                self.e > 0,
                self.n <= self.s,
                self.n <= self.m
            ],
            True,
            "added successfully."
        )

    def test_se06_existing_quantity_maximum(self):
        """SE-06: Solve a repeated scan exceeding maximum."""

        self.solve_and_test(
            "SE-06",
            [
                self.q > 0,
                self.e > 0,
                self.n <= self.s,
                self.n > self.m
            ],
            False,
            "Maximum quantity exceeded."
        )

    def test_se07_existing_quantity_stock(self):
        """SE-07: Solve a repeated scan exceeding stock."""

        self.solve_and_test(
            "SE-07",
            [
                self.q > 0,
                self.e > 0,
                self.n > self.s,
                self.n <= self.m
            ],
            False,
            "Insufficient product stock."
        )

    def test_se08_exact_boundary_path(self):
        """SE-08: Solve the exact stock and maximum boundary."""

        self.solve_and_test(
            "SE-08",
            [
                self.q > 0,
                self.e == 0,
                self.n == self.s,
                self.n == self.m
            ],
            True,
            "added successfully."
        )


if __name__ == "__main__":
    unittest.main()
