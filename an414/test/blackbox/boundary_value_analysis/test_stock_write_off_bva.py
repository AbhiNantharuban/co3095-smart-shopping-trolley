# INV-07 - Damaged Stock Processing and Write Offs
# Black-box testing - Boundary Value Analysis
# Abhinajan (an414)

import unittest
from datetime import date, timedelta

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager


class TestStockWriteOffBVA(unittest.TestCase):

    def setUp(self):
        self.catalogue = ProductCatalogue()
        self.manager = StockManager(self.catalogue)
        self.barcode = "1234567890123"

        self.catalogue.register_product(
            self.barcode, "Milk", "dairy",
            1.50, 100, True, True
        )

        self.manager.replenish_stock(
            self.barcode, 20, "Supplier",
            "DEL-001", "BATCH-001",
            date.today() + timedelta(days=7)
        )

    def write_off(self, quantity):
        return self.manager.write_off_stock(
            self.barcode, "BATCH-001", "DEL-001",
            quantity, "damaged", "WO-001"
        )

    def test_bva01_quantity_boundaries(self):
        # minimum and maximum physical stock boundaries
        for quantity in [0, 1, 2, 19, 20, 21]:
            with self.subTest(quantity=quantity):
                self.setUp()

                if 1 <= quantity <= 20:
                    self.write_off(quantity)
                    self.assertEqual(
                        self.catalogue.get_product(self.barcode).stock,
                        20 - quantity
                    )
                else:
                    with self.assertRaises(ValueError):
                        self.write_off(quantity)

                    self.assertEqual(
                        self.catalogue.get_product(self.barcode).stock, 20
                    )

    def test_bva02_reserved_stock_boundaries(self):
        # 6 reserved units leave 14 available for write-off
        for quantity in [13, 14, 15]:
            with self.subTest(quantity=quantity):
                self.setUp()
                self.manager.reserve_stock(self.barcode, "TROLLEY-01", 6)

                if quantity <= 14:
                    self.write_off(quantity)
                    self.assertEqual(
                        self.catalogue.get_product(self.barcode).stock,
                        20 - quantity
                    )
                else:
                    with self.assertRaises(ValueError):
                        self.write_off(quantity)

                    self.assertEqual(
                        self.catalogue.get_product(self.barcode).stock, 20
                    )

                self.assertEqual(
                    self.catalogue.get_product(self.barcode).reserved_stock, 6
                )


if __name__ == "__main__":
    unittest.main()