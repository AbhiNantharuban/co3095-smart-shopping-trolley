# INV-06 - Intelligent Stock Availability Classification
# White-box testing - Loop Testing
# Abhinajan (an414)

import unittest
from dataclasses import replace
from datetime import date, timedelta

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager
from source.inventory.stock_analysis import StockAnalysis


class TestStockClassificationLoops(unittest.TestCase):

    def setUp(self):
        self.catalogue = ProductCatalogue()
        self.manager = StockManager(self.catalogue)
        self.analysis = StockAnalysis(self.catalogue)

        self.barcode = "1234567890123"
        self.today = date.today()

        self.catalogue.register_product(
            self.barcode, "Milk", "dairy",
            1.50, 100, True, True
        )

    def deliver(self, reference, quantity, days):
        self.manager.replenish_stock(
            self.barcode, quantity, "Supplier",
            reference, reference,
            self.today + timedelta(days=days)
        )

    def test_lt01_zero_batches(self):
        report = self.analysis.get_stock_availability(self.barcode)

        self.assertEqual(report.available_stock, 0)
        self.assertEqual(report.current_status, "OUT_OF_STOCK")

    def test_lt02_single_batch(self):
        self.deliver("DEL-001", 10, 7)

        self.manager.reserve_stock(
            self.barcode, "TROLLEY-01", 3
        )

        report = self.analysis.get_stock_availability(self.barcode)

        self.assertEqual(report.available_stock, 7)
        self.assertEqual(report.current_status, "CRITICALLY_LOW")

    def test_lt03_multiple_batches(self):
        self.deliver("DEL-001", 10, 1)
        self.deliver("DEL-002", 20, 7)
        self.deliver("DEL-003", 30, 10)

        self.manager.reserve_stock(
            self.barcode, "TROLLEY-01", 15
        )

        self.catalogue._batches["DEL-003"] = replace(
            self.catalogue._batches["DEL-003"],
            damaged_quantity=4
        )

        report = self.analysis.get_stock_availability(
            self.barcode,
            expected_demand=20,
            as_of=self.today + timedelta(days=2)
        )

        self.assertEqual(report.physical_stock, 60)
        self.assertEqual(report.available_stock, 41)
        self.assertEqual(report.current_status, "SUFFICIENT")
        self.assertEqual(report.projected_available_stock, 21)
        self.assertEqual(
            report.projected_status, "BELOW_REORDER_THRESHOLD"
        )

    def test_lt04_invalid_later_batch(self):
        self.deliver("DEL-001", 10, 7)
        self.deliver("DEL-002", 10, 7)

        self.catalogue._batches["DEL-002"] = replace(
            self.catalogue._batches["DEL-002"],
            quantity=-1
        )

        with self.assertRaisesRegex(
            ValueError, "Invalid batch stock information"
        ):
            self.analysis.get_stock_availability(self.barcode)


if __name__ == "__main__":
    unittest.main()