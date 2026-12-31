
"""Category partition tests for BPP-01.

User Story: Basket Management and Product Scanning
Testing Technique: Black-box Category Partition Testing
Author: Delix Chacko (dc459)
"""

import unittest

from source.basket.basket import Basket


class TestBPP01CategoryPartition(unittest.TestCase):
    """Test combinations of product and basket conditions."""

    def setUp(self):
        """Create fresh product data before each test."""

        self.catalogue = {
            "5001234567890": {
                "name": "Milk",
                "unit_price": "1.50",
                "stock": 20,
                "max_quantity": 5,
                "available": True
            },
            "5001234567891": {
                "name": "Bread",
                "unit_price": "1.20",
                "stock": 3,
                "max_quantity": 10,
                "available": True
            },
            "5001234567892": {
                "name": "Eggs",
                "unit_price": "2.50",
                "stock": 10,
                "max_quantity": 4,
                "available": False
            }
        }

        self.basket = Basket(self.catalogue)

    def assert_accepted(self, barcode, quantity, expected_quantity):
        """Verify successful addition and basket quantity."""

        result = self.basket.add_product(barcode, quantity)

        self.assertTrue(result["success"])
        self.assertEqual(
            result["product"]["quantity"], expected_quantity
        )
        self.assertEqual(
            self.basket.get_items()[barcode]["quantity"],
            expected_quantity
        )

    def assert_rejected(self, barcode, quantity, expected_message):
        """Verify rejection and preservation of basket data."""

        before = self.basket.get_items()

        result = self.basket.add_product(barcode, quantity)

        self.assertFalse(result["success"])
        self.assertEqual(result["message"], expected_message)
        self.assertIsNone(result["product"])
        self.assertEqual(self.basket.get_items(), before)

    def test_cp01_valid_product_empty_basket(self):
        """CP-01: Valid available product enters empty basket."""

        self.assertEqual(self.basket.get_items(), {})
        self.assert_accepted("5001234567890", 2, 2)
        self.assertEqual(len(self.basket.get_items()), 1)

    def test_cp02_unavailable_product_valid_quantity(self):
        """CP-02: Unavailable product with valid quantity is rejected."""

        self.assert_rejected(
            "5001234567892", 2,
            "Product is unavailable."
        )

    def test_cp03_insufficient_stock_within_limit(self):
        """CP-03: Stock restriction prevents product addition."""

        self.assert_rejected(
            "5001234567891", 4,
            "Insufficient product stock."
        )

    def test_cp04_sufficient_stock_above_limit(self):
        """CP-04: Quantity restriction prevents product addition."""

        self.assert_rejected(
            "5001234567890", 6,
            "Maximum quantity exceeded."
        )

    def test_cp05_existing_product_within_limit(self):
        """CP-05: Existing product quantity increases within limit."""

        self.assert_accepted("5001234567890", 2, 2)
        self.assert_accepted("5001234567890", 2, 4)

        self.assertEqual(len(self.basket.get_items()), 1)

    def test_cp06_existing_product_above_limit(self):
        """CP-06: Combined quantity exceeding limit is rejected."""

        self.assert_accepted("5001234567890", 4, 4)

        self.assert_rejected(
            "5001234567890", 2,
            "Maximum quantity exceeded."
        )

    def test_cp07_different_product_existing_basket(self):
        """CP-07: Different valid products coexist in the basket."""

        self.assert_accepted("5001234567890", 2, 2)
        self.assert_accepted("5001234567891", 1, 1)

        items = self.basket.get_items()

        self.assertEqual(len(items), 2)
        self.assertEqual(items["5001234567890"]["quantity"], 2)
        self.assertEqual(items["5001234567891"]["quantity"], 1)

    def test_cp08_unknown_barcode_existing_basket(self):
        """CP-08: Unknown barcode preserves existing products."""

        self.assert_accepted("5001234567890", 2, 2)

        self.assert_rejected(
            "9999999999999", 1,
            "Product barcode not recognised."
        )

    def test_cp09_unavailable_product_invalid_quantity(self):
        """CP-09: Invalid quantity takes precedence over availability."""

        self.assert_rejected(
            "5001234567892", 0,
            "Quantity must be a positive integer."
        )

    def test_cp10_stock_and_quantity_limit_exceeded(self):
        """CP-10: Stock validation takes precedence over quantity limit."""

        self.assert_rejected(
            "5001234567890", 21,
            "Insufficient product stock."
        )


if __name__ == "__main__":
    unittest.main()
