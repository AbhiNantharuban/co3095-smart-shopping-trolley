# INV-05 - Batch Expiry Tracking and Stock Rotation
# White-box testing - Manual Symbolic Execution
# Abhinajan (an414)

import unittest
from dataclasses import replace
from datetime import date, timedelta

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager
from source.inventory.stock_analysis import StockAnalysis


class TestBatchExpirySymbolic(unittest.TestCase):

    def setUp(self):
        self.catalogue = ProductCatalogue()
        self.manager = StockManager(self.catalogue)
        self.analysis = StockAnalysis(self.catalogue)

        self.barcode = "1234567890123"
        self.expiry = date.today() + timedelta(days=7)

        self.product = self.catalogue.register_product(
            self.barcode, "Milk", "dairy",
            1.50, 100, True, True
        )

        self.manager.replenish_stock(
            self.barcode, 10, "Supplier", "DEL-001",
            "BATCH-001", self.expiry
        )

        self.batch = self.catalogue.get_batches(self.barcode)[0]

    def test_se01_expiry_paths(self):
        # symbolic variables:
        # d = expiry date - analysis date
        # w = warning threshold

        # P1: d < 0
        # P2: d >= 0 and d <= w
        # P3: d >= 0 and d > w

        w = 3

        for d, expected in [
            (-1, "EXPIRED"),
            (0, "APPROACHING_EXPIRY"),
            (4, "VALID")
        ]:
            with self.subTest(d=d, w=w):
                result = self.analysis.get_expiry_statuses(
                    self.barcode,
                    warning_days=w,
                    as_of=self.expiry - timedelta(days=d)
                )[0]

                self.assertEqual(result.status, expected)

    def test_se02_quantity_paths(self):
        # q = quantity, m = damaged, r = reserved
        # usable = max(0, q - m)
        # available = max(0, q - m - r)

        cases = [
            # active, status, damaged, reserved, expected
            (False, "VALID", 2, 3, (0, 0)),
            (True, "EXPIRED", 2, 3, (0, 0)),
            (True, "VALID", 2, 3, (8, 5)),
            (True, "VALID", 2, 8, (8, 0)),
            (True, "VALID", 10, 0, (0, 0))
        ]

        for active, status, damaged, reserved, expected in cases:
            with self.subTest(case=(active, status, damaged, reserved)):
                result = self.analysis._batch_quantities(
                    replace(self.product, active=active),
                    replace(
                        self.batch,
                        damaged_quantity=damaged,
                        reserved_quantity=reserved
                    ),
                    status
                )

                self.assertEqual(result, expected)

    def test_se03_reservation_paths(self):
        self.manager.reserve_stock(
            self.barcode, "TROLLEY-01", 3
        )

        # P1: allocation reference absent
        self.assertEqual(
            self.analysis._affected_reservations(self.barcode, {}),
            ()
        )

        # P2: reference exists and d >= 0
        self.assertEqual(
            self.analysis.get_affected_reservations(
                self.barcode, as_of=self.expiry
            ),
            ()
        )

        # P3: reference exists and d < 0
        affected = self.analysis.get_affected_reservations(
            self.barcode,
            as_of=self.expiry + timedelta(days=1)
        )

        self.assertEqual(affected[0].quantity, 3)

    def test_se04_validation_paths(self):
        # P1: warning period < 0
        with self.assertRaises(ValueError):
            self.analysis.get_expiry_statuses(
                self.barcode, warning_days=-1
            )

        # P2: analysis date is not a date
        with self.assertRaises(ValueError):
            self.analysis.get_expiry_statuses(
                self.barcode, as_of="invalid"
            )

        # P3: invalid or unknown batch identifier
        for identifier in [None, "BATCH@", "UNKNOWN"]:
            with self.assertRaises(ValueError):
                self.analysis.get_batch_expiry(
                    self.barcode, identifier
                )

        # P4: valid identifier and warning period
        self.assertTrue(
            self.analysis.get_batch_expiry(
                self.barcode, "BATCH-001", warning_days=0
            )
        )

    def test_se05_missing_expiry_paths(self):
        # E = expiry exists, R = expiry required, P = perishable
        # path: not E and (R or P)
        batch = replace(self.batch, expiry_date=None)

        self.assertEqual(
            self.analysis._classify_batch(
                self.product, batch, date.today(), 3
            ).status,
            "MISSING_EXPIRY"
        )

        # path: not E and not R and not P
        product = replace(
            self.product,
            expiry_required=False,
            is_perishable=False
        )

        self.assertEqual(
            self.analysis._classify_batch(
                product, batch, date.today(), 3
            ).status,
            "NON_PERISHABLE"
        )

        # path: E and invalid expiry type
        with self.assertRaises(ValueError):
            self.analysis._classify_batch(
                self.product,
                replace(batch, expiry_date="invalid"),
                date.today(), 3
            )

    def test_se06_report_and_rotation_paths(self):
        # initial path: available > 0 and no warnings
        report = self.analysis.get_expiry_report(self.barcode)

        self.assertEqual(report.available_stock, 10)
        self.assertEqual(report.warnings, ())
        self.assertEqual(
            len(self.analysis.get_rotation_batches(self.barcode)),
            1
        )

        # alternative path: inactive product
        self.catalogue.update_product(self.barcode, active=False)

        report = self.analysis.get_expiry_report(self.barcode)

        self.assertEqual(report.usable_stock, 0)
        self.assertEqual(report.unusable_stock, 10)
        self.assertIn("Product is inactive", report.warnings)

        self.assertEqual(
            self.analysis.get_rotation_batches(self.barcode), ()
        )



if __name__ == "__main__":
    unittest.main()