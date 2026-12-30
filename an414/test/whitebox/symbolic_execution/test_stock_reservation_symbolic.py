# INV-04 - Stock Reservation and Availability Management
# White-box testing - Symbolic Execution
# Abhinajan (an414)

import unittest
from dataclasses import replace
from datetime import date, timedelta

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager


class TestStockReservationSymbolic(unittest.TestCase):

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

    def test_se01_reservation_quantity_paths(self):
        # symbolic constraints: Q > 0 and Q <= A, where A = 10
        for quantity, accepted in [(0, False), (1, True), (10, True), (11, False)]:

            with self.subTest(quantity = quantity):
                catalogue, manager = self.create_inventory()
                before = catalogue.get_batches(self.barcode)

                if accepted:
                    reservation = manager.reserve_stock(
                        self.barcode, "T-001", quantity
                    )
                    self.assertEqual(reservation.quantity, quantity)
                    self.assertEqual(
                        manager.get_available_stock(self.barcode),
                        10 - quantity
                    )
                else:
                    with self.assertRaises(ValueError):
                        manager.reserve_stock(self.barcode, "T-001", quantity)

                    self.assertEqual(catalogue.get_batches(self.barcode), before)

    def test_se02_identifier_and_active_paths(self):
        # symbolic constraints: valid product, trolley and active status
        catalogue, manager = self.create_inventory()

        scenarios = [
            (123, "T-001"),
            ("9999999999999", "T-001"),
            (self.barcode, "T@001")
        ]

        for barcode, trolley in scenarios:
            with self.assertRaises(ValueError):
                manager.reserve_stock(barcode, trolley, 1)

        catalogue.update_product(self.barcode, active = False)

        with self.assertRaises(ValueError):
            manager.reserve_stock(self.barcode, "T-001", 1)

    def test_se03_batch_allocation_paths(self):
        # A1 = 5, A2 = 5, Q = 7
        # First allocation = 5, remaining quantity = 2
        catalogue, manager = self.create_inventory()

        reservation = manager.reserve_stock(self.barcode, "T-001", 7)

        self.assertEqual(
            reservation.allocations,
            (("DEL-1", 5), ("DEL-2", 2))
        )

        # existing reservation plus remaining availability
        reservation = manager.reserve_stock(self.barcode, "T-001", 3)
        self.assertEqual(reservation.quantity, 10)

        with self.assertRaises(ValueError):
            manager.reserve_stock(self.barcode, "T-002", 1)

    def test_se04_release_quantity_paths(self):
        # symbolic constraints: Q > 0 and Q <= R, where R = 5
        for quantity, accepted in [(0, False), (1, True), (5, True), (6, False)]:

            with self.subTest(quantity = quantity):
                catalogue, manager = self.create_inventory()

                manager.reserve_stock(self.barcode, "T-001", 5)
                before = catalogue.get_batches(self.barcode)

                if accepted:
                    reservation = manager.release_stock(
                        self.barcode, "T-001", quantity
                    )
                    self.assertEqual(reservation.quantity, 5 - quantity)
                else:
                    with self.assertRaises(ValueError):
                        manager.release_stock(self.barcode, "T-001", quantity)

                    self.assertEqual(catalogue.get_batches(self.barcode), before)

    def test_se05_availability_paths(self):
        # symbolic expression: A = max(0, S - R - D)
        catalogue, manager = self.create_inventory()

        product = catalogue.get_product(self.barcode)
        batch = catalogue.get_batches(self.barcode)[0]

        scenarios = [
            (2, 1, self.today, 2),
            (5, 0, self.today, 0),
            (4, 2, self.today, 0),
            (0, 0, self.today - timedelta(days = 1), 0),
            (0, 0, None, 0)
        ]

        for reserved, damaged, expiry, expected in scenarios:
            modified = replace(
                batch, reserved_quantity = reserved,
                damaged_quantity = damaged, expiry_date = expiry
            )

            self.assertEqual(
                manager._batch_availability(product, modified, self.today),
                expected
            )


if __name__ == "__main__":
    unittest.main()