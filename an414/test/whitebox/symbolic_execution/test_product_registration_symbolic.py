# INV-01 - Product Registration and Validation
# White-box testing - Symbolic Execution
# Abhinajan (an414)

import unittest
from source.inventory.catalogue import ProductCatalogue


class TestProductRegistrationSymbolic(unittest.TestCase):

    def setUp(self):
        self.catalogue = ProductCatalogue()

    def register(self, **changes):
        # default inputs satisfy the successful registration path
        details = {
            "barcode": "1234567890123",
            "name": "Milk",
            "category": "dairy",
            "price": "1.50",
            "max_stock": 100,
            "is_perishable": True,
            "expiry_required": True
        }

        details.update(changes)

        return self.catalogue.register_product(**details)

    def test_valid_path(self):
        product = self.register()

        self.assertEqual(product.stock, 0)
        self.assertEqual(len(self.catalogue), 1)

    def test_invalid_paths(self):
        # select inputs that violate individual path conditions
        cases = [
            ("SE01", {"barcode": 123}, "Invalid barcode format"),
            ("SE02", {"barcode": "１２３４５６７８"}, "Invalid barcode format"),
            ("SE03", {"barcode": "ABCDEFGH"}, "Invalid barcode format"),
            ("SE04", {"barcode": "123"}, "Invalid barcode format"),
            ("SE05", {"name": ""}, "Product name cannot be empty"),
            ("SE06", {"category": "unknown"}, "Invalid product category"),
            ("SE07", {"price": "abc"}, "Invalid product price"),
            ("SE08", {"price": "NaN"}, "Price must be positive and finite"),
            ("SE09", {"price": 0}, "Price must be positive and finite"),
            ("SE10", {"max_stock": 0}, "Maximum stock must be a positive integer"),
            ("SE11", {"max_stock": 1.5}, "Maximum stock must be a positive integer"),
            ("SE12", {"is_perishable": "yes"}, "Invalid perishable status"),
            ("SE13", {"expiry_required": "yes"}, "Invalid expiry requirement"),
            ("SE14", {"expiry_required": False}, "Perishable products require expiry tracking")
        ]

        for path, changes, message in cases:
            with self.subTest(path = path):
                with self.assertRaisesRegex(ValueError, message):
                    self.register(**changes)

                self.assertEqual(len(self.catalogue), 0)

    def test_duplicate_path(self):
        # valid details but barcode already exists
        original = self.register()

        with self.assertRaisesRegex(ValueError, "Barcode already registered"):
            self.register()

        self.assertEqual(len(self.catalogue), 1)
        self.assertEqual(
            self.catalogue.get_product(original.barcode), original
        )

    def test_non_perishable_path(self):
        product = self.register(
            is_perishable = False,
            expiry_required = False
        )

        self.assertFalse(product.is_perishable)
        self.assertEqual(product.stock, 0)


if __name__ == "__main__":
    unittest.main()