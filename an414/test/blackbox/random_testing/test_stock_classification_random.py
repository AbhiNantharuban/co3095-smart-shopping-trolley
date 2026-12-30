# INV-06 - Intelligent Stock Availability Classification
# Black-box testing - Random Testing
# Abhinajan (an414)

import random
import unittest
from dataclasses import replace

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager
from source.inventory.stock_analysis import StockAnalysis


class TestStockClassificationRandom(unittest.TestCase):

    def expected_status(self, quantity):
        if quantity == 0:
            return "OUT_OF_STOCK"
        if quantity <= 10:
            return "CRITICALLY_LOW"
        if quantity < 25:
            return "BELOW_REORDER_THRESHOLD"
        return "SUFFICIENT"

    def test_rt01_random_stock_forecasts(self):
        rng = random.Random(42)
        barcode = "1234567890123"

        for case in range(100):
            stock = rng.randint(0, 100)
            reserved = rng.randint(0, stock)
            damaged = rng.randint(0, stock - reserved)
            incoming = rng.randint(0, 100)
            demand = rng.randint(0, 150)

            with self.subTest(case=case):
                catalogue = ProductCatalogue()
                manager = StockManager(catalogue)
                analysis = StockAnalysis(catalogue)

                catalogue.register_product(
                    barcode, "Rice", "pantry",
                    2.50, 100, False, False
                )

                if stock:
                    manager.replenish_stock(
                        barcode, stock, "Supplier",
                        "DEL-001", "BATCH-001"
                    )

                    if reserved:
                        manager.reserve_stock(
                            barcode, "TROLLEY-01", reserved
                        )

                    catalogue._batches["DEL-001"] = replace(
                        catalogue._batches["DEL-001"],
                        damaged_quantity=damaged
                    )

                report = analysis.get_stock_availability(
                    barcode,
                    expected_incoming=incoming,
                    expected_demand=demand
                )

                available = stock - reserved - damaged
                forecast = available + incoming - demand

                self.assertEqual(report.available_stock, available)

                self.assertEqual(
                    report.projected_available_stock,
                    max(0, forecast)
                )

                self.assertEqual(
                    report.projected_shortfall,
                    max(0, -forecast)
                )

                self.assertEqual(
                    report.current_status,
                    self.expected_status(available)
                )

                self.assertEqual(
                    report.projected_status,
                    self.expected_status(max(0, forecast))
                )


if __name__ == "__main__":
    unittest.main()