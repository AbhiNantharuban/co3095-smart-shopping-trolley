# INV-07 - Damaged Stock Processing and Write Offs
# White-box testing - Manual Symbolic Execution
# Abhinajan (an414)

import unittest
from datetime import date, timedelta

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager


class TestStockWriteOffSymbolic(unittest.TestCase):

    def test_se01_write_off_paths(self):

        paths = [
            (0, False),
            (21, False),
            (15, False),
            (14, True)
        ]

        for quantity, success in paths:
            with self.subTest(quantity=quantity):

                catalogue = ProductCatalogue()
                manager = StockManager(catalogue)
                barcode = "1234567890123"

                catalogue.register_product(
                    barcode, "Milk", "dairy",
                    1.50, 100, True, True
                )

                manager.replenish_stock(
                    barcode, 20, "Supplier", "DEL-001",
                    "BATCH-001", date.today() + timedelta(days=7)
                )

                manager.reserve_stock(barcode, "TROLLEY-01", 6)

                if success:
                    manager.write_off_stock(
                        barcode, "BATCH-001", "DEL-001",
                        quantity, "damaged", "WO-001"
                    )
                    expected = 20 - quantity
                else:
                    with self.assertRaises(ValueError):
                        manager.write_off_stock(
                            barcode, "BATCH-001", "DEL-001",
                            quantity, "damaged", "WO-001"
                        )
                    expected = 20

                self.assertEqual(
                    catalogue.get_product(barcode).stock, expected
                )


if __name__ == "__main__":
    unittest.main()