# INV-02 - Controlled Product Information Updates
# White-box testing - Concolic Testing
# Abhinajan (an414)

import unittest
from dataclasses import replace

from source.inventory.catalogue import ProductCatalogue


class TestProductUpdatesConcolic(unittest.TestCase):

    def prepare(self, reserved = 0):
        self.catalogue = ProductCatalogue()
        self.barcode = "1234567890123"

        product = self.catalogue.register_product(
            self.barcode, "Milk", "dairy", "1.50", 100, True, True
        )

        self.catalogue._products[self.barcode] = replace(
            product, stock = 10, reserved_stock = reserved
        )

    def test_concolic_validation_paths(self):
        self.prepare()

        # start with a successful concrete execution
        self.catalogue.update_product(self.barcode, name = "Fresh Milk")
        seed = self.catalogue.get_update_history()[-1]

        # derive alternative inputs from the original product state
        cases = [
            ("CT01", {}, "No product updates provided"),
            ("CT02", {"stock": seed.before.stock}, "Invalid product update field"),
            ("CT03", {"name": seed.before.name}, "No product information changed"),
            ("CT04", {"name": ""}, "Product name cannot be empty"),
            ("CT05", {"price": seed.before.price - seed.before.price},
             "Price must be positive and finite"),
            ("CT06", {"max_stock": seed.before.stock - 1},
             "Capacity cannot be below existing stock"),
            ("CT07", {"category": seed.before.category + " invalid"},
             "Invalid product category")
        ]

        for path, changes, message in cases:
            with self.subTest(path = path):
                self.prepare()

                original = self.catalogue.get_product(self.barcode)

                with self.assertRaisesRegex(ValueError, message):
                    self.catalogue.update_product(self.barcode, **changes)

                self.assertEqual(
                    self.catalogue.get_product(self.barcode), original
                )
                self.assertEqual(len(self.catalogue.get_update_history()), 0)

    def test_concolic_capacity_boundary(self):
        self.prepare()

        product = self.catalogue.get_product(self.barcode)

        # solve M >= S at the capacity boundary
        seed = self.catalogue.update_product(
            self.barcode, max_stock = product.stock
        )

        self.assertEqual(seed.max_stock, seed.stock)

        # negate the successful capacity condition
        with self.assertRaisesRegex(ValueError, "Capacity cannot be below"):
            self.catalogue.update_product(
                self.barcode, max_stock = seed.stock - 1
            )

    def test_concolic_reserved_stock(self):
        # both operations succeed when reserved stock is zero
        for changes in [
            {"barcode": "1234567890124"},
            {"active": False}
        ]:
            with self.subTest(changes = changes):
                self.prepare()

                seed = self.catalogue.update_product(self.barcode, **changes)
                self.assertEqual(seed.reserved_stock, 0)

                # negate R = 0 by introducing reserved stock
                self.prepare(reserved = seed.reserved_stock + 1)

                original = self.catalogue.get_product(self.barcode)

                with self.assertRaisesRegex(ValueError, "stock is reserved"):
                    self.catalogue.update_product(self.barcode, **changes)

                self.assertEqual(
                    self.catalogue.get_product(self.barcode), original
                )
                self.assertEqual(len(self.catalogue.get_update_history()), 0)

    def test_concolic_duplicate_barcode(self):
        self.prepare()

        new_barcode = "1234567890124"

        # initial execution with a unique barcode
        self.catalogue.update_product(
            self.barcode, barcode = new_barcode
        )

        # introduce a product occupying the proposed barcode
        self.prepare()

        self.catalogue.register_product(
            new_barcode, "Rice", "pantry", "2.00", 50, False, False
        )

        with self.assertRaisesRegex(ValueError, "Barcode already registered"):
            self.catalogue.update_product(
                self.barcode, barcode = new_barcode
            )


if __name__ == "__main__":
    unittest.main()