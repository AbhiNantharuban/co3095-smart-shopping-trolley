"""Equivalence partitioning testing for BPP-02.

User Story: Basket Modification and Automatic Recalculation
Testing Technique: Black-box Equivalence Partitioning
Author: Delix Chacko (dc459)
"""

import unittest
from decimal import Decimal

from source.basket.basket import Basket


class TestBPP02EquivalencePartitioning(unittest.TestCase):
    """Test valid and invalid basket modification partitions."""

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
                "stock": 5,
                "max_quantity": 10,
                "available": True
            }
        }

        self.basket = Basket(self.catalogue)
        self.basket.add_product("1001", 2)
        self.basket.add_product("1002", 2)

    def test_ep01_valid_quantity_increase(self):
        """EP-01: Accept a valid quantity increase."""

        result = self.basket.update_quantity("1001", 4)

        self.assertTrue(result["success"])
        self.assertEqual(
            self.basket.get_items()["1001"]["quantity"],
            4
        )
        self.assertEqual(
            result["summary"]["subtotal"],
            Decimal("8.40")
        )

    def test_ep03_zero_quantity(self):
        """EP-03: Reject zero quantity."""

        before = self.basket.get_items()

        result = self.basket.update_quantity("1001", 0)

        self.assertFalse(result["success"])
        self.assertEqual(
            result["message"],
            "Quantity must be a positive integer."
        )
        self.assertEqual(self.basket.get_items(), before)

    def test_ep02_valid_quantity_decrease(self):
        """EP-02: Accept a valid quantity decrease."""

        result = self.basket.update_quantity("1001", 1)

        self.assertTrue(result["success"])
        self.assertEqual(self.basket.get_items()["1001"]["quantity"], 1)

        self.assertEqual(
            result["summary"]["subtotal"],
            Decimal("3.90")
        )

    def test_ep04_negative_quantity(self):
        """EP-04: Reject negative quantity."""

        before = self.basket.get_items()

        result = self.basket.update_quantity("1001", -2)

        self.assertFalse(result["success"])
        self.assertEqual(result["message"], "Quantity must be a positive integer.")
        self.assertEqual(self.basket.get_items(), before)

    def test_ep12_valid_multiple_removal(self):
        """EP-12: Remove multiple existing products."""

        result = self.basket.remove_products(["1001", "1002"])

        self.assertTrue(result["success"])
        self.assertEqual(self.basket.get_items(),{})
        self.assertEqual(
            result["summary"]["subtotal"],
            Decimal("0.00")
        )

    def test_ep05_non_integer_quantity(self):
        """EP-05: Reject non-integer quantity."""

        before = self.basket.get_items()

        result = self.basket.update_quantity("1001", 2.5)

        self.assertFalse(result["success"])
        self.assertEqual(result["message"], "Quantity must be a positive integer.")

        self.assertEqual(self.basket.get_items(), before)

    def test_ep06_invalid_quantity(self):
        """EP-06: Reject Boolean quantity."""

        before = self.basket.get_items()

        result = self.basket.update_quantity("1001", True)

        self.assertFalse(result["success"])
        self.assertEqual(result["message"], "Quantity must be a positive integer.")

        self.assertEqual(self.basket.get_items(), before)

    def test_ep07_product_not_in_basket(self):
        """EP-07: Reject modification of a missing product."""

        before = self.basket.get_items()

        result = self.basket.update_quantity("9999", 2)

        self.assertFalse(result["success"])
        self.assertEqual(
            result["message"],
            "Product is not in the basket."
        )
        self.assertEqual(self.basket.get_items(), before)

    def test_ep08_insufficient_stock(self):
        """EP-08: Reject quantity exceeding available stock."""

        before = self.basket.get_items()

        result = self.basket.update_quantity("1002", 6)

        self.assertFalse(result["success"])
        self.assertEqual(
            result["message"],
            "Insufficient product stock."
        )
        self.assertEqual(self.basket.get_items(), before)

    def test_ep09_maximum_quantity_exceeded(self):
        """EP-09: Reject quantity exceeding permitted maximum."""

        before = self.basket.get_items()

        result = self.basket.update_quantity("1001", 6)

        self.assertFalse(result["success"])
        self.assertEqual(
            result["message"],
            "Maximum quantity exceeded."
        )
        self.assertEqual(self.basket.get_items(), before)

    def test_ep10_valid_single_removal(self):
        """EP-10: Remove an existing product."""

        result = self.basket.remove_product("1001")

        self.assertTrue(result["success"])
        self.assertNotIn("1001", self.basket.get_items())
        self.assertIn("1002", self.basket.get_items())
        self.assertEqual(
            result["summary"]["subtotal"],
            Decimal("2.40")
        )

    def test_ep11_invalid_single_removal(self):
        """EP-11: Reject removal of a missing product."""

        before = self.basket.get_items()

        result = self.basket.remove_product("9999")

        self.assertFalse(result["success"])
        self.assertEqual(
            result["message"],
            "Product is not in the basket."
        )
        self.assertEqual(self.basket.get_items(), before)

    def test_ep13_invalid_multiple_removal(self):
        """EP-13: Reject invalid multiple-product removal."""

        before = self.basket.get_items()

        result = self.basket.remove_products(
            ["1001", "9999"]
        )

        self.assertFalse(result["success"])
        self.assertEqual(
            result["message"],
            "Product is not in the basket."
        )
        self.assertEqual(self.basket.get_items(), before)

    def test_ep14_duplicate_removal(self):
        """EP-14: Reject duplicate removal requests."""

        before = self.basket.get_items()

        result = self.basket.remove_products(
            ["1001", "1001"]
        )

        self.assertFalse(result["success"])
        self.assertEqual(
            result["message"],
            "Duplicate barcode in removal request."
        )
        self.assertEqual(self.basket.get_items(), before)

    def test_ep15_subtotal_recalculation(self):
        """EP-15: Recalculate subtotal after modification."""

        self.assertEqual(
            self.basket.calculate_subtotal(),
            Decimal("5.40")
        )

        result = self.basket.update_quantity("1001", 3)

        self.assertTrue(result["success"])
        self.assertEqual(
            result["summary"]["subtotal"],
            Decimal("6.90")
        )
        self.assertEqual(
            self.basket.calculate_subtotal(),
            Decimal("6.90")
        )


if __name__ == "__main__":
    unittest.main()
