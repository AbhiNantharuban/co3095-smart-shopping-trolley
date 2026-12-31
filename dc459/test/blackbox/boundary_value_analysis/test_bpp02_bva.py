"""Boundary value analysis testing for BPP-02.

User Story: Basket Modification and Automatic Recalculation
Testing Technique: Black-box Boundary Value Analysis
Written by Delix Chacko (dc459)
"""

import unittest
from decimal import Decimal

from source.basket.basket import Basket


class TestBPP02BoundaryValueAnalysis(unittest.TestCase):
    """Test boundaries of basket modification operations."""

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

    def test_bva01_below_minimum(self):
        """BVA-01: Reject quantity below minimum."""

        before = self.basket.get_items()
        result = self.basket.update_quantity("1001", 0)

        self.assertFalse(result["success"])
        self.assertEqual(
            result["message"],
            "Quantity must be a positive integer."
        )
        self.assertEqual(self.basket.get_items(), before)

    def test_bva02_at_minimum(self):
        """BVA-02: Accept minimum quantity."""

        result = self.basket.update_quantity("1001", 1)

        self.assertTrue(result["success"])
        self.assertEqual(
            self.basket.get_items()["1001"]["quantity"], 1
        )
        self.assertEqual(
            result["summary"]["subtotal"],
            Decimal("3.90")
        )

    def test_bva03_above_minimum(self):
        """BVA-03: Accept quantity above minimum."""

        result = self.basket.update_quantity("1001", 2)

        self.assertTrue(result["success"])
        self.assertEqual(
            self.basket.get_items()["1001"]["quantity"], 2
        )
        self.assertEqual(
            result["summary"]["subtotal"],
            Decimal("5.40")
        )

    def test_bva04_below_maximum(self):
        """BVA-04: Accept quantity below maximum."""

        result = self.basket.update_quantity("1001", 4)

        self.assertTrue(result["success"])
        self.assertEqual(
            self.basket.get_items()["1001"]["quantity"], 4
        )
        self.assertEqual(
            result["summary"]["subtotal"],
            Decimal("8.40")
        )

    def test_bva05_at_maximum(self):
        """BVA-05: Accept maximum permitted quantity."""

        result = self.basket.update_quantity("1001", 5)

        self.assertTrue(result["success"])
        self.assertEqual(
            self.basket.get_items()["1001"]["quantity"], 5
        )
        self.assertEqual(
            result["summary"]["subtotal"],
            Decimal("9.90")
        )

    def test_bva06_above_maximum(self):
        """BVA-06: Reject quantity above maximum."""

        before = self.basket.get_items()
        result = self.basket.update_quantity("1001", 6)

        self.assertFalse(result["success"])
        self.assertEqual(
            result["message"],
            "Maximum quantity exceeded."
        )
        self.assertEqual(self.basket.get_items(), before)

    def test_bva07_below_stock(self):
        """BVA-07: Accept quantity below available stock."""

        result = self.basket.update_quantity("1002", 4)

        self.assertTrue(result["success"])
        self.assertEqual(
            self.basket.get_items()["1002"]["quantity"], 4
        )
        self.assertEqual(
            result["summary"]["subtotal"],
            Decimal("7.80")
        )

    def test_bva08_at_stock(self):
        """BVA-08: Accept quantity equal to available stock."""

        result = self.basket.update_quantity("1002", 5)

        self.assertTrue(result["success"])
        self.assertEqual(
            self.basket.get_items()["1002"]["quantity"], 5
        )
        self.assertEqual(
            result["summary"]["subtotal"],
            Decimal("9.00")
        )

    def test_bva09_above_stock(self):
        """BVA-09: Reject quantity above available stock."""

        before = self.basket.get_items()
        result = self.basket.update_quantity("1002", 6)

        self.assertFalse(result["success"])
        self.assertEqual(
            result["message"],
            "Insufficient product stock."
        )
        self.assertEqual(self.basket.get_items(), before)

    def test_bva10_empty_removal_list(self):
        """BVA-10: Reject an empty removal list."""

        before = self.basket.get_items()
        result = self.basket.remove_products([])

        self.assertFalse(result["success"])
        self.assertEqual(
            result["message"],
            "No products selected for removal."
        )
        self.assertEqual(self.basket.get_items(), before)

    def test_bva11_minimum_removal_list(self):
        """BVA-11: Accept a single-product removal list."""

        result = self.basket.remove_products(["1001"])

        self.assertTrue(result["success"])
        self.assertNotIn("1001", self.basket.get_items())
        self.assertIn("1002", self.basket.get_items())
        self.assertEqual(
            result["summary"]["subtotal"],
            Decimal("2.40")
        )

    def test_bva12_remove_all_products(self):
        """BVA-12: Remove all existing basket products."""

        result = self.basket.remove_products(
            ["1001", "1002"]
        )

        self.assertTrue(result["success"])
        self.assertEqual(self.basket.get_items(), {})
        self.assertEqual(
            result["summary"]["subtotal"],
            Decimal("0.00")
        )
        self.assertEqual(
            result["summary"]["total_quantity"], 0
        )


if __name__ == "__main__":
    unittest.main()
