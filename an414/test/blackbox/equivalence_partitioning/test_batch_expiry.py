# INV-05 - Batch Expiry Tracking and Stock Rotation
# Black-box testing - Equivalence Partitioning
# Abhinajan (an414)

import unittest
from datetime import date, timedelta
from dataclasses import replace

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

    def test_ep10_fefo_rotation(self):
        self.deliver(self.dry_barcode, None, "DEL-001")

        self.deliver(
            self.dry_barcode,
            self.today + timedelta(days = 10),
            "DEL-002"
        )

        self.deliver(
            self.dry_barcode,
            self.today + timedelta(days = 2),
            "DEL-003"
        )

        batches = self.analysis.get_rotation_batches(
            self.dry_barcode
        )

        self.assertEqual(
            [batch.delivery_reference for batch in batches],
            ["DEL-003", "DEL-002", "DEL-001"]
        )

        reservation = self.manager.reserve_stock(
            self.dry_barcode, "TROLLEY-01", 12
        )

        self.assertEqual(
            reservation.allocations,
            (("DEL-003", 10), ("DEL-002", 2))
        )

    def test_ep11_unavailable_batches_excluded(self):
        self.deliver(
            self.barcode,
            self.today + timedelta(days = 3),
            "DEL-002"
        )

        self.manager.reserve_stock(
            self.barcode, "TROLLEY-01", 10
        )

        for reference, days in [
            ("DEL-001", 1),
            ("DEL-003", 4),
            ("DEL-004", 5)
        ]:
            self.deliver(
                self.barcode,
                self.today + timedelta(days = days),
                reference
            )

        # simulate a fully damaged batch
        batch = self.catalogue._batches["DEL-003"]

        self.catalogue._batches["DEL-003"] = replace(
            batch, damaged_quantity = 10
        )

        batches = self.analysis.get_rotation_batches(
            self.barcode,
            as_of = self.today + timedelta(days = 2)
        )

        self.assertEqual(
            [batch.delivery_reference for batch in batches],
            ["DEL-004"]
        )

    def test_ep12_affected_reservations(self):
        self.deliver(
            self.barcode,
            self.today + timedelta(days = 1),
            "DEL-001"
        )

        self.deliver(
            self.barcode,
            self.today + timedelta(days = 7),
            "DEL-002"
        )

        self.manager.reserve_stock(
            self.barcode, "TROLLEY-01", 6
        )

        self.manager.reserve_stock(
            self.barcode, "TROLLEY-02", 8
        )

        affected = self.analysis.get_affected_reservations(
            self.barcode,
            as_of = self.today + timedelta(days = 2)
        )

        self.assertEqual(
            {item.trolley_id: item.quantity for item in affected},
            {"TROLLEY-01": 6, "TROLLEY-02": 4}
        )

        # expiry analysis must not remove reservations
        self.assertEqual(
            self.catalogue.get_reservation(
                self.barcode, "TROLLEY-02"
            ).quantity,
            8
        )

    def test_ep13_mixed_stock_report(self):
        for reference, days in [
            ("DEL-001", 1),
            ("DEL-002", 5),
            ("DEL-003", 7)
        ]:
            self.deliver(
                self.barcode,
                self.today + timedelta(days = days),
                reference
            )

        self.manager.reserve_stock(
            self.barcode, "TROLLEY-01", 12
        )

        batch = self.catalogue._batches["DEL-003"]

        self.catalogue._batches["DEL-003"] = replace(
            batch, damaged_quantity = 3
        )

        before = self.catalogue.get_batches(self.barcode)

        report = self.analysis.get_expiry_report(
            self.barcode,
            as_of = self.today + timedelta(days = 2)
        )

        self.assertEqual(report.total_stock, 30)
        self.assertEqual(report.usable_stock, 17)
        self.assertEqual(report.unusable_stock, 13)
        self.assertEqual(report.reserved_stock, 12)
        self.assertEqual(report.available_stock, 15)
        self.assertEqual(report.affected_reservations[0].quantity, 10)
        self.assertTrue(report.warnings)

        # reporting must not change the inventory
        self.assertEqual(
            self.catalogue.get_batches(self.barcode), before
        )

    def test_ep14_inactive_product_report(self):
        self.deliver(
            self.barcode,
            self.today + timedelta(days = 7)
        )

        self.catalogue.update_product(
            self.barcode, active = False
        )

        report = self.analysis.get_expiry_report(self.barcode)

        self.assertEqual(report.usable_stock, 0)
        self.assertEqual(report.unusable_stock, 10)
        self.assertEqual(report.available_stock, 0)
        self.assertEqual(
            self.analysis.get_rotation_batches(self.barcode), ()
        )

    def test_ep15_missing_expiry_reservation(self):
        self.deliver(self.dry_barcode, None)

        self.manager.reserve_stock(
            self.dry_barcode, "TROLLEY-01", 3
        )

        self.catalogue.update_product(
            self.dry_barcode, expiry_required = True
        )

        report = self.analysis.get_expiry_report(
            self.dry_barcode
        )

        self.assertEqual(report.available_stock, 0)
        self.assertEqual(report.unusable_stock, 10)
        self.assertEqual(report.affected_reservations[0].quantity, 3)

    def test_ep16_empty_stock_report(self):
        report = self.analysis.get_expiry_report(self.barcode)

        self.assertEqual(report.total_stock, 0)
        self.assertEqual(report.usable_stock, 0)
        self.assertEqual(report.unusable_stock, 0)
        self.assertEqual(report.available_stock, 0)
        self.assertEqual(report.affected_reservations, ())
        self.assertEqual(report.warnings, ())


if __name__ == "__main__":
    unittest.main()