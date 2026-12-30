# INV-04 - Stock Reservation and Availability Management
# White-box testing - Branch Testing
# Abhinajan (an414)

import unittest
from dataclasses import replace
from datetime import date, timedelta
from unittest.mock import patch

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager


class TestStockReservationBranches(unittest.TestCase):

    def setUp(self):
        self.catalogue = ProductCatalogue()
        self.manager = StockManager(self.catalogue)
        self.barcode = "1234567890123"
        self.today = date.today()

        self.catalogue.register_product(
            self.barcode, "Milk", "dairy", 1.50, 100, True, True
        )

        for index in range(1, 3):
            self.manager.replenish_stock(
                self.barcode, 10, "Supplier", f"DEL-{index}",
                f"BATCH-{index}", self.today + timedelta(days = index)
            )

    def test_br01_reservation_branches(self):
        # new reservation, existing reservation and unavailable batch
        self.manager.reserve_stock(self.barcode, "T-001", 10)

        reservation = self.manager.reserve_stock(
            self.barcode, "T-001", 3
        )

        self.assertEqual(reservation.quantity, 13)

        self.manager.reserve_stock(self.barcode, "T-002", 7)

        before = self.catalogue.get_batches(self.barcode)

        # insufficient stock branch
        with self.assertRaisesRegex(ValueError, "Insufficient available stock"):
            self.manager.reserve_stock(self.barcode, "T-002", 1)

        self.assertEqual(self.catalogue.get_batches(self.barcode), before)

    def test_br02_validation_branches(self):
        # exercise rejected reservation branches
        scenarios = [
            (123, "T-001", 1),
            ("9999999999999", "T-001", 1),
            (self.barcode, None, 1),
            (self.barcode, "T@001", 1),
            (self.barcode, "T-001", "1"),
            (self.barcode, "T-001", 0)
        ]

        for barcode, trolley, quantity in scenarios:
            with self.subTest(barcode = barcode, trolley = trolley, quantity = quantity):
                with self.assertRaises(ValueError):
                    self.manager.reserve_stock(barcode, trolley, quantity)

        self.catalogue.update_product(self.barcode, active = False)

        with self.assertRaisesRegex(ValueError, "Cannot reserve an inactive product"):
            self.manager.reserve_stock(self.barcode, "T-001", 1)

    def test_br03_release_branches(self):
        # missing, excessive, partial and complete release branches
        with self.assertRaises(ValueError):
            self.manager.release_stock(self.barcode, "T-001", 1)

        self.manager.reserve_stock(self.barcode, "T-001", 15)

        with self.assertRaises(ValueError):
            self.manager.release_stock(self.barcode, "T-001", 16)

        reservation = self.manager.release_stock(self.barcode, "T-001", 7)
        self.assertEqual(reservation.quantity, 8)

        self.manager.release_stock(self.barcode, "T-001", 8)

        self.assertIsNone(
            self.catalogue.get_reservation(self.barcode, "T-001")
        )

    def test_br04_defensive_release_branches(self):
        # missing batch and inconsistent reservation branches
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

    def test_br05_expired_batch_branch(self):
        # skip expired batch and allocate eligible stock
        with patch("source.inventory.stock.date") as mock_date:
            mock_date.today.return_value = self.today + timedelta(days = 2)

            reservation = self.manager.reserve_stock(
                self.barcode, "T-001", 5
            )

            self.assertEqual(reservation.allocations, (("DEL-2", 5),))


if __name__ == "__main__":
    unittest.main()