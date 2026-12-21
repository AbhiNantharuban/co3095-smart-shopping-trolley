# INV-02 - Controlled Product Information Updates
# White-box testing - Condition Testing
# Abhinajan (an414)

import unittest
from dataclasses import replace

from source.inventory.catalogue import ProductCatalogue


class TestProductUpdatesConditions(unittest.TestCase):

    def prepare(self, active = True, reserved = 0):
        self.catalogue = ProductCatalogue()
        self.barcode = "1234567890123"
        self.other_barcode = "1234567890124"

        product = self.catalogue.register_product(
            self.barcode, "Milk", "dairy", "1.50", 100, True, True
        )

        self.catalogue.register_product(
            self.other_barcode, "Rice", "pantry", "2.00", 50, False, False
        )

        self.catalogue._products[self.barcode] = replace(
            product, stock = 10, active = active, reserved_stock = reserved
        )

    def test_product_existence_conditions(self):
        self.prepare()

        # first condition true: barcode is not a string
        with self.assertRaisesRegex(ValueError, "Product not found"):
            self.catalogue.update_product(None, name = "Fresh Milk")

        # first condition false, second true: barcode missing
        with self.assertRaisesRegex(ValueError, "Product not found"):
            self.catalogue.update_product(
                "9999999999999", name = "Fresh Milk"
            )

        # both rejection conditions false
        updated = self.catalogue.update_product(
            self.barcode, name = "Fresh Milk"
        )

        self.assertEqual(updated.name, "Fresh Milk")

    def test_deactivation_conditions(self):
        # original active, updated active, reserved stock, accepted
        cases = [
            (True, False, 1, False),
            (True, False, 0, True),
            (True, True, 1, True),
            (False, False, 0, True),
            (False, True, 0, True)
        ]

        for active, new_active, reserved, accepted in cases:
            with self.subTest(
                active = active, new_active = new_active,
                reserved = reserved
            ):
                self.prepare(active = active, reserved = reserved)

                original = self.catalogue.get_product(self.barcode)

                if accepted:
                    updated = self.catalogue.update_product(
                        self.barcode,
                        active = new_active,
                        name = "Fresh Milk"
                    )

                    self.assertEqual(updated.active, new_active)
                    self.assertEqual(updated.reserved_stock, reserved)
                else:
                    with self.assertRaisesRegex(ValueError, "stock is reserved"):
                        self.catalogue.update_product(
                            self.barcode, active = new_active
                        )

                    self.assertEqual(
                        self.catalogue.get_product(self.barcode), original
                    )

    def test_barcode_change_conditions(self):
        # unchanged barcode while stock is reserved
        self.prepare(reserved = 1)

        updated = self.catalogue.update_product(
            self.barcode, name = "Fresh Milk"
        )

        self.assertEqual(updated.barcode, self.barcode)

        # unique new barcode with reserved stock
        with self.assertRaisesRegex(ValueError, "stock is reserved"):
            self.catalogue.update_product(
                self.barcode, barcode = "1234567890125"
            )

        # duplicate barcode without reserved stock
        self.prepare()

        with self.assertRaisesRegex(ValueError, "Barcode already registered"):
            self.catalogue.update_product(
                self.barcode, barcode = self.other_barcode
            )

        # unique barcode without reserved stock
        updated = self.catalogue.update_product(
            self.barcode, barcode = "1234567890125"
        )

        self.assertEqual(updated.barcode, "1234567890125")


if __name__ == "__main__":
    unittest.main()