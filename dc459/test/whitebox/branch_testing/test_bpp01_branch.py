"""Branch tests for BPP-01.

User Story: Basket Management and Product Scanning
Testing Technique: White-box Branch Testing
Author: Delix Chacko (dc459)
"""

import unittest
from decimal import Decimal

from source.basket.basket import Basket

class TestBPP01BranchTesting(unittest.TestCase):
    """Exercise alternative decision outcomes in basket management. """

    def setUp(self):
        """Prepare valid catalogue data before each test"""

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

    def assert_rejected(self, barcode, quantity, expected_message):
        """Verify the rejection branch and unchanged basket state."""

        before = self.basket.get_items()

        result = self.basket.add_product(barcode, quantity)

        self.assertFalse(result["success"])
        self.assertEqual(result["message"], expected_message)
        self.assertIsNone(result["product"])
        self.assertEqual(self.basket.get_items(), before)

    def test_bt01_successful_branch(self):
        """BT-01: Valid input passes all validation decisions."""

        result = self.basket.add_product(self.barcode, 2)

        self.assertTrue(result["success"])
        self.assertEqual(result["product"]["quantity"], 2)
        self.assertEqual(
            result["product"]["unit_price"], Decimal("1.50")
        )

    def test_bt02_invalid_barcode_type(self):
        """BT-02: Non-string barcode follows rejection branch."""

        self.assert_rejected(
            5001234567890, 1,
            "Barcode must be a string."
        )

    def test_bt03_empty_barcode(self):
        """BT-03: Empty barcode follows rejection branch."""

        self.assert_rejected(
            "  ", 1,
            "Barcode cannot be empty."
        )

    def test_bt04_invalid_barcode_characters(self):
        """BT-04: Non-numerical barcode follows rejection branch."""

        self.assert_rejected(
            "ABC123", 1,
            "Barcode must contain only digits."
        )

    def test_bt05_invalid_quantity(self):
        """BT-05: Invalid quantity follows rejection branch."""

        self.assert_rejected(
            self.barcode, 0,
            "Quantity must be a positive integer."
        )

    def test_bt06_unknown_product(self):
        """BT-06: Missing catalogue product follows rejection branch."""

        self.assert_rejected(
            "9999999999999", 1,
            "Product barcode not recognised."
        )

    def test_bt07_invalid_product_type(self):
        """BT-07: Invalid product structure follows rejection branch."""

        self.catalogue[self.barcode]= ["Milk", "1.50"]

        self.assert_rejected(
            self.barcode, 1,
            "Invalid product information."
        )

    def test_bt08_missing_required_fields(self):
        """BT-08: Incomplete product follows rejection branch."""

        del self.catalogue[self.barcode]["stock"]

        self.assert_rejected(
            self.barcode, 1,
            "Incomplete product information."
        )

    def test_bt09_invalid_product_name(self):
        """BT-09: Invalid name follows rejection branch."""

        self.catalogue[self.barcode]["name"] = 123

        self.assert_rejected(
            self.barcode, 1,
            "Invalid product name."
        )

    def test_bt10_price_conversion_failure(self):
        """BT-10: Invalid price activates exception handler."""

        self.catalogue[self.barcode]["unit_price"] = "abc"
        self.assert_rejected(
            self.barcode, 1,
            "Invalid product price."
        )

    def test_bt11_invalid_product_price(self):
        """BT-11: Negative price follows rejection branch."""

        self.catalogue[self.barcode]["unit_price"] = "-2.00"

        self.assert_rejected(
            self.barcode, 1,
            "Invalid product price."
        )

    def test_bt12_invalid_stock(self):
        """BT-12: Invalid stock follows rejection branch."""

        self.catalogue[self.barcode]["stock"] = "20"

        self.assert_rejected(
            self.barcode, 1,
            "Invalid stock information."
        )

    def test_bt13_invalid_maximum_quantity(self):
        """BT-13: Invalid maximum quantity follows rejection branch."""

        self.catalogue[self.barcode]["max_quantity"] = -1

        self.assert_rejected(
            self.barcode, 1,
            "Invalid quantity restriction."
        )

    def test_bt14_invalid_availability(self):
        """BT-14: Invalid availability type follows rejection branch."""

        self.catalogue[self.barcode]["available"] = 1

        self.assert_rejected(
            self.barcode, 1,
            "Invalid availability information."
        )

    def test_bt15_unavailable_product(self):
        """BT-15: Unavailable product follows rejection branch."""

        self.catalogue[self.barcode]["available"] = False

        self.assert_rejected(
            self.barcode, 1,
            "Product is unavailable."
        )

    def test_bt16_insufficient_stock(self):
        """BT-16: Quantity exceeding stock follows rejection branch."""

        self.catalogue[self.barcode]["stock"] = 2

        self.assert_rejected(
            self.barcode, 3,
            "Insufficient product stock."
        )

    def test_bt17_maximum_quantity_exceeded(self):
        """BT-17: Quantity exceeding restriction is rejected."""

        self.assert_rejected(
            self.barcode, 6,
            "Maximum quantity exceeded."
        )

    def test_bt18_existing_product_update(self):
        """BT-18: Existing product follows successful update path."""

        first =self.basket.add_product(self.barcode, 2)
        second =self.basket.add_product(self.barcode, 3)

        self.assertTrue(first["success"])
        self.assertTrue(second["success"])
        self.assertEqual(second["product"]["quantity"], 5)
        self.assertEqual(len(self.basket.get_items()), 1)

        self.assert_rejected(
            self.barcode, 1,
            "Maximum quantity exceeded."
        )

if __name__ == "__main__":
    unittest.main()
