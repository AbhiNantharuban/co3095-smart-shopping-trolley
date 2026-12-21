# INV-01 - Product Registration and Validation
# White-box testing - Condition Testing
# Abhinajan (an414)

import unittest
from source.inventory.catalogue import ProductCatalogue


class TestProductRegistrationConditions(unittest.TestCase):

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

    def test_barcode_conditions(self):
        # isolate each condition in the compound barcode check
        cases = [
            123,          # not a string
            "１２３４５６７８",  # string but not ASCII
            "1234567X",   # ASCII but not digits
            "1234567"     # digits but invalid length
        ]

        for barcode in cases:
            with self.subTest(barcode = barcode):
                with self.assertRaisesRegex(ValueError, "Invalid barcode format"):
                    self.register(barcode = barcode)

        # all rejection conditions are false
        self.assertEqual(
            self.register(barcode = "12345678").barcode, "12345678"
        )

    def test_name_and_category_conditions(self):
        # invalid type and invalid content tested separately
        for changes in [
            {"name": None},
            {"name": "   "},
            {"category": None},
            {"category": "unknown"}
        ]:
            with self.subTest(changes = changes):
                with self.assertRaises(ValueError):
                    self.register(**changes)

        self.assertEqual(self.register().category, "dairy")

    def test_price_conditions(self):
        # non-finite price, non-positive price and valid price
        for price in ["NaN", -1, 0]:
            with self.subTest(price = price):
                with self.assertRaises(ValueError):
                    self.register(price = price)

        self.assertEqual(str(self.register(price = "0.01").price), "0.01")

    def test_capacity_conditions(self):
        # invalid integer type and invalid integer value
        for capacity in [True, 1.5, 0, -1]:
            with self.subTest(capacity = capacity):
                with self.assertRaises(ValueError):
                    self.register(max_stock = capacity)

        self.assertEqual(self.register(max_stock = 1).max_stock, 1)

    def test_expiry_conditions(self):
        # truth table for perishable and not expiry_required
        for perishable, expiry in [
            (True, True),
            (True, False),
            (False, True),
            (False, False)
        ]:
            with self.subTest(perishable = perishable, expiry = expiry):
                if perishable and not expiry:
                    with self.assertRaises(ValueError):
                        self.register(
                            is_perishable = perishable,
                            expiry_required = expiry
                        )
                else:
                    product = self.register(
                        is_perishable = perishable,
                        expiry_required = expiry
                    )

                    self.assertEqual(product.is_perishable, perishable)
                    self.assertEqual(product.expiry_required, expiry)


if __name__ == "__main__":
    unittest.main()