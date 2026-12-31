"""Concolic tests for BPP-02.

User Story: BPP-02 - Basket Modification and Automatic Recalculation
Testing Technique: White-box Concolic Testing
Author: Delix Chacko (dc459)
"""

import unittest
from decimal import Decimal
from source.basket.basket import Basket


class TestBPP02ConcolicTesting(unittest.TestCase):
    """Concrete executions followed by negated path-constraint exploration."""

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

    def test_cc01_initial_concrete_execution(self):
        """CC-01: Valid concrete execution updating Milk quantity to 3."""
        result = self.basket.update_quantity("1001", 3)
        self.assertTrue(result["success"])
        self.assertEqual(result["product"]["quantity"], 3)
        self.assertEqual(result["summary"]["subtotal"], Decimal("6.90"))

    def test_cc02_update_quantity_negated_paths(self):
        """CC-02: Explore negated constraints derived from the concrete run."""
        cases = [
            ("non_string_barcode", 1001, 3, "Barcode must be a string."),
            ("empty_barcode", "", 3, "Barcode cannot be empty."),
            ("non_digit_barcode", "ABC", 3, "Barcode must contain only digits."),
            ("non_positive_qty", "1001", 0, "Quantity must be a positive integer."),
            ("not_in_basket", "9999", 3, "Product is not in the basket."),
            ("exceeds_stock", "1002", 5, "Insufficient product stock."),
            ("exceeds_max_qty", "1001", 6, "Maximum quantity exceeded."),
        ]
        for label, barcode, qty, expected in cases:
            with self.subTest(path=label):
                before = self.basket.get_items()
                result = self.basket.update_quantity(barcode, qty)
                self.assertFalse(result["success"])
                self.assertEqual(result["message"], expected)
                self.assertEqual(self.basket.get_items(), before)

    def test_cc03_update_quantity_exact_boundaries(self):
        """CC-03: Boundary paths Q == stock (4) and Q == max_quantity (5)."""
        r_stock = self.basket.update_quantity("1002", 4)
        self.assertTrue(r_stock["success"])
        self.assertEqual(r_stock["product"]["quantity"], 4)

        r_max = self.basket.update_quantity("1001", 5)
        self.assertTrue(r_max["success"])
        self.assertEqual(r_max["product"]["quantity"], 5)

    def test_cc04_catalogue_and_removal_negated_paths(self):
        """CC-04: Negated catalogue and removal constraints."""
        self.catalogue["1001"]["stock"] = -1
        self.assertFalse(self.basket.update_quantity("1001", 3)["success"])
        self.catalogue["1001"]["stock"] = 10

        self.catalogue["1001"]["available"] = False
        self.assertFalse(self.basket.update_quantity("1001", 3)["success"])
        self.catalogue["1001"]["available"] = True

        self.assertFalse(self.basket.remove_product("9999")["success"])
        self.assertFalse(self.basket.remove_products([])["success"])
        self.assertFalse(self.basket.remove_products(["1001", "1001"])["success"])
        self.assertTrue(self.basket.remove_products(["1001", "1002"])["success"])
        self.assertEqual(self.basket.calculate_subtotal(), Decimal("0.00"))


if __name__ == "__main__":
    unittest.main()
