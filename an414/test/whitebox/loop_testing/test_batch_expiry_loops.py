# INV-05 - Batch Expiry Tracking and Stock Rotation
# White-box testing - Loop Testing
# Abhinajan (an414)

import unittest
from datetime import date, timedelta

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager
from source.inventory.stock_analysis import StockAnalysis


class TestBatchExpiryLoops(unittest.TestCase):

    def setUp(self):
        self.catalogue = ProductCatalogue()
        self.manager = StockManager(self.catalogue)
        self.analysis = StockAnalysis(self.catalogue)

        self.today = date.today()
        self.barcode = "1234567890123"

        self.catalogue.register_product(
            self.barcode, "Milk", "dairy",
            1.50, 100, True, True
        )

    def deliver(self, reference, days):
        self.manager.replenish_stock(
            self.barcode, 10, "Supplier",
            reference, reference,
            self.today + timedelta(days=days)
        )

    def test_lt01_zero_iterations(self):
        self.assertEqual(
            self.analysis.get_expiry_statuses(self.barcode), ()
        )

        self.assertEqual(
            self.analysis.get_rotation_batches(self.barcode), ()
        )

        self.assertEqual(
            self.analysis.get_affected_reservations(self.barcode), ()
        )

        self.assertEqual(
            self.analysis.get_expiry_report(self.barcode).total_stock,
            0
        )

    def test_lt02_single_iteration(self):
        self.deliver("DEL-001", 1)

        self.manager.reserve_stock(
            self.barcode, "TROLLEY-01", 2
        )

        later = self.today + timedelta(days=2)

        report = self.analysis.get_expiry_report(
            self.barcode, as_of=later
        )

        self.assertEqual(report.total_stock, 10)
        self.assertEqual(report.unusable_stock, 10)
        self.assertEqual(len(report.affected_reservations), 1)

    def test_lt03_multiple_iterations(self):
        self.deliver("DEL-001", 1)
        self.deliver("DEL-002", 2)
        self.deliver("DEL-003", 10)

        self.manager.reserve_stock(
            self.barcode, "TROLLEY-01", 12
        )

        self.manager.reserve_stock(
            self.barcode, "TROLLEY-02", 11
        )

        later = self.today + timedelta(days=3)

        report = self.analysis.get_expiry_report(
            self.barcode, as_of=later
        )

        self.assertEqual(report.total_stock, 30)
        self.assertEqual(report.usable_stock, 10)
        self.assertEqual(report.unusable_stock, 20)
        self.assertEqual(report.available_stock, 7)
        self.assertEqual(len(report.affected_reservations), 3)

        batches = self.analysis.get_rotation_batches(
            self.barcode, as_of=later
        )

        self.assertEqual(
            [batch.delivery_reference for batch in batches],
            ["DEL-003"]
        )


if __name__ == "__main__":
    unittest.main()