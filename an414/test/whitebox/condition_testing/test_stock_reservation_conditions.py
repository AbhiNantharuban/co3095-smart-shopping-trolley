# INV-04 - Stock Reservation and Availability Management
# White-box testing - Condition Testing
# Abhinajan (an414)

import unittest
from dataclasses import replace
from datetime import date, timedelta
from unittest.mock import patch

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager


class TestStockReservationConditions(unittest.TestCase):

    def setUp(self):
        self.catalogue = ProductCatalogue()
        self.manager = StockManager(self.catalogue)
        self.barcode = "1234567890123"
        self.today = date.today()

        self.catalogue.register_product(
            self.barcode, "Milk", "dairy", 1.50, 100, True, True
        )

        self.manager.replenish_stock(
            self.barcode, 10, "Supplier", "DEL-001",
            "BATCH-001", self.today + timedelta(days = 7)
        )

    def test_ct01_trolley_conditions(self):
        # exercise identifier type and format conditions
        for trolley in [123, "T@001", ""]:
            with self.subTest(trolley = trolley):
                with self.assertRaisesRegex(
                    ValueError, "Invalid trolley identifier"
                ):
                    self.manager.reserve_stock(self.barcode, trolley, 1)

        reservation = self.manager.reserve_stock(
            self.barcode, " T-001 ", 1
        )
        self.assertEqual(reservation.trolley_id, "T-001")

    def test_ct02_quantity_conditions(self):
        # exercise invalid type and non-positive quantity conditions
        for quantity in [True, "5", 2.5, 0, -1]:
            with self.subTest(quantity = quantity):
                with self.assertRaisesRegex(
                    ValueError, "Quantity must be a positive integer"
                ):
                    self.manager.reserve_stock(
                        self.barcode, "T-001", quantity
                    )

        self.assertEqual(
            self.manager.reserve_stock(self.barcode, "T-001", 1).quantity,
            1
        )

    def test_ct03_expiry_conditions(self):
        # exercise required, missing and expired date conditions
        product = self.catalogue.get_product(self.barcode)
        batch = self.catalogue.get_batches(self.barcode)[0]

        non_perishable = replace(
            product, is_perishable = False, expiry_required = False
        )

        scenarios = [
            (product, None, 0),
            (non_perishable, None, 10),
            (product, self.today - timedelta(days = 1), 0),
            (product, self.today, 10),
            (product, self.today + timedelta(days = 1), 10)
        ]

        for item, expiry, expected in scenarios:
            with self.subTest(expiry = expiry, required = item.expiry_required):
                self.assertEqual(
                    self.manager._batch_availability(
                        item, replace(batch, expiry_date = expiry), self.today
                    ),
                    expected
                )

    def test_ct04_release_conditions(self):
        # exercise missing, excessive and valid releases
        with self.assertRaisesRegex(ValueError, "Release exceeds reserved quantity"):
            self.manager.release_stock(self.barcode, "T-001", 1)

        self.manager.reserve_stock(self.barcode, "T-001", 5)

        with self.assertRaisesRegex(ValueError, "Release exceeds reserved quantity"):
            self.manager.release_stock(self.barcode, "T-001", 6)

        self.assertEqual(
            self.manager.release_stock(self.barcode, "T-001", 2).quantity,
            3
        )

    def test_ct05_batch_validation_conditions(self):
        # exercise defensive checks for inconsistent reservations
        self.manager.reserve_stock(self.barcode, "T-001", 5)

        product = self.catalogue.get_product(self.barcode)
        batches = self.catalogue.get_batches(self.barcode)
        reservation = self.catalogue.get_reservation(self.barcode, "T-001")

        scenarios = [
            ((), "Reserved batch not found"),
            (
                (replace(batches[0], reserved_quantity = 0),),
                "Invalid batch reservation quantity"
            )
        ]

        for modified, message in scenarios:
            with self.subTest(message = message):
                with patch.object(self.catalogue, "get_batches", return_value = modified):
                    with self.assertRaisesRegex(ValueError, message):
                        self.manager.release_stock(self.barcode, "T-001", 1)

            self.assertEqual(self.catalogue.get_product(self.barcode), product)
            self.assertEqual(self.catalogue.get_batches(self.barcode), batches)
            self.assertEqual(
                self.catalogue.get_reservation(self.barcode, "T-001"),
                reservation
            )

    def test_ct06_availability_conditions(self):
        # exercise positive, zero and negative intermediate availability
        product = self.catalogue.get_product(self.barcode)
        batch = self.catalogue.get_batches(self.barcode)[0]

        for reserved, damaged, expected in [(3, 2, 5), (8, 2, 0), (8, 5, 0)]:
            modified = replace(
                batch, reserved_quantity = reserved, damaged_quantity = damaged
            )

            self.assertEqual(
                self.manager._batch_availability(product, modified, self.today),
                expected
            )

    def test_ct07_active_conditions(self):
        # exercise both active and inactive product conditions
        self.assertEqual(self.manager.get_available_stock(self.barcode), 10)

        self.catalogue.update_product(self.barcode, active = False)

        self.assertEqual(self.manager.get_available_stock(self.barcode), 0)

        with self.assertRaisesRegex(ValueError, "Cannot reserve an inactive product"):
            self.manager.reserve_stock(self.barcode, "T-001", 1)


if __name__ == "__main__":
    unittest.main()