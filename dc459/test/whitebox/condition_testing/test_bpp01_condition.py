"""Condition testing for BPP-01.

User Story: Basket Management and Product Scanning
Testing Technique: White-box Condition Testing
Author: Delix Chacko (dc459)
"""

import unittest

from source.basket.basket import Basket


class TestBPP01ConditionTesting(unittest.TestCase):
    """Exercise individual Boolean conditions within decisions."""

    def setUp(self):
        """Prepare valid product information before each test."""

        self.barcode = "5001234567890"

        self.catalogue = {
            self.barcode: {
                "name": "Milk",
                "unit_price": "1.50",
                "stock": 20,
                "max_quantity": 5,
                "available": True
            }
        }

        self.basket = Basket(self.catalogue)

    def assert_rejected(self, barcode, quantity=1):
        """Verify rejection and preservation of basket data."""

        before = self.basket.get_items()

        result = self.basket.add_product(barcode, quantity)

        self.assertFalse(result["success"])
        self.assertIsNone(result["product"])
        self.assertEqual(self.basket.get_items(), before)

    def assert_accepted(self, barcode, quantity=1):
        """Verify successful product addition."""

        result = self.basket.add_product(barcode, quantity)

        self.assertTrue(result["success"])
        self.assertEqual(result["product"]["quantity"], quantity)
        self.assertIn(barcode, self.basket.get_items())

    # Condition 1: Barcode character validation

    def test_ct01_non_ascii_barcode(self):
        """CT-01: Non-ASCII condition is true."""

        self.assert_rejected("１２３４５")

    def test_ct02_alphabetical_barcode(self):
        """CT-02: Non-digit condition is true."""

        self.assert_rejected("ABC123")

    def test_ct03_valid_numeric_barcode(self):
        """CT-03: Both barcode rejection conditions are false."""

        self.assert_accepted(self.barcode)

    # Condition 2: Quantity validation

    def test_ct04_non_integer_quantity(self):
        """CT-04: Non-integer condition is true."""

        self.assert_rejected(self.barcode, 2.5)

    def test_ct05_zero_quantity(self):
        """CT-05: Non-positive quantity condition is true."""

        self.assert_rejected(self.barcode, 0)

    def test_ct06_positive_integer_quantity(self):
        """CT-06: Both quantity rejection conditions are false."""

        self.assert_accepted(self.barcode, 2)

    # Condition 3: Product name validation

    def test_ct07_non_string_product_name(self):
        """CT-07: Non-string name condition is true."""

        self.catalogue[self.barcode]["name"] = 123

        self.assert_rejected(self.barcode)

    def test_ct08_empty_product_name(self):
        """CT-08: Empty name condition is true."""

        self.catalogue[self.barcode]["name"] = ""

        self.assert_rejected(self.barcode)

    def test_ct09_valid_product_name(self):
        """CT-09: Both name rejection conditions are false."""

        self.catalogue[self.barcode]["name"] = "Milk"

        self.assert_accepted(self.barcode)

    # Condition 4: Product price validation

    def test_ct10_non_finite_product_price(self):
        """CT-10: Non-finite price condition is true."""

        self.catalogue[self.barcode]["unit_price"] = "NaN"

        self.assert_rejected(self.barcode)

    def test_ct11_negative_product_price(self):
        """CT-11: Negative price condition is true."""

        self.catalogue[self.barcode]["unit_price"] = "-1.50"

        self.assert_rejected(self.barcode)

    def test_ct12_valid_product_price(self):
        """CT-12: Both price rejection conditions are false."""

        self.catalogue[self.barcode]["unit_price"] = "1.50"

        self.assert_accepted(self.barcode)

    # Condition 5: Stock information validation

    def test_ct13_non_integer_stock(self):
        """CT-13: Non-integer stock condition is true."""

        self.catalogue[self.barcode]["stock"] = 2.5

        self.assert_rejected(self.barcode)

    def test_ct14_negative_stock(self):
        """CT-14: Negative stock condition is true."""

        self.catalogue[self.barcode]["stock"] = -1

        self.assert_rejected(self.barcode)

    def test_ct15_valid_stock(self):
        """CT-15: Both stock rejection conditions are false."""

        self.catalogue[self.barcode]["stock"] = 20

        self.assert_accepted(self.barcode)

    # Condition 6: Maximum quantity validation

    def test_ct16_non_integer_maximum_quantity(self):
        """CT-16: Non-integer maximum condition is true."""

        self.catalogue[self.barcode]["max_quantity"] = 2.5

        self.assert_rejected(self.barcode)

    def test_ct17_zero_maximum_quantity(self):
        """CT-17: Non-positive maximum condition is true."""

        self.catalogue[self.barcode]["max_quantity"] = 0

        self.assert_rejected(self.barcode)

    def test_ct18_valid_maximum_quantity(self):
        """CT-18: Both maximum rejection conditions are false."""

        self.catalogue[self.barcode]["max_quantity"] = 5

        self.assert_accepted(self.barcode)

    # Condition 7: Product availability validation

    def test_ct19_unavailable_product(self):
        """CT-19: Unavailable product condition is true."""

        self.catalogue[self.barcode]["available"] = False

        self.assert_rejected(self.barcode)

    def test_ct20_available_product_zero_stock(self):
        """CT-20: Zero stock condition is true."""

        self.catalogue[self.barcode]["available"] = True
        self.catalogue[self.barcode]["stock"] = 0

        self.assert_rejected(self.barcode)

    def test_ct21_available_product_positive_stock(self):
        """CT-21: Both availability rejection conditions are false."""

        self.catalogue[self.barcode]["available"] = True
        self.catalogue[self.barcode]["stock"] = 20

        self.assert_accepted(self.barcode)


if __name__ == "__main__":
    unittest.main()
