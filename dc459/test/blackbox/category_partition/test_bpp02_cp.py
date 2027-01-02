"""Category partition testing for BPP-02.

User Story: Basket Modification and Automatic Recalculation
Testing Technique: Black-box Category Partition Testing
Author: Delix Chacko (dc459)
"""

import unittest
from decimal import Decimal

from source.basket.basket import Basket


class TestBPP02CategoryPartition(unittest.TestCase):
    """Test combinations of basket modification categories."""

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

    def test_cp01_existing_product_valid_quantity(self):
        """CP-01: Existing product and valid quantity."""

        result = self.basket.update_quantity("1001", 3)

        self.assertTrue(result["success"])
        self.assertEqual(
            self.basket.get_items()["1001"]["quantity"], 3
        )
        self.assertEqual(
            result["summary"]["subtotal"],
            Decimal("6.90")
        )

    def test_cp02_existing_product_invalid_quantity(self):
        """CP-02: Existing product and invalid quantity."""

        before = self.basket.get_items()
        result = self.basket.update_quantity("1001", -1)

        self.assertFalse(result["success"])
        self.assertEqual(
            result["message"],
            "Quantity must be a positive integer."
        )
        self.assertEqual(self.basket.get_items(), before)

    def test_cp03_missing_product_valid_quantity(self):
        """CP-03: Missing product and valid quantity."""

        before = self.basket.get_items()
        result = self.basket.update_quantity("9999", 3)

        self.assertFalse(result["success"])
        self.assertEqual(
            result["message"],
            "Product is not in the basket."
        )
        self.assertEqual(self.basket.get_items(), before)

    def test_cp04_existing_product_insufficient_stock(self):
        """CP-04: Existing product and insufficient stock."""

        before = self.basket.get_items()
        result = self.basket.update_quantity("1002", 7)

        self.assertFalse(result["success"])
        self.assertEqual(
            result["message"],
            "Insufficient product stock."
        )
        self.assertEqual(self.basket.get_items(), before)

    def test_cp05_existing_product_maximum_exceeded(self):
        """CP-05: Existing product and maximum exceeded."""

        before = self.basket.get_items()
        result = self.basket.update_quantity("1001", 7)

        self.assertFalse(result["success"])
        self.assertEqual(
            result["message"],
            "Maximum quantity exceeded."
        )
        self.assertEqual(self.basket.get_items(), before)

    def test_cp06_existing_product_unavailable(self):
        """CP-06: Existing product becomes unavailable."""

        self.catalogue["1001"]["available"] = False

        before = self.basket.get_items()
        result = self.basket.update_quantity("1001", 3)

        self.assertFalse(result["success"])
        self.assertEqual(
            result["message"],
            "Product is unavailable."
        )
        self.assertEqual(self.basket.get_items(), before)

    def test_cp07_valid_single_removal(self):
        """CP-07: Valid barcode and single removal."""

        result = self.basket.remove_product("1002")

        self.assertTrue(result["success"])
        self.assertNotIn("1002", self.basket.get_items())
        self.assertIn("1001", self.basket.get_items())
        self.assertEqual(
            result["summary"]["subtotal"],
            Decimal("3.00")
        )

    def test_cp08_empty_basket_single_removal(self):
        """CP-08: Empty basket and single removal."""

        empty_basket = Basket(self.catalogue)

        result = empty_basket.remove_product("1001")

        self.assertFalse(result["success"])
        self.assertEqual(
            result["message"],
            "Product is not in the basket."
        )
        self.assertEqual(empty_basket.get_items(), {})

    def test_cp09_multiple_valid_barcodes(self):
        """CP-09: Multiple valid barcodes and removal."""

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

    def test_cp10_mixed_validity_removal(self):
        """CP-10: Valid and missing barcodes."""

        before = self.basket.get_items()

        result = self.basket.remove_products(
            ["1002", "9999"]
        )

        self.assertFalse(result["success"])
        self.assertEqual(
            result["message"],
            "Product is not in the basket."
        )
        self.assertEqual(self.basket.get_items(), before)

    def test_cp11_duplicate_barcodes(self):
        """CP-11: Duplicate barcodes and removal."""

        before = self.basket.get_items()

        result = self.basket.remove_products(
            ["1002", "1002"]
        )

        self.assertFalse(result["success"])
        self.assertEqual(
            result["message"],
            "Duplicate barcode in removal request."
        )
        self.assertEqual(self.basket.get_items(), before)

    def test_cp12_empty_removal_selection(self):
        """CP-12: Empty selection and multiple removal."""

        before = self.basket.get_items()

        result = self.basket.remove_products([])

        self.assertFalse(result["success"])
        self.assertEqual(
            result["message"],
            "No products selected for removal."
        )
        self.assertEqual(self.basket.get_items(), before)


if __name__ == "__main__":
    unittest.main()
