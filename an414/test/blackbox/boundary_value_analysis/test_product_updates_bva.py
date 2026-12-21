# INV-02 - Controlled Product Information Updates
# Black-box testing - Boundary Value Analysis
# Abhinajan (an414)

import unittest
from decimal import Decimal

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager


class TestProductUpdatesBVA(unittest.TestCase):

    def prepare(self):
        self.catalogue = ProductCatalogue()
        self.barcode = "1234567890123"

        self.catalogue.register_product(
            self.barcode, "Rice", "pantry", "2.00", 100, False, False
        )

        manager = StockManager(self.catalogue)

        manager.replenish_stock(
            self.barcode, 10, "Test Supplier", "DEL-001", "BATCH-001"
        )

    def assert_rejected(self, **changes):
        before = self.catalogue.get_product(self.barcode)

        with self.assertRaises(ValueError):
            self.catalogue.update_product(self.barcode, **changes)

        self.assertEqual(self.catalogue.get_product(self.barcode), before)
        self.assertEqual(len(self.catalogue.get_update_history()), 0)

    def test_capacity_boundaries(self):
        # existing stock is 10, test below, at and above the limit
        for capacity in [9, 10, 11]:
            with self.subTest(capacity = capacity):
                self.prepare()

                if capacity < 10:
                    self.assert_rejected(max_stock = capacity)
                else:
                    updated = self.catalogue.update_product(
                        self.barcode, max_stock = capacity
                    )

                    self.assertEqual(updated.max_stock, capacity)
                    self.assertEqual(updated.stock, 10)

    def test_price_boundaries(self):
        # values around the minimum positive price
        for price in ["-0.01", "0", "0.01"]:
            with self.subTest(price = price):
                self.prepare()

                if Decimal(price) <= 0:
                    self.assert_rejected(price = price)
                else:
                    updated = self.catalogue.update_product(
                        self.barcode, price = price
                    )

                    self.assertEqual(updated.price, Decimal(price))

    def test_barcode_length_boundaries(self):
        for length in [7, 8, 9, 11, 12, 13, 14, 15]:
            with self.subTest(length = length):
                self.prepare()

                barcode = "9" * length

                if length in [8, 12, 13, 14]:
                    updated = self.catalogue.update_product(
                        self.barcode, barcode = barcode
                    )

                    self.assertEqual(updated.barcode, barcode)
                else:
                    self.assert_rejected(barcode = barcode)

    def test_name_length_boundaries(self):
        for name in ["", "A", "AB"]:
            with self.subTest(name = name):
                self.prepare()

                if len(name) == 0:
                    self.assert_rejected(name = name)
                else:
                    updated = self.catalogue.update_product(
                        self.barcode, name = name
                    )

                    self.assertEqual(updated.name, name)


if __name__ == "__main__":
    unittest.main()