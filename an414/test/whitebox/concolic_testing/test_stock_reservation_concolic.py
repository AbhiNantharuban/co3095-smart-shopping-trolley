# INV-04 - Stock Reservation and Availability Management
# White-box testing - Concolic Testing
# Abhinajan (an414)

import unittest
from datetime import date, timedelta
from unittest.mock import patch

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager


class TestStockReservationConcolic(unittest.TestCase):

    def setUp(self):
        self.barcode = "1234567890123"
        self.today = date.today()

    def create_inventory(self):
        catalogue = ProductCatalogue()
        manager = StockManager(catalogue)

        catalogue.register_product(
            self.barcode, "Milk", "dairy", 1.50, 100, True, True
        )

        for index in range(1, 3):
            manager.replenish_stock(
                self.barcode, 5, "Supplier", f"DEL-{index}",
                f"BATCH-{index}", self.today + timedelta(days = index)
            )

        return catalogue, manager

    def test_concolic_reservation_constraints(self):
        # concrete execution satisfying 0 < Q <= A
        catalogue, manager = self.create_inventory()
        available = manager.get_available_stock(self.barcode)

        self.assertEqual(
            manager.reserve_stock(self.barcode, "T-001", 3).quantity,
            3
        )

        # negate the observed quantity constraints
        for quantity in [0, available + 1]:
            catalogue, manager = self.create_inventory()

            with self.assertRaises(ValueError):
                manager.reserve_stock(self.barcode, "T-001", quantity)

        # explore the exact availability boundary
        catalogue, manager = self.create_inventory()

        self.assertEqual(
            manager.reserve_stock(self.barcode, "T-001", available).quantity,
            available
        )

    def test_concolic_release_constraints(self):
        # concrete execution satisfying 0 < Q <= R
        catalogue, manager = self.create_inventory()

        reserved = manager.reserve_stock(
            self.barcode, "T-001", 5
        ).quantity

        self.assertEqual(
            manager.release_stock(self.barcode, "T-001", 2).quantity,
            reserved - 2
        )

        # negate the release constraints
        for quantity in [0, reserved + 1]:
            catalogue, manager = self.create_inventory()
            manager.reserve_stock(self.barcode, "T-001", reserved)

            with self.assertRaises(ValueError):
                manager.release_stock(self.barcode, "T-001", quantity)

    def test_concolic_allocation_path(self):
        # concrete path using only the first batch
        catalogue, manager = self.create_inventory()
        first_quantity = catalogue.get_batches(self.barcode)[0].quantity

        reservation = manager.reserve_stock(
            self.barcode, "T-001", first_quantity
        )

        self.assertEqual(len(reservation.allocations), 1)

        # derive an input requiring an additional loop iteration
        catalogue, manager = self.create_inventory()

        reservation = manager.reserve_stock(
            self.barcode, "T-001", first_quantity + 1
        )

        self.assertEqual(
            reservation.allocations,
            (("DEL-1", first_quantity), ("DEL-2", 1))
        )

    def test_concolic_expiry_path(self):
        # concrete execution with an eligible batch
        catalogue, manager = self.create_inventory()
        expiry = catalogue.get_batches(self.barcode)[0].expiry_date

        with patch("source.inventory.stock.date") as mock_date:
            mock_date.today.return_value = expiry

            reservation = manager.reserve_stock(self.barcode, "T-001", 2)
            self.assertEqual(reservation.allocations, (("DEL-1", 2),))

        # negate the eligibility constraint by advancing the date
        catalogue, manager = self.create_inventory()

        with patch("source.inventory.stock.date") as mock_date:
            mock_date.today.return_value = expiry + timedelta(days = 1)

            reservation = manager.reserve_stock(self.barcode, "T-001", 2)
            self.assertEqual(reservation.allocations, (("DEL-2", 2),))


if __name__ == "__main__":
    unittest.main()