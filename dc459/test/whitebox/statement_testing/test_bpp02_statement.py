"""Statement tests for BPP-02.

User Story: BPP-02 - Basket Modification and Automatic Recalculation
Testing Technique: White-box Statement Testing
Author: Delix Chacko (dc459)
"""

import unittest
from decimal import Decimal

from source.basket.basket import Basket


class TestBPP02StatementTesting(unittest.TestCase):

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

    def test_st01_successful_quantity_increase(self):
        """ST-01: Execute successful quantity update statements."""

        result = self.basket.update_quantity("1001", 3)

        self.assertTrue(result["success"])
        self.assertEqual(result["product"]["quantity"], 3)
        self.assertEqual(
            result["summary"]["subtotal"],
            Decimal("6.90")
        )

    def test_st02_invalid_barcode_type(self):
        """ST-02: Execute invalid barcode type return statement."""

        before = self.basket.get_items()

        result = self.basket.update_quantity(1001, 3)

        self.assertFalse(result["success"])
        self.assertEqual(
            result["message"],
            "Barcode must be a string."
        )
        self.assertEqual(self.basket.get_items(), before)

    def test_st03_to_st06_quantity_validation(self):
        """Execute quantity validation failure statements."""

        cases = [
            ("ST-03", "", 3,
             "Barcode cannot be empty."),

            ("ST-04", "ABC", 3,
             "Barcode must contain only digits."),

            ("ST-05", "1001", 0,
             "Quantity must be a positive integer."),

            ("ST-06", "9999", 3,
             "Product is not in the basket.")
        ]

        for test_id, barcode, quantity, expected in cases:
            with self.subTest(test_id=test_id):
                before = self.basket.get_items()

                result = self.basket.update_quantity(
                    barcode, quantity
                )

                self.assertFalse(result["success"])
                self.assertEqual(result["message"], expected)
                self.assertEqual(self.basket.get_items(), before)

    def test_st07_invalid_product_information(self):
        """ST-07: Execute invalid product information statement."""

        before = self.basket.get_items()

        self.catalogue["1001"] = None

        result = self.basket.update_quantity("1001", 3)

        self.assertFalse(result["success"])
        self.assertEqual(
            result["message"],
            "Invalid product information."
        )
        self.assertEqual(self.basket.get_items(), before)

    def test_st12_to_st13_quantity_restrictions(self):
        """Execute stock and maximum quantity rejection statements."""

        cases = [
            ("ST-12", "1002", 6,
             "Insufficient product stock."),

            ("ST-13", "1001", 6,
             "Maximum quantity exceeded.")
        ]

        for test_id, barcode, quantity, expected in cases:
            with self.subTest(test_id=test_id):
                before = self.basket.get_items()

                result = self.basket.update_quantity(
                    barcode, quantity
                )

                self.assertFalse(result["success"])
                self.assertEqual(result["message"], expected)
                self.assertEqual(self.basket.get_items(), before)

    def test_st08_to_st11_catalogue_validation(self):
        """Execute catalogue validation statements."""

        cases = [
            ("ST-08", "stock", -1,
             "Invalid stock information."),

            ("ST-09", "max_quantity", 0,
             "Invalid quantity restriction."),

            ("ST-10", "available", "yes",
             "Invalid availability information."),

            ("ST-11", "available", False,
             "Product is unavailable.")
        ]

        for test_id, field, value, expected in cases:
            with self.subTest(test_id=test_id):
                before = self.basket.get_items()
                original = self.catalogue["1001"][field]

                try:
                    self.catalogue["1001"][field] = value

                    result = self.basket.update_quantity(
                        "1001", 3
                    )

                    self.assertFalse(result["success"])
                    self.assertEqual(result["message"], expected)
                    self.assertEqual(
                        self.basket.get_items(), before
                    )

                finally:
                    self.catalogue["1001"][field] = original

    def test_st14_to_st17_invalid_single_removal(self):
        """Execute individual removal rejection statements."""

        cases = [
            ("ST-14", 1001,
             "Barcode must be a string."),

            ("ST-15", "",
             "Barcode cannot be empty."),

            ("ST-16", "ABC",
             "Barcode must contain only digits."),

            ("ST-17", "9999",
             "Product is not in the basket.")
        ]

        for test_id, barcode, expected in cases:
            with self.subTest(test_id=test_id):
                before = self.basket.get_items()

                result = self.basket.remove_product(barcode)

                self.assertFalse(result["success"])
                self.assertEqual(result["message"], expected)
                self.assertEqual(
                    self.basket.get_items(), before
                )

    def test_st18_successful_single_removal(self):
        """Execute successful individual removal statements."""

        result = self.basket.remove_product("1001")

        self.assertTrue(result["success"])
        self.assertNotIn("1001", self.basket.get_items())
        self.assertIn("1002", self.basket.get_items())

        self.assertEqual(
            result["summary"]["subtotal"],
            Decimal("2.40")
        )

        self.assertEqual(
            result["summary"]["total_quantity"], 2
        )

    def test_st19_to_st25_invalid_multiple_removal(self):
        """Execute multiple removal rejection statements."""

        cases = [
            ("ST-19", "1001",
             "Barcodes must be a list or tuple."),

            ("ST-20", [],
             "No products selected for removal."),

            ("ST-21", [1001],
             "Barcode must be a string."),

            ("ST-22", [""],
             "Barcode cannot be empty."),

            ("ST-23", ["ABC"],
             "Barcode must contain only digits."),

            ("ST-24", ["1001", "9999"],
             "Product is not in the basket."),

            ("ST-25", ["1001", "1001"],
             "Duplicate barcode in removal request.")
        ]

        for test_id, barcodes, expected in cases:
            with self.subTest(test_id=test_id):
                before = self.basket.get_items()

                result = self.basket.remove_products(barcodes)

                self.assertFalse(result["success"])
                self.assertEqual(result["message"], expected)
                self.assertEqual(
                    self.basket.get_items(), before
                )

    def test_st26_successful_multiple_removal(self):
        """Execute successful multiple removal statements."""

        result = self.basket.remove_products(
            ["1001", "1002"]
        )

        self.assertTrue(result["success"])
        self.assertEqual(self.basket.get_items(), {})
        self.assertEqual(len(result["products"]), 2)

        self.assertEqual(
            result["summary"]["subtotal"],
            Decimal("0.00")
        )

        self.assertEqual(
            result["summary"]["total_quantity"], 0
        )

        self.assertEqual(
            result["summary"]["total"],
            Decimal("0.00")
        )

    def test_st27_calculate_subtotal(self):
        """Execute basket subtotal calculation statements."""

        subtotal = self.basket.calculate_subtotal()

        self.assertEqual(
            subtotal, Decimal("5.40")
        )

    def test_st28_calculate_discount(self):
        """Execute current discount calculation statement."""

        discount = self.basket.calculate_discount()

        self.assertEqual(
            discount, Decimal("0.00")
        )

    def test_st29_calculate_total(self):
        """Execute final total calculation statements."""

        total = self.basket.calculate_total()

        self.assertEqual(
            total, Decimal("5.40")
        )

    def test_st30_get_summary(self):
        """Execute basket summary statements."""

        summary = self.basket.get_summary()

        self.assertEqual(summary["total_quantity"], 4)

        self.assertEqual(
            summary["subtotal"], Decimal("5.40")
        )

        self.assertEqual(
            summary["discount"], Decimal("0.00")
        )

        self.assertEqual(
            summary["total"], Decimal("5.40")
        )

        self.assertEqual(len(summary["items"]), 2)
        self.assertIn("1001", summary["items"])
        self.assertIn("1002", summary["items"])

        self.assertEqual(
            summary["items"]["1001"]["quantity"], 2
        )

        self.assertEqual(
            summary["items"]["1002"]["quantity"], 2
        )

if __name__ == "__main__":
    unittest.main()
