# INV-01 - Product Registration and Validation
# Black-box testing - Equivalence Partitioning
# Abhinajan (an414)

import unittest
from decimal import Decimal
from source.inventory.catalogue import ProductCatalogue


class TestProductRegistration(unittest.TestCase):

    def setUp(self):
        # create a fresh catalogue before each test
        self.catalogue = ProductCatalogue()

        self.product_data = {
            "barcode": "1234567890123",
            "name": "Milk",
            "category": "dairy",
            "price": 1.50,
            "max_stock": 100,
            "is_perishable": True,
            "expiry_required": True
        }

    def test_valid_product(self):
        product = self.catalogue.register_product(**self.product_data)

        self.assertEqual(product.barcode, "1234567890123")
        self.assertEqual(product.name, "Milk")
        self.assertEqual(product.category, "dairy")
        self.assertEqual(product.price, Decimal("1.50"))
        self.assertEqual(product.max_stock, 100)
        self.assertTrue(product.is_perishable)
        self.assertTrue(product.expiry_required)
        self.assertEqual(product.stock, 0)
        self.assertEqual(len(self.catalogue), 1)

    def test_non_perishable_product(self):
        self.product_data["is_perishable"] = False
        self.product_data["expiry_required"] = False

        product = self.catalogue.register_product(**self.product_data)

        self.assertFalse(product.is_perishable)
        self.assertFalse(product.expiry_required)

    def test_invalid_product_details(self):
        # representative values from invalid input partitions
        invalid_cases = [
            ("barcode", "ABCDEFGHIJKLM"),
            ("barcode", "123"),
            ("name", ""),
            ("name", "   "),
            ("category", "invalid"),
            ("price", -1),
            ("price", "invalid"),
            ("max_stock", -10),
            ("max_stock", 2.5),
            ("is_perishable", "yes"),
            ("expiry_required", "yes"),
            ("expiry_required", False)
        ]

        # create an existing product to check it remains unchanged
        existing_data = self.product_data.copy()
        existing_data["barcode"] = "9876543210987"

        original = self.catalogue.register_product(**existing_data)

        for field, value in invalid_cases:
            with self.subTest(field = field, value = value):
                product_data = self.product_data.copy()
                product_data[field] = value

                with self.assertRaises(ValueError):
                    self.catalogue.register_product(**product_data)

                self.assertEqual(len(self.catalogue), 1)
                self.assertEqual(
                    self.catalogue.get_product(original.barcode),
                    original
                )

    def test_duplicate_barcode(self):
        original = self.catalogue.register_product(**self.product_data)

        self.product_data["name"] = "Duplicate Milk"

        with self.assertRaises(ValueError):
            self.catalogue.register_product(**self.product_data)

        self.assertEqual(len(self.catalogue), 1)
        self.assertEqual(
            self.catalogue.get_product(original.barcode),
            original
        )


if __name__ == "__main__":
    unittest.main()