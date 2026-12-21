# INV-02 - Controlled Product Information Updates
# White-box testing - Branch Testing
# Abhinajan (an414)

import unittest
from dataclasses import replace
from source.inventory.catalogue import ProductCatalogue


class TestProductUpdateBranches(unittest.TestCase):

    def setUp(self):
        self.catalogue = ProductCatalogue()
        self.barcode = "1234567890123"

        product = self.catalogue.register_product(
            self.barcode, "Milk", "dairy", 1.50, 100, True, True
        )

        # simulate a product with 20 units in stock and 5 reserved
        self.catalogue._products[self.barcode] = replace(
            product,
            stock = 20,
            reserved_stock = 5
        )

    def assert_rejected(self, message, **changes):
        # check that rejected updates preserve existing information
        before = self.catalogue.get_product(self.barcode)

        with self.assertRaisesRegex(ValueError, message):
            self.catalogue.update_product(self.barcode, **changes)

        self.assertEqual(
            self.catalogue.get_product(self.barcode), before
        )
        self.assertEqual(len(self.catalogue.get_update_history()), 0)

    def test_capacity_below_stock(self):
        # capacity is below current stock - reject
        self.assert_rejected(
            "Capacity cannot be below existing stock",
            max_stock = 19
        )

    def test_capacity_equal_to_stock(self):
        # capacity is equal to current stock - accept
        updated = self.catalogue.update_product(
            self.barcode, max_stock = 20
        )

        self.assertEqual(updated.max_stock, 20)
        self.assertEqual(updated.stock, 20)

    def test_capacity_above_stock(self):
        # capacity is above current stock - accept
        updated = self.catalogue.update_product(
            self.barcode, max_stock = 21
        )

        self.assertEqual(updated.max_stock, 21)
        self.assertEqual(updated.stock, 20)

    def test_barcode_change_with_reserved_stock(self):
        # reserved stock prevents barcode changes
        self.assert_rejected(
            "Cannot change barcode while stock is reserved",
            barcode = "9876543210987"
        )

    def test_deactivation_with_reserved_stock(self):
        # reserved stock prevents product deactivation
        self.assert_rejected(
            "Cannot deactivate product while stock is reserved",
            active = False
        )

    def test_valid_update_with_reserved_stock(self):
        # normal product information can still be changed
        updated = self.catalogue.update_product(
            self.barcode, name = "Fresh Milk"
        )

        self.assertEqual(updated.name, "Fresh Milk")
        self.assertEqual(updated.stock, 20)
        self.assertEqual(updated.reserved_stock, 5)

    def test_barcode_change_without_reserved_stock(self):
        # simulate a product with no reserved stock
        product = self.catalogue.get_product(self.barcode)

        self.catalogue._products[self.barcode] = replace(
            product, reserved_stock = 0
        )

        updated = self.catalogue.update_product(
            self.barcode, barcode = "9876543210987"
        )

        self.assertEqual(updated.barcode, "9876543210987")
        self.assertEqual(updated.stock, 20)

    def test_deactivation_without_reserved_stock(self):
        product = self.catalogue.get_product(self.barcode)

        self.catalogue._products[self.barcode] = replace(
            product, reserved_stock = 0
        )

        updated = self.catalogue.update_product(
            self.barcode, active = False
        )

        self.assertFalse(updated.active)


if __name__ == "__main__":
    unittest.main()