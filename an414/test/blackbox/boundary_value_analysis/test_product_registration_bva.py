# INV-01 - Product Registration and Validation
# Black-box testing - Boundary Value Analysis
# Abhinajan (an414)

import unittest
from source.inventory.catalogue import ProductCatalogue


class TestProductRegistrationBVA(unittest.TestCase):

    def setUp(self):
        self.product_data = {
            "barcode": "1234567890123",
            "name": "Milk",
            "category": "dairy",
            "price": 1.50,
            "max_stock": 100,
            "is_perishable": True,
            "expiry_required": True
        }

    def assert_accepted(self, field, value):
        # check that a valid boundary value is accepted
        catalogue = ProductCatalogue()
        product_data = self.product_data.copy()
        product_data[field] = value

        catalogue.register_product(**product_data)

        self.assertEqual(len(catalogue), 1)

    def assert_rejected(self, field, value):
        # check that an invalid boundary value is rejected
        catalogue = ProductCatalogue()
        product_data = self.product_data.copy()
        product_data[field] = value

        with self.assertRaises(ValueError):
            catalogue.register_product(**product_data)

        self.assertEqual(len(catalogue), 0)

    # barcode length

    def test_bva01_below_minimum_barcode(self):
        self.assert_rejected("barcode", "1" * 7)

    def test_bva02_minimum_barcode(self):
        self.assert_accepted("barcode", "1" * 8)

    def test_bva03_above_eight_digits(self):
        self.assert_rejected("barcode", "1" * 9)

    def test_bva04_below_twelve_digits(self):
        self.assert_rejected("barcode", "1" * 11)

    def test_bva05_twelve_digits(self):
        self.assert_accepted("barcode", "1" * 12)

    def test_bva06_thirteen_digits(self):
        self.assert_accepted("barcode", "1" * 13)

    def test_bva07_maximum_barcode(self):
        self.assert_accepted("barcode", "1" * 14)

    def test_bva08_above_maximum_barcode(self):
        self.assert_rejected("barcode", "1" * 15)

    # product price

    def test_bva09_negative_price(self):
        self.assert_rejected("price", -0.01)

    def test_bva10_zero_price(self):
        self.assert_rejected("price", 0)

    def test_bva11_positive_price(self):
        self.assert_accepted("price", 0.01)

    # maximum stock capacity

    def test_bva12_negative_capacity(self):
        self.assert_rejected("max_stock", -1)

    def test_bva13_zero_capacity(self):
        self.assert_rejected("max_stock", 0)

    def test_bva14_minimum_capacity(self):
        self.assert_accepted("max_stock", 1)

    def test_bva15_above_minimum_capacity(self):
        self.assert_accepted("max_stock", 2)

    # product name length

    def test_bva16_empty_name(self):
        self.assert_rejected("name", "")

    def test_bva17_single_character_name(self):
        self.assert_accepted("name", "A")

    def test_bva18_two_character_name(self):
        self.assert_accepted("name", "AB")


if __name__ == "__main__":
    unittest.main()