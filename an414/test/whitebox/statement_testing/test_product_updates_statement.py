# INV-02 - Controlled Product Information Updates
# White-box testing - Statement Testing
# Abhinajan (an414)

import unittest
from dataclasses import replace

from source.inventory.catalogue import ProductCatalogue


class TestProductUpdatesStatement(unittest.TestCase):

    def prepare(self, reserved = 0):
        self.catalogue = ProductCatalogue()
        self.barcode = "1234567890123"

        product = self.catalogue.register_product(
            self.barcode, "Milk", "dairy", "1.50", 100, True, True
        )

        self.catalogue.register_product(
            "1234567890124", "Rice", "pantry", "2.00", 50, False, False
        )

        self.catalogue._products[self.barcode] = replace(
            product, stock = 10, reserved_stock = reserved
        )

    def test_rejected_update_statements(self):
        self.prepare()

        # execute the update rejection statements
        cases = [
            (None, {}),
            ("9999999999999", {}),
            (self.barcode, {}),
            (self.barcode, {"stock": 20}),
            (self.barcode, {"name": ""}),
            (self.barcode, {"active": "yes"}),
            (self.barcode, {"max_stock": 9}),
            (self.barcode, {"barcode": "1234567890124"}),
            (self.barcode, {"name": "Milk"})
        ]

        original = self.catalogue.get_product(self.barcode)

        for barcode, changes in cases:
            with self.subTest(changes = changes):
                with self.assertRaises(ValueError):
                    self.catalogue.update_product(barcode, **changes)

                self.assertEqual(
                    self.catalogue.get_product(self.barcode), original
                )
                self.assertEqual(len(self.catalogue.get_update_history()), 0)

    def test_reserved_stock_statements(self):
        self.prepare(reserved = 3)

        original = self.catalogue.get_product(self.barcode)

        # execute the reservation restriction statements
        with self.assertRaises(ValueError):
            self.catalogue.update_product(
                self.barcode, barcode = "1234567890125"
            )

        with self.assertRaises(ValueError):
            self.catalogue.update_product(self.barcode, active = False)

        self.assertEqual(self.catalogue.get_product(self.barcode), original)

    def test_successful_update_statements(self):
        self.prepare()

        original = self.catalogue.get_product(self.barcode)

        updated = self.catalogue.update_product(
            self.barcode, name = "Fresh Milk"
        )

        self.assertEqual(updated.name, "Fresh Milk")

        # execute barcode replacement and old entry deletion
        changed = self.catalogue.update_product(
            self.barcode, barcode = "1234567890125"
        )

        with self.assertRaises(KeyError):
            self.catalogue.get_product(self.barcode)

        inactive = self.catalogue.update_product(
            changed.barcode, active = False
        )

        self.assertFalse(inactive.active)

        history = self.catalogue.get_update_history()

        self.assertEqual(len(history), 3)
        self.assertEqual(history[0].before, original)
        self.assertEqual(history[-1].after, inactive)


if __name__ == "__main__":
    unittest.main()