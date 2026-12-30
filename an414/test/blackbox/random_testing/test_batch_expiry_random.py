# INV-05 - Batch Expiry Tracking and Stock Rotation
# Black-box testing - Random Testing
# Abhinajan (an414)

import random
import unittest
from dataclasses import replace
from datetime import date, timedelta

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager
from source.inventory.stock_analysis import StockAnalysis


class TestBatchExpiryRandom(unittest.TestCase):

    def test_rt01_random_stock_reports(self):
        rng = random.Random(42)
        today = date.today()
        barcode = "1234567890123"

        for case in range(100):
            quantity = rng.randint(1, 100)
            reserved = rng.randint(0, quantity)
            damaged = rng.randint(0, quantity - reserved)
            expiry_days = rng.randint(0, 14)
            elapsed = rng.randint(0, 14)

            with self.subTest(case=case):
                catalogue = ProductCatalogue()
                manager = StockManager(catalogue)
                analysis = StockAnalysis(catalogue)

                catalogue.register_product(
                    barcode, "Milk", "dairy",
                    1.50, 100, True, True
                )

                manager.replenish_stock(
                    barcode, quantity, "Supplier",
                    "DEL-001", "BATCH-001",
                    today + timedelta(days=expiry_days)
                )

                if reserved:
                    manager.reserve_stock(
                        barcode, "TROLLEY-01", reserved
                    )

                catalogue._batches["DEL-001"] = replace(
                    catalogue._batches["DEL-001"],
                    damaged_quantity=damaged
                )

                report = analysis.get_expiry_report(
                    barcode,
                    as_of=today + timedelta(days=elapsed)
                )

                expected_usable = (
                    0 if elapsed > expiry_days
                    else quantity - damaged
                )

                expected_available = max(
                    0, expected_usable - reserved
                )

                self.assertEqual(report.total_stock, quantity)
                self.assertEqual(report.usable_stock, expected_usable)
                self.assertEqual(report.available_stock, expected_available)

                self.assertEqual(
                    report.usable_stock + report.unusable_stock,
                    quantity
                )


if __name__ == "__main__":
    unittest.main()