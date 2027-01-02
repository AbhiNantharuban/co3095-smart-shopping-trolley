# INV-07 - Damaged Stock Processing and Write Offs
# White-box testing - Loop Testing
# Abhinajan (an414)

import unittest
from datetime import date, timedelta

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager


class TestStockWriteOffLoops(unittest.TestCase):

    def test_lt01_batch_search_iterations(self):
        barcode = "1234567890123"

        for count in [0, 1, 2, 5]:
            with self.subTest(count=count):
                catalogue = ProductCatalogue()
                manager = StockManager(catalogue)

                catalogue.register_product(
                    barcode, "Milk", "dairy",
                    1.50, 100, True, True
                )

                for i in range(count):
                    manager.replenish_stock(
                        barcode, 10, "Supplier",
                        f"DEL-{i}", f"BATCH-{i}",
                        date.today() + timedelta(days=7)
                    )

                if count == 0:
                    with self.assertRaises(ValueError):
                        manager.write_off_stock(
                            barcode, "BATCH-0", "DEL-0",
                            1, "damaged", "WO-001"
                        )
                else:
                    manager.write_off_stock(
                        barcode, f"BATCH-{count - 1}",
                        f"DEL-{count - 1}",
                        1, "damaged", "WO-001"
                    )

                    self.assertEqual(
                        catalogue.get_product(barcode).stock,
                        count * 10 - 1
                    )

                    self.assertEqual(
                        catalogue.get_batches(barcode)[-1].quantity, 9
                    )


if __name__ == "__main__":
    unittest.main()