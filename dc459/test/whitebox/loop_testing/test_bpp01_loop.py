"""Loop testing for BPP-01.

User Story: Basket Management and Product Scanning
Testing Technique: White-box Loop Testing
Author: Delix Chacko (dc459)
"""

import unittest

from source.basket.basket import Basket

class TestBPP01LoopTesting(unittest.TestCase):
    """Verify basket iteration and data protection."""

    def setUp(self):
        """Prepare five valid products before each test."""

        self.catalogue = {}

        for index in range(5):
            barcode = str(5001234567890 + index)

            self.catalogue[barcode] = {
                "name": f"Product {index + 1}",
                "unit_price": "1.50",
                "stock": 20,
                "max_quantity": 5,
                "available": True
            }

        self.barcodes = list(self.catalogue.keys())
        self.basket = Basket(self.catalogue)

    def add_product(self, count):
        """Add the specified number of different products."""

        for barcode in self.barcodes[:count]:
            result = self.basket.add_product(barcode)
            self.assertTrue(result["success"])

    def test_lt01_zero_iteration(self):
        """LT-01: Empty basket requires zero iterations."""

        items = self.basket.get_items()

        self.assertEqual(items,{})
        self.assertEqual(len(items), 0)

    def test_lt02_single_iteration(self):
        """LT-02: One product requires one iteration."""

        self.add_product(1)

        items = self.basket.get_items()

        self.assertEqual(len(items),1)
        self.assertIn(self.barcodes[0], items)
        self.assertEqual(items[self.barcodes[0]]["quantity"], 1)

    def test_lt03_two_iteration(self):
        """LT-03: Two products requires two iterations."""

        self.add_product(2)

        items = self.basket.get_items()

        self.assertEqual(len(items),2)
        self.assertEqual(set(items.keys()), set(self.barcodes[:2]))

    def test_lt04_multiple_iteration(self):
        """LT-04: Multiple products are retrieved correctly."""

        self.add_product(5)

        items = self.basket.get_items()

        self.assertEqual(len(items),5)
        self.assertEqual(set(items.keys()), set(self.barcodes))

        for barcode in self.barcodes:
            self.assertEqual(items[barcode]["quantity"], 1)
            self.assertEqual(items[barcode]["name"], self.catalogue[barcode]["name"])

    def test_lt05_repeated_product_scans(self):
        """LT-05: Repeated scans retain one basket entry."""

        barcode = self.barcodes[0]

        for _ in range(5):
            result = self.basket.add_product(barcode)
            self.assertTrue(result["success"])

        items = self.basket.get_items()

        self.assertEqual(len(items),1)
        self.assertEqual(items[barcode]["quantity"], 5)

    def test_lt06_multiple_item_data_protection(self):
        """LT-06: Retrieved items cannot modify internal data."""

        self.add_product(5)

        original = self.basket.get_items()
        retrieved = self.basket.get_items()

        for barcode in retrieved:
            retrieved[barcode]["quantity"] = 999

        retrieved.clear()

        self.assertEqual(self.basket.get_items(), original)

if __name__ == "__main__":
    unittest.main()


