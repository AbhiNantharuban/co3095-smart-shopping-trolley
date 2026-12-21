# INV-01 - Product Registration and Validation
# White-box testing - Statement Testing
# Abhinajan (an414)

import unittest
from source.inventory.catalogue import ProductCatalogue


class TestProductRegistrationStatement(unittest.TestCase):

    def setUp(self):
        self.catalogue = ProductCatalogue()

    def register(self, **changes):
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

    def test_successful_statements(self):
        # execute product creation and catalogue insertion
        product = self.register(name = " Milk ", category = "DAIRY")

        self.assertEqual(product.name, "Milk")
        self.assertEqual(product.category, "dairy")
        self.assertEqual(product.stock, 0)
        self.assertEqual(self.catalogue.get_product(product.barcode), product)

    def test_validation_statements(self):
        # execute each reachable validation error statement
        cases = [
            {"barcode": "123"},
            {"name": None},
            {"category": "unknown"},
            {"price": "invalid"},
            {"price": "Infinity"},
            {"price": -1},
            {"max_stock": 0},
            {"is_perishable": 1},
            {"expiry_required": 1},
            {"expiry_required": False}
        ]

        for changes in cases:
            with self.subTest(changes = changes):
                with self.assertRaises(ValueError):
                    self.register(**changes)

                self.assertEqual(len(self.catalogue), 0)

    def test_duplicate_statement(self):
        original = self.register()

        # execute the duplicate barcode rejection statement
        with self.assertRaises(ValueError):
            self.register()

        self.assertEqual(len(self.catalogue), 1)
        self.assertEqual(self.catalogue.get_product(original.barcode), original)


if __name__ == "__main__":
    unittest.main()