# INV-02 - Controlled Product Information Updates
# Black-box testing - Random Testing
# Abhinajan (an414)

import random
import unittest
from decimal import Decimal

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager


class TestProductUpdatesRandom(unittest.TestCase):

    def setUp(self):
        self.catalogue = ProductCatalogue()
        self.barcode = "1234567890123"

        self.catalogue.register_product(
            self.barcode, "Rice", "pantry", "2.00", 100, False, False
        )

        manager = StockManager(self.catalogue)

        manager.replenish_stock(
            self.barcode, 10, "Test Supplier", "DEL-001", "BATCH-001"
        )

    def test_random_valid_updates(self):
        rng = random.Random(3095)

        for i in range(200):
            before = self.catalogue.get_product(self.barcode)

            price = Decimal(rng.randint(1, 10000)) / 100
            capacity = rng.randint(10, 500)
            name = "Product " + str(i)

            updated = self.catalogue.update_product(
                self.barcode,
                name = name,
                price = price,
                max_stock = capacity
            )

            self.assertEqual(updated.name, name)
            self.assertEqual(updated.price, price)
            self.assertEqual(updated.max_stock, capacity)
            self.assertEqual(updated.stock, 10)

            record = self.catalogue.get_update_history()[-1]

            self.assertEqual(record.before, before)
            self.assertEqual(record.after, updated)

        self.assertEqual(len(self.catalogue.get_update_history()), 200)

    def test_random_invalid_updates(self):
        rng = random.Random(3096)

        for i in range(200):
            before = self.catalogue.get_product(self.barcode)
            history = self.catalogue.get_update_history()

            invalid = rng.choice([
                {"name": ""},
                {"price": -rng.randint(1, 100)},
                {"max_stock": rng.randint(1, 9)},
                {"category": "unknown " + str(i)},
                {"barcode": "invalid" + str(i)},
                {"stock": rng.randint(1, 100)}
            ])

            with self.assertRaises(ValueError):
                self.catalogue.update_product(self.barcode, **invalid)

            self.assertEqual(
                self.catalogue.get_product(self.barcode), before
            )
            self.assertEqual(self.catalogue.get_update_history(), history)


if __name__ == "__main__":
    unittest.main()