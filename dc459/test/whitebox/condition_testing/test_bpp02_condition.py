
"""Condition testing for BPP-02.

User Story: Basket Modification
Testing Technique: White-box Condition Testing
Author: Delix Chacko (dc459)
"""

import unittest

from source.basket.basket import Basket


class TestBPP02ConditionTesting(unittest.TestCase):
    """Exercise individual Boolean conditions in basket modification."""

    def setUp(self):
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
        self.basket.add_product(self.barcode, 2)

    def assert_rejected(self, result, before):
        """Verify rejection and preservation of basket data."""

        self.assertFalse(result["success"])
        self.assertIsNone(result["product"])
        self.assertEqual(self.basket.get_items(), before)

    # Condition 1: Barcode type and format in update_quantity()

    def test_ct01_update_non_string_barcode(self):
        """CT-01: Non-string barcode condition is true."""

        before = self.basket.get_items()
        result = self.basket.update_quantity(123, 3)

        self.assert_rejected(result, before)

    def test_ct02_update_non_ascii_barcode(self):
        """CT-02: Non-ASCII barcode condition is true."""

        before = self.basket.get_items()
        result = self.basket.update_quantity("１２３４５", 3)

        self.assert_rejected(result, before)

    def test_ct03_update_non_digit_ascii_barcode(self):
        """CT-03: ASCII but non-digit barcode condition is true."""

        before = self.basket.get_items()
        result = self.basket.update_quantity("ABC123", 3)

        self.assert_rejected(result, before)

    def test_ct04_update_valid_barcode(self):
        """CT-04: Both barcode format rejection conditions are false."""

        result = self.basket.update_quantity(self.barcode, 3)

        self.assertTrue(result["success"])
        self.assertEqual(
            self.basket.get_items()[self.barcode]["quantity"], 3
        )

    # Condition 2: Quantity validation in update_quantity()

    def test_ct05_update_non_integer_quantity(self):
        """CT-05: Non-integer quantity condition is true."""

        before = self.basket.get_items()
        result = self.basket.update_quantity(self.barcode, 2.5)

        self.assert_rejected(result, before)

    def test_ct06_update_zero_quantity(self):
        """CT-06: Non-positive quantity condition is true."""

        before = self.basket.get_items()
        result = self.basket.update_quantity(self.barcode, 0)

        self.assert_rejected(result, before)

    def test_ct07_update_positive_integer_quantity(self):
        """CT-07: Both quantity rejection conditions are false."""

        result = self.basket.update_quantity(self.barcode, 3)

        self.assertTrue(result["success"])

    # Condition 3: Product membership

    def test_ct08_update_product_missing_from_basket(self):
        """CT-08: Barcode membership condition is false."""

        before = self.basket.get_items()
        result = self.basket.update_quantity("9999999999999", 3)

        self.assert_rejected(result, before)

    def test_ct09_update_product_present_in_basket(self):
        """CT-09: Barcode membership condition is true."""

        result = self.basket.update_quantity(self.barcode, 3)

        self.assertTrue(result["success"])

    # Condition 4: Product information type

    def test_ct10_update_product_not_dictionary(self):
        """CT-10: Product dictionary condition is false."""

        self.catalogue[self.barcode] = ["Milk", "1.50"]
        before = self.basket.get_items()

        result = self.basket.update_quantity(self.barcode, 3)

        self.assert_rejected(result, before)

    # Condition 5: Stock validation

    def test_ct11_update_stock_not_integer(self):
        """CT-11: Stock integer condition is false."""

        self.catalogue[self.barcode]["stock"] = 2.5
        before = self.basket.get_items()

        result = self.basket.update_quantity(self.barcode, 3)

        self.assert_rejected(result, before)

    def test_ct12_update_negative_stock(self):
        """CT-12: Negative stock condition is true."""

        self.catalogue[self.barcode]["stock"] = -1
        before = self.basket.get_items()

        result = self.basket.update_quantity(self.barcode, 3)

        self.assert_rejected(result, before)

    def test_ct13_update_valid_stock(self):
        """CT-13: Both stock rejection conditions are false."""

        result = self.basket.update_quantity(self.barcode, 3)

        self.assertTrue(result["success"])

    # Condition 6: Maximum quantity validation

    def test_ct14_update_maximum_not_integer(self):
        """CT-14: Maximum quantity integer condition is false."""

        self.catalogue[self.barcode]["max_quantity"] = 2.5
        before = self.basket.get_items()

        result = self.basket.update_quantity(self.barcode, 3)

        self.assert_rejected(result, before)

    def test_ct15_update_zero_maximum_quantity(self):
        """CT-15: Non-positive maximum quantity condition is true."""

        self.catalogue[self.barcode]["max_quantity"] = 0
        before = self.basket.get_items()

        result = self.basket.update_quantity(self.barcode, 3)

        self.assert_rejected(result, before)

    def test_ct16_update_valid_maximum_quantity(self):
        """CT-16: Both maximum rejection conditions are false."""

        result = self.basket.update_quantity(self.barcode, 3)

        self.assertTrue(result["success"])

    # Condition 7: Availability type

    def test_ct17_update_invalid_availability_type(self):
        """CT-17: Availability type condition is false."""

        self.catalogue[self.barcode]["available"] = 1
        before = self.basket.get_items()

        result = self.basket.update_quantity(self.barcode, 3)

        self.assert_rejected(result, before)

    # Condition 8: Product availability and stock

    def test_ct18_update_unavailable_with_positive_stock(self):
        """CT-18: Unavailable condition is true; stock is positive."""

        self.catalogue[self.barcode]["available"] = False
        self.catalogue[self.barcode]["stock"] = 20
        before = self.basket.get_items()

        result = self.basket.update_quantity(self.barcode, 3)

        self.assert_rejected(result, before)

    def test_ct19_update_available_with_zero_stock(self):
        """CT-19: Available condition is true; zero-stock condition is true."""

        self.catalogue[self.barcode]["available"] = True
        self.catalogue[self.barcode]["stock"] = 0
        before = self.basket.get_items()

        result = self.basket.update_quantity(self.barcode, 3)

        self.assert_rejected(result, before)

    def test_ct20_update_available_with_positive_stock(self):
        """CT-20: Both unavailable and zero-stock conditions are false."""

        result = self.basket.update_quantity(self.barcode, 3)

        self.assertTrue(result["success"])

    # Condition 9: Quantity compared with stock

    def test_ct21_update_quantity_exceeds_stock(self):
        """CT-21: Quantity greater than stock condition is true."""

        self.catalogue[self.barcode]["stock"] = 3
        before = self.basket.get_items()

        result = self.basket.update_quantity(self.barcode, 4)

        self.assert_rejected(result, before)

    def test_ct22_update_quantity_within_stock(self):
        """CT-22: Quantity greater than stock condition is false."""

        result = self.basket.update_quantity(self.barcode, 3)

        self.assertTrue(result["success"])

    # Condition 10: Quantity compared with maximum

    def test_ct23_update_quantity_exceeds_maximum(self):
        """CT-23: Quantity greater than maximum condition is true."""

        before = self.basket.get_items()
        result = self.basket.update_quantity(self.barcode, 6)

        self.assert_rejected(result, before)

    def test_ct24_update_quantity_within_maximum(self):
        """CT-24: Quantity greater than maximum condition is false."""

        result = self.basket.update_quantity(self.barcode, 3)

        self.assertTrue(result["success"])

    # Condition 11: Single product removal barcode validation

    def test_ct25_remove_non_string_barcode(self):
        """CT-25: Non-string barcode condition is true."""

        before = self.basket.get_items()
        result = self.basket.remove_product(123)

        self.assert_rejected(result, before)

    def test_ct26_remove_non_ascii_barcode(self):
        """CT-26: Non-ASCII barcode condition is true."""

        before = self.basket.get_items()
        result = self.basket.remove_product("１２３４５")

        self.assert_rejected(result, before)

    def test_ct27_remove_non_digit_barcode(self):
        """CT-27: Non-digit barcode condition is true."""

        before = self.basket.get_items()
        result = self.basket.remove_product("ABC123")

        self.assert_rejected(result, before)

    def test_ct28_remove_valid_barcode(self):
        """CT-28: Valid barcode passes the format conditions."""

        result = self.basket.remove_product(self.barcode)

        self.assertTrue(result["success"])
        self.assertEqual(self.basket.get_items(), {})

    # Condition 12: Multiple removal selection validation

    def test_ct29_remove_products_invalid_container(self):
        """CT-29: List-or-tuple condition is false."""

        before = self.basket.get_items()
        result = self.basket.remove_products(self.barcode)

        self.assert_rejected(result, before)

    def test_ct30_remove_products_empty_selection(self):
        """CT-30: Empty selection condition is true."""

        before = self.basket.get_items()
        result = self.basket.remove_products([])

        self.assert_rejected(result, before)

    def test_ct31_remove_products_valid_selection(self):
        """CT-31: Valid non-empty list passes selection conditions."""

        result = self.basket.remove_products([self.barcode])

        self.assertTrue(result["success"])
        self.assertEqual(self.basket.get_items(), {})

    # Condition 13: Individual barcode validation in multiple removal

    def test_ct32_remove_products_non_string_barcode(self):
        """CT-32: Non-string barcode condition is true."""

        before = self.basket.get_items()
        result = self.basket.remove_products([123])

        self.assert_rejected(result, before)

    def test_ct33_remove_products_non_ascii_barcode(self):
        """CT-33: Non-ASCII barcode condition is true."""

        before = self.basket.get_items()
        result = self.basket.remove_products(["１２３４５"])

        self.assert_rejected(result, before)

    def test_ct34_remove_products_non_digit_barcode(self):
        """CT-34: Non-digit barcode condition is true."""

        before = self.basket.get_items()
        result = self.basket.remove_products(["ABC123"])

        self.assert_rejected(result, before)

    def test_ct35_remove_products_missing_product(self):
        """CT-35: Basket membership condition is false."""

        before = self.basket.get_items()
        result = self.basket.remove_products(["9999999999999"])

        self.assert_rejected(result, before)

    def test_ct36_remove_products_duplicate_barcode(self):
        """CT-36: Duplicate barcode condition is true."""

        before = self.basket.get_items()
        result = self.basket.remove_products(
            [self.barcode, self.barcode]
        )

        self.assert_rejected(result, before)

    def test_ct37_remove_products_unique_barcodes(self):
        """CT-37: Duplicate barcode condition is false."""

        second_barcode = "5001234567891"

        self.catalogue[second_barcode] = {
            "name": "Bread",
            "unit_price": "1.20",
            "stock": 10,
            "max_quantity": 5,
            "available": True
        }

        self.basket.add_product(second_barcode, 1)

        result = self.basket.remove_products(
            [self.barcode, second_barcode]
        )

        self.assertTrue(result["success"])
        self.assertEqual(self.basket.get_items(), {})


if __name__ == "__main__":
    unittest.main()
