# INV-01 - Product Registration and Validation
# Black-box testing - Category Partition Testing
# Abhinajan (an414)

import unittest
from decimal import Decimal

from source.inventory.catalogue import ProductCatalogue


class TestProductRegistrationCP(unittest.TestCase):

    def test_valid_combinations(self):
        # combine barcode lengths, categories and expiry requirements
        cases = [
            ("12345678", "Milk", "dairy", "1.50", 100, True, True),
            ("123456789012", "Rice", "pantry", "2.00", 50, False, False),
            ("1234567890123", "Juice", "drinks", "0.01", 1, False, True),
            ("12345678901234", " Bread ", " BAKERY ", "1.20", 20, True, True)
        ]

        for details in cases:
            with self.subTest(details = details):
                catalogue = ProductCatalogue()
                product = catalogue.register_product(*details)

                self.assertEqual(product.stock, 0)
                self.assertEqual(product.name, details[1].strip())
                self.assertEqual(product.category, details[2].strip().lower())
                self.assertEqual(product.price, Decimal(details[3]))
                self.assertEqual(len(catalogue), 1)

    def test_invalid_combinations(self):
        # combine valid and invalid choices from different categories
        cases = [
            ("123", "", "dairy", "1.50", 100, True, True),
            ("12345678", "Milk", "unknown", "0", 100, True, True),
            ("123456789012", "Rice", "pantry", "2.00", 0, False, False),
            ("1234567890123", "Juice", "drinks", "NaN", 20, False, True),
            ("12345678901234", "Bread", "bakery", "1.20", 20, True, False)
        ]

        for details in cases:
            with self.subTest(details = details):
                catalogue = ProductCatalogue()

                with self.assertRaises(ValueError):
                    catalogue.register_product(*details)

                self.assertEqual(len(catalogue), 0)

    def test_duplicate_barcode_combination(self):
        # different product details cannot bypass barcode uniqueness
        catalogue = ProductCatalogue()

        original = catalogue.register_product(
            "12345678", "Milk", "dairy", "1.50", 100, True, True
        )

        with self.assertRaises(ValueError):
            catalogue.register_product(
                "12345678", "Rice", "pantry", "2.00", 50, False, False
            )

        self.assertEqual(len(catalogue), 1)
        self.assertEqual(catalogue.get_product("12345678"), original)


if __name__ == "__main__":
    unittest.main()