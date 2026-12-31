
"""Random tests for BPP01.

User Story: Basket Management and Product Scanning
Testing Technique: Black-box Random Testing
Author: Delix Chacko (dc459)
"""

import random
import unittest

from source.basket.basket import Basket

class TestBPP01RandomTesting(unittest.TestCase):
    """Verify basket behaviour using reproducible random inputs."""

    def setUp(self):
        """Prepare product data and a seeded random generator."""

        self.random = random.Random(42)
        self.iterations = 100
        self.barcode = "5001234567890"

        self.catalogue = {
            self.barcode: {
                "name":"Milk",
                "unit_price": "1.50",
                "stock": 20,
                "max_quantity": 5,
                "available": True
            }
        }
        self.basket = Basket(self.catalogue)

    def assert_rejected(self, barcode, quantity, expected_message):
        """Verify rejection and preservation of basket data."""

        before = self.basket.get_items()

        result = self.basket.add_product(barcode, quantity)

        self.assertFalse(result["success"])
        self.assertEqual(result["message"], expected_message)
        self.assertIsNone(result["product"])
        self.assertEqual(self.basket.get_items(), before)

    def test_rt01_random_valid_quantities(self):
        """RT-01: Random valid quantities are accepted."""

        for _ in range(self.iterations):
            quantity = self.random.randint(1, 5)

            with self.subTest(quantity=quantity):
                self.basket = Basket(self.catalogue)

                result = self.basket.add_product(
                    self.barcode, quantity
                )

                self.assertTrue(result["success"])
                self.assertEqual(
                    result["product"]["quantity"], quantity
                )
                self.assertEqual(
                    self.basket.get_items()[self.barcode]["quantity"],
                    quantity
                )

    def test_rt02_random_negative_quantities(self):
        """RT-02: Random negative quantities are rejected."""

        for _ in range(self.iterations):
            quantity = self.random.randint(-1000, -1)

            with self.subTest(quantity=quantity):
                self.assert_rejected(
                    self.barcode, quantity,
                    "Quantity must be a positive integer."
                )

    def test_rt03_random_excessive_quantities(self):
        """RT-03: Quantities exceeding the maximum are rejected."""

        for _ in range(self.iterations):
            quantity = self.random.randint(6, 20)

            with self.subTest(quantity=quantity):
                self.assert_rejected(
                    self.barcode, quantity,
                    "Maximum quantity exceeded."
                )

    def test_rt04_random_unknown_barcodes(self):
        """RT-04: Random unrecognised barcodes are rejected."""

        for _ in range(self.iterations):
            barcode = str(
                self.random.randint(1000000000000, 4999999999999)
            )

            with self.subTest(barcode=barcode):
                self.assert_rejected(
                    barcode, 1,
                    "Product barcode not recognised."
                )

    def test_rt05_random_invalid_characters(self):
        """RT-05: Random alphabetical barcodes are rejected."""

        characters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

        for _ in range(self.iterations):
            length = self.random.randint(1, 20)

            barcode = "".join(
                self.random.choice(characters)
                for _ in range(length)
            )

            with self.subTest(barcode=barcode):
                self.assert_rejected(
                    barcode, 1,
                    "Barcode must contain only digits."
                )

    def test_rt06_random_repeated_scans(self):
        """RT-06: Random repeated scans enforce quantity limits."""

        for iteration in range(self.iterations):
            with self.subTest(iteration=iteration):
                self.basket = Basket(self.catalogue)
                expected_quantity = 0

                for _ in range(5):
                    quantity = self.random.randint(1, 5)

                    if expected_quantity + quantity <= 5:
                        result = self.basket.add_product(
                            self.barcode, quantity
                        )

                        expected_quantity += quantity

                        self.assertTrue(result["success"])
                        self.assertEqual(
                            result["product"]["quantity"],
                            expected_quantity
                        )
                    else:
                        self.assert_rejected(
                            self.barcode, quantity,
                            "Maximum quantity exceeded."
                        )

                    self.assertEqual(
                        self.basket.get_items()[self.barcode]["quantity"],
                        expected_quantity
                    )

    def test_rt07_random_invalid_scans_preserve_basket(self):
        """RT-07: Random invalid scans preserve existing products."""

        result = self.basket.add_product(self.barcode, 2)
        self.assertTrue(result["success"])

        original = self.basket.get_items()

        for _ in range(self.iterations):
            quantity = self.random.randint(-1000, 0)

            with self.subTest(quantity=quantity):
                self.assert_rejected(
                    self.barcode, quantity,
                    "Quantity must be a positive integer."
                )

                self.assertEqual(
                    self.basket.get_items(), original
                )

if __name__ == "__main__":
    unittest.main()
