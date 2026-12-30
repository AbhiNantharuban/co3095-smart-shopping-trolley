# INV-05 - Batch Expiry Tracking and Stock Rotation
# Black-box testing - Equivalence Partitioning
# Abhinajan (an414)

import unittest
from datetime import date, timedelta

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager
from source.inventory.stock_analysis import StockAnalysis


class TestBatchExpiryEP(unittest.TestCase):

    def setUp(self):
        self.catalogue = ProductCatalogue()
        self.manager = StockManager(self.catalogue)
        self.analysis = StockAnalysis(self.catalogue)

        self.today = date.today()
        self.barcode = "1234567890123"
        self.dry_barcode = "9876543210987"

        self.catalogue.register_product(
            self.barcode, "Milk", "dairy",
            1.50, 100, True, True
        )

        self.catalogue.register_product(
            self.dry_barcode, "Rice", "pantry",
            2.50, 100, False, False
        )

    def deliver(self, barcode, expiry, reference = "DEL-001"):
        return self.manager.replenish_stock(
            barcode, 10, "Supplier",
            reference, "BATCH-001", expiry
        )

    def test_ep01_expiry_classifications(self):
        self.deliver(
            self.barcode, self.today + timedelta(days = 7)
        )

        cases = [
            (0, "VALID", 7),
            (4, "APPROACHING_EXPIRY", 3),
            (7, "APPROACHING_EXPIRY", 0),
            (8, "EXPIRED", -1)
        ]

        for offset, status, days in cases:
            with self.subTest(status = status, days = days):
                result = self.analysis.get_batch_expiry(
                    self.barcode, "BATCH-001",
                    as_of = self.today + timedelta(days = offset)
                )[0]

                self.assertEqual(result.status, status)
                self.assertEqual(result.days_until_expiry, days)
                self.assertEqual(
                    result.warning is not None,
                    status != "VALID"
                )

    def test_ep02_non_perishable(self):
        self.deliver(self.dry_barcode, None)

        result = self.analysis.get_expiry_statuses(
            self.dry_barcode
        )[0]

        self.assertEqual(result.status, "NON_PERISHABLE")
        self.assertIsNone(result.days_until_expiry)
        self.assertIsNone(result.warning)

    def test_ep03_optional_expiry(self):
        self.deliver(
            self.dry_barcode, self.today + timedelta(days = 10)
        )

        result = self.analysis.get_expiry_statuses(
            self.dry_barcode
        )[0]

        self.assertEqual(result.status, "VALID")

    def test_ep04_missing_required_expiry(self):
        self.deliver(self.dry_barcode, None)

        self.catalogue.update_product(
            self.dry_barcode, expiry_required = True
        )

        result = self.analysis.get_expiry_statuses(
            self.dry_barcode
        )[0]

        self.assertEqual(result.status, "MISSING_EXPIRY")
        self.assertIsNotNone(result.warning)

    def test_ep05_invalid_product_identifiers(self):
        for barcode in ["9999999999999", "", None, 123]:
            with self.subTest(barcode = barcode):
                with self.assertRaises(ValueError):
                    self.analysis.get_expiry_statuses(barcode)

    def test_ep06_invalid_batch_identifiers(self):
        for batch_id in ["", None, 123, "BATCH@001"]:
            with self.subTest(batch_id = batch_id):
                with self.assertRaisesRegex(
                    ValueError, "Invalid batch identifier"
                ):
                    self.analysis.get_batch_expiry(
                        self.barcode, batch_id
                    )

        with self.assertRaisesRegex(ValueError, "Batch not found"):
            self.analysis.get_batch_expiry(
                self.barcode, "UNKNOWN"
            )

    def test_ep07_invalid_analysis_parameters(self):
        for days in [-1, 2.5, True, "3", None]:
            with self.subTest(days = days):
                with self.assertRaises(ValueError):
                    self.analysis.get_expiry_statuses(
                        self.barcode, warning_days = days
                    )

        with self.assertRaisesRegex(
            ValueError, "Invalid analysis date"
        ):
            self.analysis.get_expiry_statuses(
                self.barcode, as_of = "2027-01-01"
            )

    def test_ep08_multiple_deliveries_same_batch(self):
        expiry = self.today + timedelta(days = 7)

        self.deliver(self.barcode, expiry, "DEL-001")
        self.deliver(self.barcode, expiry, "DEL-002")

        results = self.analysis.get_batch_expiry(
            self.barcode, "BATCH-001"
        )

        self.assertEqual(len(results), 2)

    def test_ep09_no_batches(self):
        self.assertEqual(
            self.analysis.get_expiry_statuses(self.barcode), ()
        )


if __name__ == "__main__":
    unittest.main()