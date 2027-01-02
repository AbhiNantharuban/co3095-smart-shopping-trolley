
"""Concolic testing for BPP-01.

User Story: Basket Management and Product Scanning
Testing Technique: White-box Concolic Testing
Author: Delix Chacko (dc459)
"""

import unittest

from z3 import Int, Solver, Not, sat
from source.basket.basket import Basket


class TestBPP01ConcolicTesting(unittest.TestCase):
    """Explore alternative quantity-related execution paths."""

    def setUp(self):
        self.barcode = "5001234567890"
        self.q = Int("requested_quantity")

    def execute(self, quantity, existing, stock, maximum):
        """Execute the basket using concrete inputs."""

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

        if existing > 0:
            setup_result = basket.add_product(
                self.barcode, existing
            )
            self.assertTrue(setup_result["success"])

        before = basket.get_items()

        result = basket.add_product(
            self.barcode, quantity
        )

        if result["success"]:
            self.assertEqual(
                basket.get_items()[self.barcode]["quantity"],
                existing + quantity
            )
        else:
            self.assertEqual(basket.get_items(), before)

        return result

    def collect_path(
        self, quantity, existing, stock, maximum
    ):
        """Reconstruct symbolic conditions for the concrete path."""

        conditions = []

        # Quantity validation.
        if quantity <= 0:
            conditions.append(self.q <= 0)
            return conditions

        conditions.append(self.q > 0)

        new_quantity = existing + quantity

        # Stock validation.
        if new_quantity > stock:
            conditions.append(
                existing + self.q > stock
            )
            return conditions

        conditions.append(
            existing + self.q <= stock
        )

        # Maximum quantity validation.
        if new_quantity > maximum:
            conditions.append(
                existing + self.q > maximum
            )
            return conditions

        conditions.append(
            existing + self.q <= maximum
        )

        return conditions

    def explore_alternative(
        self, test_id, seed, existing, stock,
        maximum, branch_index,
        initial_message, expected_message,
        expected_success
    ):
        """Negate a path condition and execute a new input."""

        initial_result = self.execute(
            seed, existing, stock, maximum
        )

        self.assertIn(
            initial_message,
            initial_result["message"]
        )

        path = self.collect_path(
            seed, existing, stock, maximum
        )

        self.assertLess(branch_index, len(path))

        # Verify the seed satisfies its reconstructed path.
        seed_solver = Solver()
        seed_solver.add(self.q == seed)
        seed_solver.add(*path)

        self.assertEqual(seed_solver.check(), sat)

        solver = Solver()

        # Preserve conditions preceding the selected branch.
        for condition in path[:branch_index]:
            solver.add(condition)

        # Negate the selected branch condition.
        negated = Not(path[branch_index])
        solver.add(negated)

        self.assertEqual(
            solver.check(),
            sat,
            "Alternative path must be feasible."
        )

        model = solver.model()

        generated = model.eval(self.q).as_long()

        self.assertNotEqual(seed, generated)

        new_result = self.execute(
            generated, existing, stock, maximum
        )

        print(
            f"\n{test_id} | Seed quantity: {seed}"
            f"\nExisting: {existing}, Stock: {stock}, "
            f"Maximum: {maximum}"
            f"\nOriginal result: "
            f"{initial_result['message']}"
            f"\nOriginal path: {path}"
            f"\nNegated condition: {negated}"
            f"\nGenerated quantity: {generated}"
            f"\nNew result: {new_result['message']}",
            flush=True
        )

        self.assertEqual(
            new_result["success"],
            expected_success
        )

        self.assertIn(
            expected_message,
            new_result["message"]
        )

    def test_ct01_success_to_invalid_quantity(self):
        """CON-01: Explore invalid quantity from success."""

        self.explore_alternative(
            "CON-01",
            seed=1,
            existing=0,
            stock=10,
            maximum=5,
            branch_index=0,
            initial_message="added successfully.",
            expected_message=(
                "Quantity must be a positive integer."
            ),
            expected_success=False
        )

    def test_ct02_success_to_insufficient_stock(self):
        """CON-02: Explore insufficient stock from success."""

        self.explore_alternative(
            "CON-02",
            seed=1,
            existing=0,
            stock=5,
            maximum=10,
            branch_index=1,
            initial_message="added successfully.",
            expected_message="Insufficient product stock.",
            expected_success=False
        )

    def test_ct03_success_to_maximum_exceeded(self):
        """CON-03: Explore maximum restriction from success."""

        self.explore_alternative(
            "CON-03",
            seed=1,
            existing=0,
            stock=10,
            maximum=5,
            branch_index=2,
            initial_message="added successfully.",
            expected_message="Maximum quantity exceeded.",
            expected_success=False
        )

    def test_ct04_invalid_quantity_to_success(self):
        """CON-04: Explore success from invalid quantity."""

        self.explore_alternative(
            "CON-04",
            seed=0,
            existing=0,
            stock=10,
            maximum=10,
            branch_index=0,
            initial_message=(
                "Quantity must be a positive integer."
            ),
            expected_message="added successfully.",
            expected_success=True
        )

    def test_ct05_repeated_scan_to_stock_failure(self):
        """CON-05: Explore stock failure after repeated scan."""

        self.explore_alternative(
            "CON-05",
            seed=1,
            existing=2,
            stock=5,
            maximum=10,
            branch_index=1,
            initial_message="added successfully.",
            expected_message="Insufficient product stock.",
            expected_success=False
        )

    def test_ct06_repeated_scan_to_maximum_failure(self):
        """CON-06: Explore maximum failure after repeated scan."""

        self.explore_alternative(
            "CON-06",
            seed=1,
            existing=2,
            stock=10,
            maximum=5,
            branch_index=2,
            initial_message="added successfully.",
            expected_message="Maximum quantity exceeded.",
            expected_success=False
        )


if __name__ == "__main__":
    unittest.main()
