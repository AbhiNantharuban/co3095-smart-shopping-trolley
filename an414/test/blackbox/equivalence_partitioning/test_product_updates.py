# INV-02 - Controlled Product Information Updates
# Black-box testing - Equivalence Partitioning
# Abhinajan (an414)

import unittest
from decimal import Decimal
from source.inventory.catalogue import ProductCatalogue


class TestProductUpdates(unittest.TestCase):

    def setUp(self):
        # create a catalogue containing an existing product
        self.catalogue = ProductCatalogue()
        self.barcode = "1234567890123"

        self.original = self.catalogue.register_product(
            self.barcode, "Milk", "dairy", 1.50, 100, True, True
        )

    def assert_rejected(self, **changes):
        # check that invalid updates do not change existing information
        before = self.catalogue.get_product(self.barcode)
        history = self.catalogue.get_update_history()
        count = len(self.catalogue)

        with self.assertRaises(ValueError):
            self.catalogue.update_product(self.barcode, **changes)

        self.assertEqual(
            self.catalogue.get_product(self.barcode), before
        )
        self.assertEqual(self.catalogue.get_update_history(), history)
        self.assertEqual(len(self.catalogue), count)

    def test_valid_update(self):
        # update multiple product fields
        updated = self.catalogue.update_product(
            self.barcode,
            name = "Fresh Milk",
            price = 2.00,
            category = "drinks"
        )

        self.assertEqual(updated.name, "Fresh Milk")
        self.assertEqual(updated.price, Decimal("2.00"))
        self.assertEqual(updated.category, "drinks")
        self.assertEqual(updated.stock, self.original.stock)

    def test_product_not_found(self):
        # reject updates to products that do not exist
        with self.assertRaises(ValueError):
            self.catalogue.update_product(
                "9999999999999", name = "Bread"
            )

        self.assertEqual(len(self.catalogue), 1)
        self.assertEqual(self.catalogue.get_update_history(), ())

    def test_empty_update(self):
        self.assert_rejected()

    def test_unchanged_information(self):
        self.assert_rejected(name = "Milk")

    def test_invalid_update_fields(self):
        # stock cannot be changed through product information updates
        self.assert_rejected(stock = 50)
        self.assert_rejected(reserved_stock = 10)
        self.assert_rejected(unknown_field = "invalid")

    def test_invalid_product_information(self):
        invalid_changes = [
            {"name": ""},
            {"price": -1},
            {"price": "invalid"},
            {"category": "invalid"},
            {"barcode": "ABC123"},
            {"max_stock": 0},
            {"active": "no"},
            {"expiry_required": False}
        ]

        for changes in invalid_changes:
            with self.subTest(changes = changes):
                self.assert_rejected(**changes)

    def test_duplicate_barcode(self):
        # register another product with a different barcode
        self.catalogue.register_product(
            "9876543210987", "Bread", "bakery", 1.20, 50, False, False
        )

        self.assert_rejected(barcode = "9876543210987")

    def test_valid_barcode_change(self):
        updated = self.catalogue.update_product(
            self.barcode,
            barcode = "9876543210987"
        )

        self.assertEqual(updated.barcode, "9876543210987")
        self.assertEqual(len(self.catalogue), 1)

        with self.assertRaises(KeyError):
            self.catalogue.get_product(self.barcode)

        self.assertEqual(
            self.catalogue.get_product("9876543210987"), updated
        )

    def test_valid_deactivation(self):
        updated = self.catalogue.update_product(
            self.barcode, active = False
        )

        self.assertFalse(updated.active)

    def test_update_history(self):
        # successful updates should record the previous and new details
        updated = self.catalogue.update_product(
            self.barcode, price = 2.50
        )

        history = self.catalogue.get_update_history()

        self.assertEqual(len(history), 1)
        self.assertEqual(history[0].before, self.original)
        self.assertEqual(history[0].after, updated)
        self.assertIsNotNone(history[0].updated_at)


if __name__ == "__main__":
    unittest.main()