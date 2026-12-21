# INV-01 - Product Registration and Validation
# White-box testing - Concolic Testing
# Abhinajan (an414)

import unittest
from source.inventory.catalogue import ProductCatalogue


class TestProductRegistrationConcolic(unittest.TestCase):

    def setUp(self):
        self.catalogue = ProductCatalogue()

        self.details = {
            "barcode": "1234567890123",
            "name": "Milk",
            "category": "dairy",
            "price": "1.50",
            "max_stock": 100,
            "is_perishable": True,
            "expiry_required": True
        }

        # start with a successful concrete execution
        self.seed = self.catalogue.register_product(**self.details)

    def test_negated_path_conditions(self):
        # derive alternative inputs from the successful execution
        cases = [
            ("CT01", {"barcode": self.seed.barcode[:-2]},
             "Invalid barcode format"),

            ("CT02", {"name": self.seed.name[:0]},
             "Product name cannot be empty"),

            ("CT03", {"category": self.seed.category + " invalid"},
             "Invalid product category"),

            ("CT04", {"price": self.seed.price - self.seed.price},
             "Price must be positive and finite"),

            ("CT05", {"max_stock": self.seed.max_stock - self.seed.max_stock},
             "Maximum stock must be a positive integer"),

            ("CT06", {"expiry_required": not self.seed.expiry_required},
             "Perishable products require expiry tracking")
        ]

        for path, changes, message in cases:
            with self.subTest(path = path):
                catalogue = ProductCatalogue()

                details = self.details.copy()
                details.update(changes)

                with self.assertRaisesRegex(ValueError, message):
                    catalogue.register_product(**details)

                self.assertEqual(len(catalogue), 0)

    def test_duplicate_barcode_path(self):
        # repeat the concrete input with an existing product
        with self.assertRaisesRegex(ValueError, "Barcode already registered"):
            self.catalogue.register_product(**self.details)

        self.assertEqual(len(self.catalogue), 1)
        self.assertEqual(
            self.catalogue.get_product(self.seed.barcode), self.seed
        )

    def test_minimum_capacity_path(self):
        # solve M > 0 for the smallest valid integer capacity
        catalogue = ProductCatalogue()

        details = self.details.copy()
        details["max_stock"] = self.seed.stock + 1

        product = catalogue.register_product(**details)

        self.assertEqual(product.max_stock, 1)
        self.assertEqual(product.stock, 0)

    def test_non_perishable_path(self):
        # explore the alternative perishable and expiry conditions
        catalogue = ProductCatalogue()

        details = self.details.copy()
        details["is_perishable"] = False
        details["expiry_required"] = False

        product = catalogue.register_product(**details)

        self.assertFalse(product.is_perishable)
        self.assertFalse(product.expiry_required)


if __name__ == "__main__":
    unittest.main()