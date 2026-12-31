"""Equivalence partitioning tests for BPP-01

User Story: Basket Management and Product Scanning
Testing Technique: Black-box Equivalence Partitioning
Author: Delix Chacko (dc459)
"""

import unittest
from decimal import Decimal

from source.basket.basket import Basket

class TestBPP01EquivalencePartitioning(unittest.TestCase):
    """Test representative valid and invalid input partitions."""

    def setUp(self):
        """Create fresh test data before each test."""

        self.catalogue = {
            "5001234567890": {
                "name": "Milk",
                "unit_price": "1.50",
                "stock": 20,
                "max_quantity": 5,
                "available": True,
            },
            "5001234567891": {
                "name": "Bread",
                "unit_price": "1.20",
                "stock": 10,
                "max_quantity": 4,
                "available": False
            }
        }

        self.basket = Basket(self.catalogue)

    def assert_rejected(self, barcode, quantity, expected_message):
        """Verify rejection and preservation of basket data."""

        before = self.basket.get_items()

        result = self.basket.add_product(barcode, quantity)

        self.assertFalse(result["success"])
        self.assertEqual(result["message"], expected_message)
        self.assertIsNone(result["product"])
        self.assertEqual(self.basket.get_items(), before)

    def test_ep01_valid_barcode(self):
        """EP-01: Recognised numeric barcode is accepted."""

        result = self.basket.add_product("5001234567890")

        self.assertTrue(result["success"])
        self.assertEqual(result["product"]["name"], "Milk")
        self.assertEqual(result["product"]["unit_price"], Decimal("1.50"))
        self.assertEqual(result["product"]["quantity"], 1)
        self.assertIn("5001234567890", self.basket.get_items())
        self.assertIn("Milk", result["message"])
        self.assertIn("£1.50", result["message"])

    def test_ep02_empty_barcode(self):
        """EP-02: Empty barcode is rejected."""

        self.assert_rejected(
            "", 1, "Barcode cannot be empty."
        )

    def test_ep03_non_string_barcode(self):
        """EP-03: Non-string barcode is rejected."""

        self.assert_rejected(
            5001234567890, 1, "Barcode must be a string."
        )

    def test_ep04_alphabetical_barcode(self):
        """EP-04: Alphabetical barcode is rejected."""

        self.assert_rejected(
            "ABC123", 1, "Barcode must contain only digits."
        )

    def test_ep05_unrecognised_barcode(self):
        """EP-05: Unrecognised numeric barcode is rejected."""

        self.assert_rejected(
            "9999999999999", 1, "Product barcode not recognised."
        )

    def test_ep06_valid_quantity(self):
        """EP-06: Valid positive integer quantity is accepted."""

        result = self.basket.add_product("5001234567890", 3)

        self.assertTrue(result["success"])
        self.assertEqual(result["product"]["quantity"], 3)
        self.assertEqual(self.basket.get_items()["5001234567890"]["quantity"], 3)

    def test_ep07_negative_quantity(self):
        """EP-07: Negative quantity is rejected."""

        self.assert_rejected(
            "5001234567890", -3,
            "Quantity must be a positive integer."
        )

    def test_ep08_decimal_quantity(self):
        """EP-08: Non-integer quantity is rejected."""

        self.assert_rejected(
            "5001234567890", 2.5,
            "Quantity must be a positive integer."
        )

    def test_ep09_boolean_quantity(self):
        """EP-09: Boolean quantity is rejected."""

        self.assert_rejected(
            "5001234567890", True,
            "Quantity must be a positive integer."
        )

    def test_ep10_duplicate_product(self):
        """EP-10: Repeated scans increases existing quantity."""

        first = self.basket.add_product("5001234567890")
        second = self.basket.add_product("5001234567890")

        self.assertTrue(first["success"])
        self.assertTrue(second["success"])
        self.assertEqual(second["product"]["quantity"], 2)
        self.assertEqual(len(self.basket.get_items()), 1)

    def test_ep11_unavailable_product(self):
        """EP-11: Unavailable product is rejected."""

        self.assert_rejected(
            "5001234567891", 1, "Product is unavailable."
        )

    def test_ep12_preserve_existing_basket(self):
        """EP-12: Invalid scan preserves existing products."""

        result = self.basket.add_product("5001234567890", 2)
        self.assertTrue(result["success"])

        self.assert_rejected("9999999999999", 1, "Product barcode not recognised.")

if __name__ == "__main__":
    unittest.main()

