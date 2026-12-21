# INV-01 - Product Registration and Validation
# White-box testing - Branch Testing
# Abhinajan (an414)

import unittest
from source.inventory.catalogue import ProductCatalogue


class TestProductRegistrationBranches(unittest.TestCase):

    def register(self, **changes):
        catalogue = ProductCatalogue()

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

        return catalogue.register_product(**details)

    def test_barcode_branches(self):
        # invalid barcode branch
        for barcode in [123, "１２３４５６７８", "ABCDEFGH", "123"]:
            with self.subTest(barcode = barcode):
                with self.assertRaises(ValueError):
                    self.register(barcode = barcode)

        # valid barcode branch
        for length in [8, 12, 13, 14]:
            product = self.register(barcode = "1" * length)
            self.assertEqual(len(product.barcode), length)

    def test_name_and_category_branches(self):
        for changes in [
            {"name": None},
            {"name": ""},
            {"category": None},
            {"category": "unknown"}
        ]:
            with self.subTest(changes = changes):
                with self.assertRaises(ValueError):
                    self.register(**changes)

        product = self.register(name = " Milk ", category = "DAIRY")
        self.assertEqual(product.name, "Milk")
        self.assertEqual(product.category, "dairy")

    def test_price_and_capacity_branches(self):
        for changes in [
            {"price": "invalid"},
            {"price": "NaN"},
            {"price": 0},
            {"max_stock": 0},
            {"max_stock": 1.5}
        ]:
            with self.subTest(changes = changes):
                with self.assertRaises(ValueError):
                    self.register(**changes)

        product = self.register(price = "0.01", max_stock = 1)
        self.assertEqual(product.max_stock, 1)

    def test_expiry_branches(self):
        # explore true and false outcomes of expiry validation
        cases = [
            (True, True, True),
            (True, False, False),
            (False, True, True),
            (False, False, True),
            ("yes", True, False),
            (True, "yes", False)
        ]

        for perishable, expiry, accepted in cases:
            with self.subTest(perishable = perishable, expiry = expiry):
                if accepted:
                    product = self.register(
                        is_perishable = perishable,
                        expiry_required = expiry
                    )
                    self.assertEqual(product.expiry_required, expiry)
                else:
                    with self.assertRaises(ValueError):
                        self.register(
                            is_perishable = perishable,
                            expiry_required = expiry
                        )

    def test_duplicate_barcode_branches(self):
        catalogue = ProductCatalogue()

        details = (
            "12345678", "Milk", "dairy", "1.50", 100, True, True
        )

        # barcode absent - accepted
        catalogue.register_product(*details)

        # barcode present - rejected
        with self.assertRaises(ValueError):
            catalogue.register_product(*details)

        self.assertEqual(len(catalogue), 1)


if __name__ == "__main__":
    unittest.main()