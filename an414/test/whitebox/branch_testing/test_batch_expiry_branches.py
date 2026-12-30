# INV-05 - Batch Expiry Tracking and Stock Rotation
# White-box testing - Branch Testing
# Abhinajan (an414)

import unittest
from dataclasses import replace
from datetime import date, timedelta

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager
from source.inventory.stock_analysis import StockAnalysis


class TestBatchExpiryBranches(unittest.TestCase):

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
            self.barcode, 10, "Supplier", "DEL-001",
            "BATCH-001", self.today + timedelta(days=1)
        )

        self.batch = self.catalogue.get_batches(self.barcode)[0]

    def test_br01_classification_branches(self):
        for days, status in [
            (-1, "EXPIRED"),
            (1, "APPROACHING_EXPIRY"),
            (7, "VALID")
        ]:
            batch = replace(
                self.batch,
                expiry_date=self.today + timedelta(days=days)
            )

            self.assertEqual(
                self.analysis._classify_batch(
                    self.product, batch, self.today, 3
                ).status,
                status
            )

        missing = replace(self.batch, expiry_date=None)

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

        with self.assertRaises(ValueError):
            self.analysis._classify_batch(
                self.product,
                replace(self.batch, expiry_date="invalid"),
                self.today, 3
            )

    def test_br02_validation_branches(self):
        for warning in [-1, "3"]:
            with self.assertRaises(ValueError):
                self.analysis.get_expiry_statuses(
                    self.barcode, warning_days=warning
                )

        with self.assertRaises(ValueError):
            self.analysis.get_expiry_statuses(
                self.barcode, as_of="invalid"
            )

        for identifier in [None, "BATCH@", "UNKNOWN"]:
            with self.assertRaises(ValueError):
                self.analysis.get_batch_expiry(
                    self.barcode, identifier
                )

        self.assertTrue(
            self.analysis.get_batch_expiry(
                self.barcode, "BATCH-001"
            )
        )

    def test_br03_rotation_and_reservation_branches(self):
        self.manager.replenish_stock(
            self.barcode, 10, "Supplier", "DEL-002",
            "BATCH-002", self.today + timedelta(days=7)
        )

        self.manager.reserve_stock(
            self.barcode, "TROLLEY-01", 12
        )

        self.assertEqual(
            self.analysis.get_affected_reservations(self.barcode),
            ()
        )

        later = self.today + timedelta(days=2)

        report = self.analysis.get_expiry_report(
            self.barcode, as_of=later
        )

        self.assertEqual(len(report.affected_reservations), 1)
        self.assertEqual(len(self.analysis.get_rotation_batches(
            self.barcode, as_of=later
        )), 1)

        # defensive branch for an absent allocation reference
        self.assertEqual(
            self.analysis._affected_reservations(self.barcode, {}),
            ()
        )

    def test_br04_inactive_branch(self):
        self.catalogue.update_product(self.barcode, active=False)

        self.assertEqual(
            self.analysis.get_rotation_batches(self.barcode), ()
        )

        self.assertEqual(
            self.analysis.get_expiry_report(self.barcode).usable_stock,
            0
        )


if __name__ == "__main__":
    unittest.main()