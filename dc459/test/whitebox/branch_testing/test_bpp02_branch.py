
"""Branch tests for BPP-02.

User Story: Basket Modification
Testing Technique: White-box Branch Testing
Author: Delix Chacko (dc459)
"""

import unittest

from source.basket.basket import Basket


class TestBPP02BranchTesting(unittest.TestCase):
    """Exercise alternative decision outcomes in basket modification."""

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

    def assert_rejected(self, result, expected_message, before):
        """Verify rejection branch and unchanged basket state."""

        self.assertFalse(result["success"])
        self.assertEqual(result["message"], expected_message)
        self.assertIsNone(result["product"])
        self.assertEqual(self.basket.get_items(), before)

    # UPDATE QUANTITY BRANCHES

    def test_bt01_update_quantity_success(self):
        """BT-01: Valid quantity follows successful update branch."""

        result = self.basket.update_quantity(self.barcode, 4)

        self.assertTrue(result["success"])
        self.assertEqual(
            self.basket.get_items()[self.barcode]["quantity"], 4
        )

    def test_bt02_update_invalid_barcode_type(self):
        """BT-02: Non-string barcode is rejected."""

        before = self.basket.get_items()
        result = self.basket.update_quantity(123, 3)

        self.assert_rejected(
            result, "Barcode must be a string.", before
        )

    def test_bt03_update_empty_barcode(self):
        """BT-03: Empty barcode is rejected."""

        before = self.basket.get_items()
        result = self.basket.update_quantity("  ", 3)

        self.assert_rejected(
            result, "Barcode cannot be empty.", before
        )

    def test_bt04_update_invalid_barcode_characters(self):
        """BT-04: Non-digit barcode is rejected."""

        before = self.basket.get_items()
        result = self.basket.update_quantity("ABC123", 3)

        self.assert_rejected(
            result, "Barcode must contain only digits.", before
        )

    def test_bt05_update_invalid_quantity(self):
        """BT-05: Non-positive quantity is rejected."""

        before = self.basket.get_items()
        result = self.basket.update_quantity(self.barcode, 0)

        self.assert_rejected(
            result, "Quantity must be a positive integer.", before
        )

    def test_bt06_update_non_integer_quantity(self):
        """BT-06: Non-integer quantity is rejected."""

        before = self.basket.get_items()
        result = self.basket.update_quantity(self.barcode, 2.5)

        self.assert_rejected(
            result, "Quantity must be a positive integer.", before
        )

    def test_bt07_update_product_not_in_basket(self):
        """BT-07: Missing basket product is rejected."""

        before = self.basket.get_items()
        result = self.basket.update_quantity("9999999999999", 2)

        self.assert_rejected(
            result, "Product is not in the basket.", before
        )

    def test_bt08_update_invalid_product_information(self):
        """BT-08: Invalid catalogue product is rejected."""

        self.catalogue[self.barcode] = ["Milk", "1.50"]
        before = self.basket.get_items()

        result = self.basket.update_quantity(self.barcode, 3)

        self.assert_rejected(
            result, "Invalid product information.", before
        )

    def test_bt09_update_invalid_stock(self):
        """BT-09: Invalid stock information is rejected."""

        self.catalogue[self.barcode]["stock"] = "20"
        before = self.basket.get_items()

        result = self.basket.update_quantity(self.barcode, 3)

        self.assert_rejected(
            result, "Invalid stock information.", before
        )

    def test_bt10_update_invalid_maximum_quantity(self):
        """BT-10: Invalid maximum quantity is rejected."""

        self.catalogue[self.barcode]["max_quantity"] = 0
        before = self.basket.get_items()

        result = self.basket.update_quantity(self.barcode, 3)

        self.assert_rejected(
            result, "Invalid quantity restriction.", before
        )

    def test_bt11_update_invalid_availability_type(self):
        """BT-11: Invalid availability type is rejected."""

        self.catalogue[self.barcode]["available"] = 1
        before = self.basket.get_items()

        result = self.basket.update_quantity(self.barcode, 3)

        self.assert_rejected(
            result, "Invalid availability information.", before
        )

    def test_bt12_update_unavailable_product(self):
        """BT-12: Unavailable product is rejected."""

        self.catalogue[self.barcode]["available"] = False
        before = self.basket.get_items()

        result = self.basket.update_quantity(self.barcode, 3)

        self.assert_rejected(
            result, "Product is unavailable.", before
        )

    def test_bt13_update_quantity_exceeds_stock(self):
        """BT-13: Quantity exceeding stock is rejected."""

        self.catalogue[self.barcode]["stock"] = 3
        before = self.basket.get_items()

        result = self.basket.update_quantity(self.barcode, 4)

        self.assert_rejected(
            result, "Insufficient product stock.", before
        )

    def test_bt14_update_quantity_exceeds_maximum(self):
        """BT-14: Quantity exceeding maximum is rejected."""

        before = self.basket.get_items()
        result = self.basket.update_quantity(self.barcode, 6)

        self.assert_rejected(
            result, "Maximum quantity exceeded.", before
        )

    # REMOVE SINGLE PRODUCT BRANCHES

    def test_bt15_remove_product_success(self):
        """BT-15: Existing product is successfully removed."""

        result = self.basket.remove_product(self.barcode)

        self.assertTrue(result["success"])
        self.assertEqual(result["message"],
                         "Product removed successfully.")
        self.assertEqual(self.basket.get_items(), {})

    def test_bt16_remove_invalid_barcode_type(self):
        """BT-16: Non-string barcode is rejected."""

        before = self.basket.get_items()
        result = self.basket.remove_product(123)

        self.assert_rejected(
            result, "Barcode must be a string.", before
        )

    def test_bt17_remove_empty_barcode(self):
        """BT-17: Empty barcode is rejected."""

        before = self.basket.get_items()
        result = self.basket.remove_product(" ")

        self.assert_rejected(
            result, "Barcode cannot be empty.", before
        )

    def test_bt18_remove_invalid_barcode_characters(self):
        """BT-18: Non-digit barcode is rejected."""

        before = self.basket.get_items()
        result = self.basket.remove_product("ABC123")

        self.assert_rejected(
            result, "Barcode must contain only digits.", before
        )

    def test_bt19_remove_product_not_in_basket(self):
        """BT-19: Missing product is rejected."""

        before = self.basket.get_items()
        result = self.basket.remove_product("9999999999999")

        self.assert_rejected(
            result, "Product is not in the basket.", before
        )

    # REMOVE MULTIPLE PRODUCTS BRANCHES

    def test_bt20_remove_multiple_products_success(self):
        """BT-20: Multiple existing products are removed."""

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
        self.assertEqual(len(result["products"]), 2)
        self.assertEqual(self.basket.get_items(), {})

    def test_bt21_remove_products_invalid_input_type(self):
        """BT-21: Input other than list or tuple is rejected."""

        before = self.basket.get_items()
        result = self.basket.remove_products(self.barcode)

        self.assert_rejected(
            result, "Barcodes must be a list or tuple.", before
        )

    def test_bt22_remove_products_empty_selection(self):
        """BT-22: Empty removal selection is rejected."""

        before = self.basket.get_items()
        result = self.basket.remove_products([])

        self.assert_rejected(
            result, "No products selected for removal.", before
        )

    def test_bt23_remove_products_invalid_barcode_type(self):
        """BT-23: Non-string barcode in list is rejected."""

        before = self.basket.get_items()
        result = self.basket.remove_products([123])

        self.assert_rejected(
            result, "Barcode must be a string.", before
        )

    def test_bt24_remove_products_empty_barcode(self):
        """BT-24: Empty barcode in list is rejected."""

        before = self.basket.get_items()
        result = self.basket.remove_products([" "])

        self.assert_rejected(
            result, "Barcode cannot be empty.", before
        )

    def test_bt25_remove_products_invalid_characters(self):
        """BT-25: Non-digit barcode in list is rejected."""

        before = self.basket.get_items()
        result = self.basket.remove_products(["ABC123"])

        self.assert_rejected(
            result, "Barcode must contain only digits.", before
        )

    def test_bt26_remove_products_missing_product(self):
        """BT-26: Barcode not in basket is rejected."""

        before = self.basket.get_items()
        result = self.basket.remove_products(
            [self.barcode, "9999999999999"]
        )

        self.assert_rejected(
            result, "Product is not in the basket.", before
        )

    def test_bt27_remove_products_duplicate_barcode(self):
        """BT-27: Duplicate barcode in request is rejected."""

        before = self.basket.get_items()
        result = self.basket.remove_products(
            [self.barcode, self.barcode]
        )

        self.assert_rejected(
            result, "Duplicate barcode in removal request.", before
        )


if __name__ == "__main__":
    unittest.main()
