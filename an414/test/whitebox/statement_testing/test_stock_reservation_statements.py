# INV-04 - Stock Reservation and Availability Management
# White-box testing - Statement Testing
# Abhinajan (an414)

import unittest
from dataclasses import replace
from datetime import date, timedelta
from unittest.mock import patch

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager


class TestStockReservationStatements(unittest.TestCase):

    def setUp(self):
        self.catalogue = ProductCatalogue()
        self.manager = StockManager(self.catalogue)
        self.barcode = "1234567890123"

        self.catalogue.register_product(
            self.barcode, "Milk", "dairy", 1.50, 100, True, True
        )

        for index in range(1, 3):
            self.manager.replenish_stock(
                self.barcode, 10, "Supplier", f"DEL-{index}",
                f"BATCH-{index}", date.today() + timedelta(days = index)
            )

    def test_st01_reservation_and_release_statements(self):
        # execute successful allocation and release statements
        self.manager.reserve_stock(self.barcode, "T-001", 12)
        self.manager.reserve_stock(self.barcode, "T-001", 3)
        self.manager.reserve_stock(self.barcode, "T-002", 5)

        self.assertEqual(self.manager.get_available_stock(self.barcode), 0)

        reservation = self.manager.release_stock(self.barcode, "T-001", 6)
        self.assertEqual(reservation.quantity, 9)

        self.manager.release_stock(self.barcode, "T-001", 9)

        self.assertIsNone(
            self.catalogue.get_reservation(self.barcode, "T-001")
        )

        self.assertEqual(
            self.catalogue.get_product(self.barcode).reserved_stock, 5
        )

        self.assertEqual(self.manager.get_available_stock(self.barcode), 15)

    def test_st02_validation_statements(self):
        # execute reservation and release validation statements
        scenarios = [
            (123, "T-001", 1),
            ("9999999999999", "T-001", 1),
            (self.barcode, "", 1),
            (self.barcode, "T-001", 0),
            (self.barcode, "T-001", 21)
        ]

        for barcode, trolley, quantity in scenarios:
            with self.subTest(barcode = barcode, trolley = trolley, quantity = quantity):
                with self.assertRaises(ValueError):
                    self.manager.reserve_stock(barcode, trolley, quantity)

        with self.assertRaises(ValueError):
            self.manager.release_stock(self.barcode, "T-001", 1)

        self.catalogue.update_product(self.barcode, active = False)

        with self.assertRaises(ValueError):
            self.manager.reserve_stock(self.barcode, "T-001", 1)

        self.assertEqual(self.manager.get_available_stock(self.barcode), 0)

    def test_st03_batch_availability_statements(self):
        # execute expiry and quantity calculation statements
        product = self.catalogue.get_product(self.barcode)
        batch = self.catalogue.get_batches(self.barcode)[0]
        today = date.today()

        scenarios = [
            (replace(batch, expiry_date = None), 0),
            (replace(batch, expiry_date = today - timedelta(days = 1)), 0),
            (replace(batch, reserved_quantity = 2, damaged_quantity = 1), 7)
        ]

        for modified, expected in scenarios:
            self.assertEqual(
                self.manager._batch_availability(product, modified, today),
                expected
            )

    def test_st04_defensive_release_statements(self):
        # execute defensive validation for inconsistent batch records
        self.manager.reserve_stock(self.barcode, "T-001", 5)

        batches = self.catalogue.get_batches(self.barcode)

        scenarios = [
            ((), "Reserved batch not found"),
            (
                (replace(batches[0], reserved_quantity = 0),),
                "Invalid batch reservation quantity"
            )
        ]

        for modified, message in scenarios:
            with patch.object(self.catalogue, "get_batches", return_value = modified):
                with self.assertRaisesRegex(ValueError, message):
                    self.manager.release_stock(self.barcode, "T-001", 1)

            self.assertEqual(self.catalogue.get_batches(self.barcode), batches)


if __name__ == "__main__":
    unittest.main()