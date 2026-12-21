# INV-01 - Product Registration and Validation
# Black-box testing - Random Testing
# Abhinajan (an414)

import random
import unittest
from decimal import Decimal

from source.inventory.catalogue import ProductCatalogue


class TestProductRegistrationRandom(unittest.TestCase):

    def test_random_valid_products(self):
        rng = random.Random(3095)

        for i in range(200):
            catalogue = ProductCatalogue()

            length = rng.choice([8, 12, 13, 14])
            barcode = "".join(rng.choices("0123456789", k = length))
            price = Decimal(rng.randint(1, 10000)) / 100
            capacity = rng.randint(1, 500)

            perishable = rng.choice([True, False])
            expiry = perishable or rng.choice([True, False])

            category = rng.choice(["dairy", "bakery", "drinks", "pantry"])

            product = catalogue.register_product(
                barcode, "Product " + str(i), category,
                price, capacity, perishable, expiry
            )

            self.assertEqual(product.stock, 0)
            self.assertEqual(product.price, price)
            self.assertEqual(product.max_stock, capacity)
            self.assertEqual(len(catalogue), 1)

    def test_random_invalid_products(self):
        rng = random.Random(3096)

        for i in range(200):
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

            # randomly select a validation rule to violate
            invalid = rng.choice([
                {"barcode": "INVALID" + str(i)},
                {"name": ""},
                {"category": "unknown " + str(i)},
                {"price": -rng.randint(1, 100)},
                {"max_stock": -rng.randint(1, 100)},
                {"expiry_required": False}
            ])

            details.update(invalid)

            with self.assertRaises(ValueError):
                catalogue.register_product(**details)

            self.assertEqual(len(catalogue), 0)


if __name__ == "__main__":
    unittest.main()