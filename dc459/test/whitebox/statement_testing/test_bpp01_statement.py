
"""Statement tests for BPP-01.

User Story: Basket Management and Product Scanning
Testing Technique: White-box Statement Testing
Author: Delix Chacko (dc459)
"""

import unittest
from decimal import Decimal

from source.basket.basket import Basket


class TestBPP01StatementTesting(unittest.TestCase):
    """Exercise executable statements within the Basket class."""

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

    def assert_rejected(self, expected_message):
        """Verify rejection without modifying basket data."""

        before = self.basket.get_items()

        result = self.basket.add_product(self.barcode)

        self.assertFalse(result["success"])
        self.assertEqual(result["message"], expected_message)
        self.assertIsNone(result["product"])
        self.assertEqual(self.basket.get_items(), before)

    def test_st01_successful_product_addition(self):
        """ST-01: Execute successful product addition statements."""

        result = self.basket.add_product(self.barcode)

        self.assertTrue(result["success"])
        self.assertEqual(result["product"]["barcode"], self.barcode)
        self.assertEqual(result["product"]["name"], "Milk")
        self.assertEqual(
            result["product"]["unit_price"], Decimal("1.50")
        )
        self.assertEqual(result["product"]["quantity"], 1)
        self.assertIn("Milk", result["message"])

    def test_st02_existing_product_update(self):
        """ST-02: Execute existing product quantity update."""

        first = self.basket.add_product(self.barcode, 2)
        second = self.basket.add_product(self.barcode, 3)

        self.assertTrue(first["success"])
        self.assertTrue(second["success"])
        self.assertEqual(second["product"]["quantity"], 5)
        self.assertEqual(len(self.basket.get_items()), 1)

    def test_st03_invalid_product_type(self):
        """ST-03: Execute invalid product information rejection."""

        self.catalogue[self.barcode] = "Invalid product"

        self.assert_rejected(
            "Invalid product information."
        )

    def test_st04_missing_product_fields(self):
        """ST-04: Execute incomplete product information rejection."""

        del self.catalogue[self.barcode]["unit_price"]

        self.assert_rejected(
            "Incomplete product information."
        )

    def test_st05_invalid_product_name(self):
        """ST-05: Execute invalid product name rejection."""

        self.catalogue[self.barcode]["name"] = ""

        self.assert_rejected(
            "Invalid product name."
        )

    def test_st06_price_conversion_exception(self):
        """ST-06: Execute price conversion exception handler."""

        self.catalogue[self.barcode]["unit_price"] = "invalid"

        self.assert_rejected(
            "Invalid product price."
        )

    def test_st07_negative_product_price(self):
        """ST-07: Execute negative price rejection."""

        self.catalogue[self.barcode]["unit_price"] = "-1.50"

        self.assert_rejected(
            "Invalid product price."
        )

    def test_st08_non_finite_product_price(self):
        """ST-08: Execute non-finite price rejection."""

        self.catalogue[self.barcode]["unit_price"] = "NaN"

        self.assert_rejected(
            "Invalid product price."
        )

    def test_st09_invalid_stock_information(self):
        """ST-09: Execute invalid stock information rejection."""

        self.catalogue[self.barcode]["stock"] = -1

        self.assert_rejected(
            "Invalid stock information."
        )

    def test_st10_invalid_maximum_quantity(self):
        """ST-10: Execute invalid quantity restriction rejection."""

        self.catalogue[self.barcode]["max_quantity"] = 0

        self.assert_rejected(
            "Invalid quantity restriction."
        )

    def test_st11_invalid_availability_information(self):
        """ST-11: Execute invalid availability information rejection."""

        self.catalogue[self.barcode]["available"] = "yes"

        self.assert_rejected(
            "Invalid availability information."
        )

    def test_st12_empty_basket_retrieval(self):
        """ST-12: Execute retrieval of an empty basket."""

        self.assertEqual(self.basket.get_items(), {})

    def test_st13_internal_basket_data_protection(self):
        """ST-13: Verify returned basket data is an independent copy."""

        result = self.basket.add_product(self.barcode)
        self.assertTrue(result["success"])

        items = self.basket.get_items()

        items[self.barcode]["quantity"] = 999

        self.assertEqual(
            self.basket.get_items()[self.barcode]["quantity"], 1
        )

        items.clear()

        self.assertEqual(len(self.basket.get_items()), 1)

    def test_st14_consistent_failure_response(self):
        """ST-14: Execute the failure response helper."""

        result = self.basket._failure("Test error.")

        self.assertEqual(
            result,
            {
                "success": False,
                "message": "Test error.",
                "product": None
            }
        )

    def test_st15_returned_product_data_protection(self):
        """ST-15: Verify returned product cannot modify basket data."""

        result = self.basket.add_product(self.barcode)
        self.assertTrue(result["success"])

        result["product"]["quantity"] = 999

        self.assertEqual(
            self.basket.get_items()[self.barcode]["quantity"], 1
        )


if __name__ == "__main__":
    unittest.main()
