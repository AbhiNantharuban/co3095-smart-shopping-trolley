# INV-07 - Damaged Stock Processing and Write Offs
# White-box testing - Manual Concolic Testing
# Abhinajan (an414)

import unittest
from datetime import date, timedelta

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager


class TestStockWriteOffConcolic(unittest.TestCase):

    def test_cc01_quantity_paths(self):
        stock = 20
        reserved = 6
        available = stock - reserved

        paths = [
            (5, True, "Valid starting path"),
            (0, False, "Negate positive quantity"),
            (stock + 1, False, "Negate physical stock limit"),
            (available + 1, False, "Negate unreserved stock limit")
        ]

        for quantity, success, path in paths:
            with self.subTest(path=path):

                catalogue = ProductCatalogue()
                manager = StockManager(catalogue)
                barcode = "1234567890123"

                catalogue.register_product(
                    barcode, "Milk", "dairy",
                    1.50, 100, True, True
                )

                manager.replenish_stock(
                    barcode, stock, "Supplier", "DEL-001",
                    "BATCH-001", date.today() + timedelta(days=7)
                )

                manager.reserve_stock(
                    barcode, "TROLLEY-01", reserved
                )

                if success:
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

                self.assertEqual(
                    catalogue.get_product(barcode).stock, expected
                )

                print(f"q={quantity}: {path} - PASS")


if __name__ == "__main__":
    unittest.main()