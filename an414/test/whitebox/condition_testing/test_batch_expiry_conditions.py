# INV-05 - Batch Expiry Tracking and Stock Rotation
# White-box testing - Condition Testing
# Abhinajan (an414)

import unittest
from dataclasses import replace
from datetime import date, timedelta

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager
from source.inventory.stock_analysis import StockAnalysis


class TestBatchExpiryConditions(unittest.TestCase):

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
            "BATCH-001", self.today + timedelta(days=7)
        )

        self.batch = self.catalogue.get_batches(self.barcode)[0]

    def test_ct01_expiry_requirement_conditions(self):
        # independently exercise both sides of the OR condition
        for required, perishable, expected in [
            (True, False, "MISSING_EXPIRY"),
            (False, True, "MISSING_EXPIRY"),
            (False, False, "NON_PERISHABLE"),
            (True, True, "MISSING_EXPIRY")
        ]:
            with self.subTest(required=required, perishable=perishable):
                product = replace(
                    self.product,
                    expiry_required=required,
                    is_perishable=perishable
                )

                result = self.analysis._classify_batch(
                    product,
                    replace(self.batch, expiry_date=None),
                    self.today, 3
                )

                self.assertEqual(result.status, expected)

    def test_ct02_warning_conditions(self):
        for warning in ["3", -1, True]:
            with self.assertRaises(ValueError):
                self.analysis.get_expiry_statuses(
                    self.barcode, warning_days=warning
                )

        self.assertTrue(
            self.analysis.get_expiry_statuses(
                self.barcode, warning_days=0
            )
        )

    def test_ct03_batch_identifier_conditions(self):
        for identifier in [123, "", "BATCH@"]:
            with self.assertRaises(ValueError):
                self.analysis.get_batch_expiry(
                    self.barcode, identifier
                )

        self.assertTrue(
            self.analysis.get_batch_expiry(
                self.barcode, "BATCH-001"
            )
        )

    def test_ct04_availability_conditions(self):
        for active, status, expected in [
            (False, "VALID", (0, 0)),
            (True, "EXPIRED", (0, 0)),
            (True, "MISSING_EXPIRY", (0, 0)),
            (True, "VALID", (10, 10))
        ]:
            with self.subTest(active=active, status=status):
                self.assertEqual(
                    self.analysis._batch_quantities(
                        replace(self.product, active=active),
                        self.batch, status
                    ),
                    expected
                )

    def test_ct05_affected_reservation_conditions(self):
        self.manager.reserve_stock(
            self.barcode, "TROLLEY-01", 5
        )

        # result is None
        self.assertEqual(
            self.analysis._affected_reservations(self.barcode, {}),
            ()
        )

        # result exists but is not expired
        self.assertEqual(
            self.analysis.get_affected_reservations(self.barcode),
            ()
        )

        # result exists and is expired
        later = self.today + timedelta(days=8)

        report = self.analysis.get_expiry_report(
            self.barcode, as_of=later
        )

        self.assertEqual(len(report.affected_reservations), 1)
        self.assertTrue(report.warnings)

    def test_ct06_rotation_conditions(self):
        self.assertEqual(
            len(self.analysis.get_rotation_batches(self.barcode)),
            1
        )

        self.manager.reserve_stock(
            self.barcode, "TROLLEY-01", 10
        )

        self.assertEqual(
            self.analysis.get_rotation_batches(self.barcode),
            ()
        )


if __name__ == "__main__":
    unittest.main()