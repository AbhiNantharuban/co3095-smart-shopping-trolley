# INV-05 - Batch Expiry Tracking and Stock Rotation
# White-box testing - Statement Testing
# Abhinajan (an414)

import unittest
from dataclasses import replace
from datetime import date, timedelta

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager
from source.inventory.stock_analysis import StockAnalysis


class TestBatchExpiryStatements(unittest.TestCase):

    def setUp(self):
        self.catalogue = ProductCatalogue()
        self.manager = StockManager(self.catalogue)
        self.analysis = StockAnalysis(self.catalogue)

        self.today = date.today()
        self.barcode = "1234567890123"

        self.product = self.catalogue.register_product(
            self.barcode, "Milk", "dairy",
            1.50, 100, True, True
        )

        self.manager.replenish_stock(
            self.barcode, 10, "Supplier",
            "DEL-001", "BATCH-001",
            self.today + timedelta(days=1)
        )

    def test_st01_classification_statements(self):
        batch = self.catalogue.get_batches(self.barcode)[0]

        for days, status in [
            (-1, "EXPIRED"),
            (0, "APPROACHING_EXPIRY"),
            (7, "VALID")
        ]:
            result = self.analysis._classify_batch(
                self.product,
                replace(batch, expiry_date=self.today + timedelta(days=days)),
                self.today, 3
            )

            self.assertEqual(result.status, status)

        missing = replace(batch, expiry_date=None)

        self.assertEqual(
            self.analysis._classify_batch(
                self.product, missing, self.today, 3
            ).status,
            "MISSING_EXPIRY"
        )

        dry = replace(
            self.product, is_perishable=False, expiry_required=False
        )

        self.assertEqual(
            self.analysis._classify_batch(
                dry, missing, self.today, 3
            ).status,
            "NON_PERISHABLE"
        )

        # execute defensive invalid-date statement
        with self.assertRaisesRegex(ValueError, "Invalid expiry date"):
            self.analysis._classify_batch(
                self.product,
                replace(batch, expiry_date="invalid"),
                self.today, 3
            )

    def test_st02_validation_statements(self):
        with self.assertRaises(ValueError):
            self.analysis.get_expiry_statuses(
                self.barcode, warning_days=-1
            )

        with self.assertRaises(ValueError):
            self.analysis.get_expiry_statuses(
                self.barcode, as_of="invalid"
            )

        for batch_id in ["BATCH@", "UNKNOWN"]:
            with self.assertRaises(ValueError):
                self.analysis.get_batch_expiry(self.barcode, batch_id)

        self.assertEqual(
            len(self.analysis.get_batch_expiry(
                self.barcode, "BATCH-001"
            )),
            1
        )

    def test_st03_reporting_statements(self):
        self.manager.replenish_stock(
            self.barcode, 10, "Supplier",
            "DEL-002", "BATCH-002",
            self.today + timedelta(days=7)
        )

        self.manager.reserve_stock(
            self.barcode, "TROLLEY-01", 12
        )

        later = self.today + timedelta(days=2)

        report = self.analysis.get_expiry_report(
            self.barcode, as_of=later
        )

        self.assertEqual(report.unusable_stock, 10)
        self.assertEqual(report.available_stock, 8)
        self.assertEqual(len(report.affected_reservations), 1)

        self.assertEqual(
            len(self.analysis.get_rotation_batches(
                self.barcode, as_of=later
            )),
            1
        )

        self.assertEqual(
            len(self.analysis.get_affected_reservations(
                self.barcode, as_of=later
            )),
            1
        )

    def test_st04_inactive_product_statements(self):
        self.catalogue.update_product(self.barcode, active=False)

        report = self.analysis.get_expiry_report(self.barcode)

        self.assertEqual(report.available_stock, 0)
        self.assertIn("Product is inactive", report.warnings)


if __name__ == "__main__":
    unittest.main()