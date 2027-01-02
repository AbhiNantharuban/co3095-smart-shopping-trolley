# INV-08 - Inventory Discrepancy Reconciliation
# Black-box testing - Random Testing
# Abhinajan (an414)

import random
import unittest
from datetime import date, timedelta

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager


class TestStockReconciliationRandom(unittest.TestCase):

    def test_rt01_random_reconciliation(self):
        rng = random.Random(42)
        barcode = "1234567890123"

        for _ in range(100):
            stock = rng.randint(1, 100)
            reserved = rng.randint(0, stock)
            count = rng.randint(-5, 110)
            approved = rng.choice([True, False])
            threshold = rng.randint(0, 10)

            catalogue = ProductCatalogue()
            manager = StockManager(catalogue)

            catalogue.register_product(
                barcode, "Milk", "dairy", 1.50, 100, True, True
            )

            manager.replenish_stock(
                barcode, stock, "Supplier", "DEL-001",
                "BATCH-001", date.today() + timedelta(days=7)
            )

            if reserved:
                manager.reserve_stock(barcode, "TROLLEY-01", reserved)

            with self.subTest(stock=stock, count=count,
                              reserved=reserved, approved=approved,
                              threshold=threshold):

                valid = (
                    reserved <= count <= 100
                    and (approved or abs(count - stock) <= threshold)
                )

                if valid:
                    manager.reconcile_stock(
                        barcode, "BATCH-001", "DEL-001",
                        count, threshold, approved
                    )
                    expected = count
                else:
                    with self.assertRaises(ValueError):
                        manager.reconcile_stock(
                            barcode, "BATCH-001", "DEL-001",
                            count, threshold, approved
                        )
                    expected = stock

                product = catalogue.get_product(barcode)

                self.assertEqual(product.stock, expected)
                self.assertEqual(product.reserved_stock, reserved)


if __name__ == "__main__":
    unittest.main()