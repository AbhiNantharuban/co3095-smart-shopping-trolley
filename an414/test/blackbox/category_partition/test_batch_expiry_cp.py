# INV-05 - Batch Expiry Tracking and Stock Rotation
# Black-box testing - Category Partitioning
# Abhinajan (an414)

import unittest
from dataclasses import replace
from datetime import date, timedelta

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager
from source.inventory.stock_analysis import StockAnalysis


class TestBatchExpiryCP(unittest.TestCase):

    def test_cp01_product_and_expiry_categories(self):
        today = date.today()
        barcode = "1234567890123"

        # perishable, expiry days, elapsed days, expected status
        cases = [
            (True, 7, 0, "VALID"),
            (True, 2, 0, "APPROACHING_EXPIRY"),
            (True, 2, 3, "EXPIRED"),
            (False, None, 0, "NON_PERISHABLE"),
            (False, 7, 0, "VALID"),
            (False, 2, 0, "APPROACHING_EXPIRY"),
            (False, 2, 3, "EXPIRED")
        ]

        for perishable, days, elapsed, expected in cases:
            with self.subTest(case=(perishable, days, elapsed)):
                catalogue = ProductCatalogue()
                manager = StockManager(catalogue)
                analysis = StockAnalysis(catalogue)

                catalogue.register_product(
                    barcode, "Product", "pantry",
                    2.50, 100, perishable, perishable
                )

                expiry = (
                    None if days is None
                    else today + timedelta(days=days)
                )

                manager.replenish_stock(
                    barcode, 10, "Supplier",
                    "DEL-001", "BATCH-001", expiry
                )

                result = analysis.get_expiry_statuses(
                    barcode,
                    as_of=today + timedelta(days=elapsed)
                )[0]

                self.assertEqual(result.status, expected)

    def test_cp02_stock_condition_categories(self):
        today = date.today()
        barcode = "1234567890123"

        # active, elapsed, reserved, damaged, usable, available
        cases = [
            (True, 0, 0, 0, 10, 10),
            (True, 0, 4, 2, 8, 4),
            (True, 8, 4, 2, 0, 0),
            (False, 0, 0, 2, 0, 0),
            (True, 0, 10, 0, 10, 0),
            (True, 0, 0, 10, 0, 0)
        ]

        for active, elapsed, reserved, damaged, usable, available in cases:
            with self.subTest(case=(active, elapsed, reserved, damaged)):
                catalogue = ProductCatalogue()
                manager = StockManager(catalogue)
                analysis = StockAnalysis(catalogue)

                catalogue.register_product(
                    barcode, "Milk", "dairy",
                    1.50, 100, True, True
                )

                manager.replenish_stock(
                    barcode, 10, "Supplier", "DEL-001",
                    "BATCH-001", today + timedelta(days=7)
                )

                if reserved:
                    manager.reserve_stock(
                        barcode, "TROLLEY-01", reserved
                    )

                catalogue._batches["DEL-001"] = replace(
                    catalogue._batches["DEL-001"],
                    damaged_quantity=damaged
                )

                if not active:
                    catalogue.update_product(barcode, active=False)

                report = analysis.get_expiry_report(
                    barcode,
                    as_of=today + timedelta(days=elapsed)
                )

                self.assertEqual(report.usable_stock, usable)
                self.assertEqual(report.available_stock, available)
                self.assertEqual(report.unusable_stock, 10 - usable)


if __name__ == "__main__":
    unittest.main()