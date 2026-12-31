"""Random tests for BPP-02.

User Story: BPP-02 - Basket Modification and Automatic Recalculation
Testing Technique: Black-box Random Testing
Author: Delix Chacko (dc459)
"""

import random
import unittest
from decimal import Decimal

from source.basket.basket import Basket

class TestBPP02RandomTesting(unittest.TestCase):
    """Verify basket modification behaviour using reproducible random inputs."""

    def setUp(self):
        self.random = random.Random(42)
        self.iterations = 100

        self.catalogue = {
            "1001": {
                "name": "Milk",
                "unit_price": "1.50",
                "stock": 10,
                "max_quantity": 5,
                "available": True
            },
            "1002": {
                "name": "Bread",
                "unit_price": "1.20",
                "stock": 5,
                "max_quantity": 10,
                "available": True
            }
        }

    def create_basket(self):
        basket = Basket(self.catalogue)
        basket.add_product("1001", 2)
        basket.add_product("1002", 2)
        return basket

    def test_rt01_random_valid_quantities(self):
        """RT-01: Accept randomly generated valid quantities."""

        for _ in range(self.iterations):
            quantity = self.random.randint(1, 5)

            with self.subTest(quantity=quantity):
                basket = self.create_basket()

                result = basket.update_quantity(
                    "1001", quantity
                )

                expected = (
                        Decimal("1.50") * quantity
                        + Decimal("2.40")
                )

                self.assertTrue(result["success"])
                self.assertEqual(
                    basket.get_items()["1001"]["quantity"],
                    quantity
                )
                self.assertEqual(
                    result["summary"]["subtotal"],
                    expected
                )

    def test_rt02_random_invalid_quantities(self):
        """RT-02: Reject randomly generated invalid quantities."""

        for _ in range(self.iterations):
            quantity = self.random.randint(-100, 0)

            with self.subTest(quantity=quantity):
                basket = self.create_basket()
                before = basket.get_items()

                result = basket.update_quantity("1001", quantity)

                self.assertFalse(result["success"])
                self.assertEqual(basket.get_items(), before)

    def test_rt03_random_insufficient_stock(self):
        """RT-03: Reject quantities exceeding available stock."""

        for _ in range(self.iterations):
            quantity = self.random.randint(6, 10)

            with self.subTest(quantity=quantity):
                basket = self.create_basket()
                before = basket.get_items()

                result = basket.update_quantity("1002", quantity)

                self.assertFalse(result["success"])
                self.assertEqual(
                    result["message"],
                    "Insufficient product stock."
                )
                self.assertEqual(basket.get_items(), before)

    def test_rt04_random_maximum_exceeded(self):
        """RT-04: Reject quantities exceeding maximum limits."""

        for _ in range(self.iterations):
            quantity = self.random.randint(6, 10)

            with self.subTest(quantity=quantity):
                basket = self.create_basket()
                before = basket.get_items()

                result = basket.update_quantity("1001", quantity)

                self.assertFalse(result["success"])
                self.assertEqual(
                    result["message"],
                    "Maximum quantity exceeded."
                )
                self.assertEqual(basket.get_items(), before)

    def test_rt05_random_single_removal(self):
        """RT-05: Remove randomly selected products."""

        for _ in range(self.iterations):
            barcode = self.random.choice(["1001", "1002"])

            with self.subTest(barcode=barcode):
                basket = self.create_basket()

                result = basket.remove_product(barcode)

                
                expected_subtotal = (
                    Decimal("2.40") if barcode == "1001" else Decimal("3.00")
                )

                self.assertTrue(result["success"])
                self.assertNotIn(barcode, basket.get_items())
                self.assertEqual(
                    result["summary"]["subtotal"],
                    expected_subtotal
                )

    def test_rt06_random_multiple_removal(self):
        """RT-06: Remove randomly selected groups of products."""

        for _ in range(self.iterations):
            barcodes = self.random.sample(
                ["1001", "1002"],
                self.random.randint(1, 2)
            )

            with self.subTest(barcodes=barcodes):
                basket = self.create_basket()

                result = basket.remove_products(barcodes)

                expected_subtotal = Decimal("0.00")
                if "1001" not in barcodes:
                    expected_subtotal += Decimal("3.00")
                if "1002" not in barcodes:
                    expected_subtotal += Decimal("2.40")

                self.assertTrue(result["success"])
                for barcode in barcodes:
                    self.assertNotIn(barcode, basket.get_items())
                self.assertEqual(
                    result["summary"]["subtotal"],
                    expected_subtotal
                )

    def test_rt07_random_unknown_barcodes(self):
        """RT-07: Reject randomly generated unknown barcodes."""

        for _ in range(self.iterations):
            barcode = str(self.random.randint(2000, 9999))

            with self.subTest(barcode=barcode):
                basket = self.create_basket()
                before = basket.get_items()

                result = basket.update_quantity(barcode, 2)

                self.assertFalse(result["success"])
                self.assertEqual(
                    result["message"],
                    "Product is not in the basket."
                )
                self.assertEqual(basket.get_items(), before)

    def test_rt08_random_subtotal_recalculation(self):
        """RT-08: Verify random basket subtotal recalculation."""

        for _ in range(self.iterations):
            milk_quantity = self.random.randint(1, 5)
            bread_quantity = self.random.randint(1, 5)

            with self.subTest(
                    milk=milk_quantity,
                    bread=bread_quantity
            ):
                basket = self.create_basket()

                milk_result = basket.update_quantity(
                    "1001", milk_quantity
                )

                bread_result = basket.update_quantity(
                    "1002", bread_quantity
                )

                self.assertTrue(milk_result["success"])
                self.assertTrue(bread_result["success"])

                expected_subtotal = (
                        Decimal("1.50") * milk_quantity
                        + Decimal("1.20") * bread_quantity
                )

                expected_quantity = milk_quantity + bread_quantity

                self.assertEqual(
                    bread_result["summary"]["subtotal"],
                    expected_subtotal
                )
                self.assertEqual(
                    bread_result["summary"]["total_quantity"],
                    expected_quantity
                )

if __name__ == "__main__":
    unittest.main()
