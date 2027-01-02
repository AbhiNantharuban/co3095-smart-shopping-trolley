# INV-07 - Damaged Stock Processing and Write Offs
# Black-box testing - Random Testing
# Abhinajan (an414)

import random
import unittest
from datetime import date, timedelta

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager


class TestStockWriteOffRandom(unittest.TestCase):

    def test_rt01_random_write_offs(self):
        rng = random.Random(42)
        barcode = "1234567890123"

        for _ in range(100):
            stock = rng.randint(1, 100)
            reserved = rng.randint(0, stock)
            quantity = rng.randint(-5, 110)

            catalogue = ProductCatalogue()
            manager = StockManager(catalogue)

            catalogue.register_product(
                barcode, "Milk", "dairy",
                1.50, 100, True, True
            )

            manager.replenish_stock(
                barcode, stock, "Supplier", "DEL-001",
                "BATCH-001", date.today() + timedelta(days=7)
            )

            if reserved:
                manager.reserve_stock(barcode, "TROLLEY-01", reserved)

            with self.subTest(stock=stock, reserved=reserved,
                              quantity=quantity):

                if 0 < quantity <= stock - reserved:
                    manager.write_off_stock(
                        barcode, "BATCH-001", "DEL-001",
                        quantity, "damaged", "WO-001"
                    )
                    expected = stock - quantity
                else:
                    with self.assertRaises(ValueError):
                        manager.write_off_stock(
                            barcode, "BATCH-001", "DEL-001",
                            quantity, "damaged", "WO-001"
                        )
                    expected = stock

                product = catalogue.get_product(barcode)

                self.assertEqual(product.stock, expected)
                self.assertEqual(product.reserved_stock, reserved)


if __name__ == "__main__":
    unittest.main()