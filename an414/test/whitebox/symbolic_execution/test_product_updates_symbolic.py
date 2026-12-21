# INV-02 - Controlled Product Information Updates
# White-box testing - Symbolic Execution
# Abhinajan (an414)

import unittest
from dataclasses import replace

from source.inventory.catalogue import ProductCatalogue


class TestProductUpdatesSymbolic(unittest.TestCase):

    def setUp(self):
        self.catalogue = ProductCatalogue()
        self.barcode = "1234567890123"
        self.other_barcode = "1234567890124"

        product = self.catalogue.register_product(
            self.barcode, "Milk", "dairy", "1.50", 100, True, True
        )

        self.catalogue.register_product(
            self.other_barcode, "Rice", "pantry", "2.00", 50, False, False
        )

        # establish a controlled stock state for white-box testing
        self.catalogue._products[self.barcode] = replace(
            product, stock = 10
        )

    def test_rejected_paths(self):
        # inputs derived from rejected update path conditions
        cases = [
            ("SE01", None, {}, "Product not found"),
            ("SE02", "9999999999999", {}, "Product not found"),
            ("SE03", self.barcode, {}, "No product updates provided"),
            ("SE04", self.barcode, {"stock": 20}, "Invalid product update field"),
            ("SE05", self.barcode, {"name": ""}, "Product name cannot be empty"),
            ("SE06", self.barcode, {"category": "unknown"}, "Invalid product category"),
            ("SE07", self.barcode, {"price": 0}, "Price must be positive and finite"),
            ("SE08", self.barcode, {"max_stock": 9}, "Capacity cannot be below existing stock"),
            ("SE09", self.barcode, {"active": "yes"}, "Invalid active status"),
            ("SE10", self.barcode, {"barcode": self.other_barcode}, "Barcode already registered"),
            ("SE11", self.barcode, {"name": "Milk"}, "No product information changed")
        ]

        original = self.catalogue.get_product(self.barcode)

        for path, barcode, changes, message in cases:
            with self.subTest(path = path):
                with self.assertRaisesRegex(ValueError, message):
                    self.catalogue.update_product(barcode, **changes)

                self.assertEqual(
                    self.catalogue.get_product(self.barcode), original
                )
                self.assertEqual(len(self.catalogue), 2)
                self.assertEqual(len(self.catalogue.get_update_history()), 0)

    def test_reserved_stock_paths(self):
        # reservation functionality is represented by a controlled fixture
        original = self.catalogue.get_product(self.barcode)

        reserved = replace(original, reserved_stock = 3)

        self.catalogue._products[self.barcode] = reserved

        # SE12 - barcode changes are blocked while stock is reserved
        with self.assertRaisesRegex(ValueError, "stock is reserved"):
            self.catalogue.update_product(
                self.barcode, barcode = "1234567890125"
            )

        # SE13 - deactivation is blocked while stock is reserved
        with self.assertRaisesRegex(ValueError, "stock is reserved"):
            self.catalogue.update_product(self.barcode, active = False)

        self.assertEqual(self.catalogue.get_product(self.barcode), reserved)
        self.assertEqual(len(self.catalogue.get_update_history()), 0)

        # SE14 - ordinary updates remain permitted
        updated = self.catalogue.update_product(self.barcode, name = "Fresh Milk")

        self.assertEqual(updated.name, "Fresh Milk")
        self.assertEqual(updated.stock, 10)
        self.assertEqual(updated.reserved_stock, 3)

    def test_se15_valid_barcode_change(self):
        new_barcode = "1234567890125"

        updated = self.catalogue.update_product(
            self.barcode, barcode = new_barcode
        )

        self.assertEqual(updated.barcode, new_barcode)
        self.assertEqual(len(self.catalogue), 2)

        with self.assertRaises(KeyError):
            self.catalogue.get_product(self.barcode)

    def test_se16_capacity_boundary(self):
        # M >= S, with existing stock S = 10
        updated = self.catalogue.update_product(
            self.barcode, max_stock = 10
        )

        self.assertEqual(updated.max_stock, updated.stock)

    def test_se17_valid_deactivation(self):
        original = self.catalogue.get_product(self.barcode)

        updated = self.catalogue.update_product(
            self.barcode, active = False
        )

        self.assertFalse(updated.active)

        record = self.catalogue.get_update_history()[-1]

        self.assertEqual(record.before, original)
        self.assertEqual(record.after, updated)


if __name__ == "__main__":
    unittest.main()