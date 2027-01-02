# INV-07 - Damaged Stock Processing and Write Offs
# Black-box testing - Category Partitioning
# Abhinajan (an414)

import unittest
from datetime import date, timedelta

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager


class TestStockWriteOffCP(unittest.TestCase):

    def test_cp01_stock_and_reason_categories(self):

        # quantity, reserved stock, reason, expected success
        cases = [
            (5, 0, "damaged", True),
            (5, 5, "expired", True),
            (5, 5, "spoiled", True),
            (5, 0, "contaminated", True),
            (5, 0, "unsellable", True),
            (5, 0, "unknown", False),
            (0, 0, "damaged", False),
            (21, 0, "damaged", False),
            (16, 5, "damaged", False)
        ]

        for quantity, reserved, reason, success in cases:
            with self.subTest(quantity=quantity, reserved=reserved,
                              reason=reason):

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

                if reserved:
                    manager.reserve_stock(barcode, "TROLLEY-01", reserved)

                if success:
                    manager.write_off_stock(
                        barcode, "BATCH-001", "DEL-001",
                        quantity, reason, "WO-001"
                    )
                    expected_stock = 20 - quantity
                else:
                    with self.assertRaises(ValueError):
                        manager.write_off_stock(
                            barcode, "BATCH-001", "DEL-001",
                            quantity, reason, "WO-001"
                        )
                    expected_stock = 20

                self.assertEqual(
                    catalogue.get_product(barcode).stock, expected_stock
                )


if __name__ == "__main__":
    unittest.main()