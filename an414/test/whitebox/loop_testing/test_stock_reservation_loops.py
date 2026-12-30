# INV-04 - Stock Reservation and Availability Management
# White-box testing - Loop Testing
# Abhinajan (an414)

import unittest
from datetime import date, timedelta

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager


class TestStockReservationLoops(unittest.TestCase):

    def setUp(self):
        self.catalogue = ProductCatalogue()
        self.manager = StockManager(self.catalogue)

        self.barcode = "1234567890123"

        self.catalogue.register_product(
            self.barcode, "Milk", "dairy",
            1.50, 100, True, True
        )

    def add_batches(self, count):
        # create batches containing five units each
        for index in range(1, count + 1):

            self.manager.replenish_stock(
                self.barcode, 5, "Test Supplier",
                f"DEL-{index:03d}",
                f"BATCH-{index:03d}",
                date.today() + timedelta(days = index)
            )

    def test_loop01_zero_reservation_iterations(self):
        # no batches exist, so the allocation loop cannot execute
        with self.assertRaisesRegex(
            ValueError, "Insufficient available stock"
        ):
            self.manager.reserve_stock(
                self.barcode, "T-001", 1
            )

        self.assertEqual(
            self.catalogue.get_product(self.barcode).reserved_stock,
            0
        )

    def test_loop02_single_reservation_iteration(self):
        # allocation succeeds using one batch
        self.add_batches(1)

        reservation = self.manager.reserve_stock(
            self.barcode, "T-001", 3
        )

        self.assertEqual(
            reservation.allocations,
            (("DEL-001", 3),)
        )

    def test_loop03_two_reservation_iterations(self):
        # allocation requires two batches
        self.add_batches(2)

        reservation = self.manager.reserve_stock(
            self.barcode, "T-001", 7
        )

        self.assertEqual(
            reservation.allocations,
            (("DEL-001", 5), ("DEL-002", 2))
        )

    def test_loop04_multiple_reservation_iterations(self):
        # allocation requires four separate batches
        self.add_batches(4)

        reservation = self.manager.reserve_stock(
            self.barcode, "T-001", 18
        )

        self.assertEqual(
            reservation.allocations,
            (
                ("DEL-001", 5),
                ("DEL-002", 5),
                ("DEL-003", 5),
                ("DEL-004", 3)
            )
        )

        self.assertEqual(
            self.manager.get_available_stock(self.barcode),
            2
        )

    def test_loop05_skip_unavailable_batch(self):
        # fully reserved batch must trigger the continue path
        self.add_batches(2)

        self.manager.reserve_stock(
            self.barcode, "T-001", 5
        )

        reservation = self.manager.reserve_stock(
            self.barcode, "T-002", 2
        )

        self.assertEqual(
            reservation.allocations,
            (("DEL-002", 2),)
        )

    def test_loop06_early_reservation_termination(self):
        # break after the requested quantity is satisfied
        self.add_batches(4)

        self.manager.reserve_stock(
            self.barcode, "T-001", 2
        )

        batches = self.catalogue.get_batches(self.barcode)

        self.assertEqual(
            [batch.reserved_quantity for batch in batches],
            [2, 0, 0, 0]
        )

    def test_loop07_insufficient_stock_after_all_iterations(self):
        # exhausting all batches must not save a partial allocation
        self.add_batches(3)

        before = self.catalogue.get_batches(self.barcode)

        with self.assertRaisesRegex(
            ValueError, "Insufficient available stock"
        ):
            self.manager.reserve_stock(
                self.barcode, "T-001", 16
            )

        self.assertEqual(
            self.catalogue.get_batches(self.barcode),
            before
        )

        self.assertIsNone(
            self.catalogue.get_reservation(
                self.barcode, "T-001"
            )
        )

    def test_loop08_single_release_iteration(self):
        # release part of a single batch reservation
        self.add_batches(1)

        self.manager.reserve_stock(
            self.barcode, "T-001", 3
        )

        reservation = self.manager.release_stock(
            self.barcode, "T-001", 2
        )

        self.assertEqual(
            reservation.allocations,
            (("DEL-001", 1),)
        )

    def test_loop09_two_release_iterations(self):
        # release stock across two batch allocations
        self.add_batches(2)

        self.manager.reserve_stock(
            self.barcode, "T-001", 7
        )

        reservation = self.manager.release_stock(
            self.barcode, "T-001", 4
        )

        self.assertEqual(
            reservation.allocations,
            (("DEL-001", 3),)
        )

    def test_loop10_multiple_release_iterations(self):
        # release stock across four batch allocations
        self.add_batches(4)

        self.manager.reserve_stock(
            self.barcode, "T-001", 18
        )

        reservation = self.manager.release_stock(
            self.barcode, "T-001", 17
        )

        self.assertEqual(
            reservation.allocations,
            (("DEL-001", 1),)
        )

        self.assertEqual(
            self.manager.get_available_stock(self.barcode),
            19
        )

    def test_loop11_release_rejected_before_iteration(self):
        # no reservation exists, so the release loop is not reached
        self.add_batches(1)

        with self.assertRaisesRegex(
            ValueError, "Release exceeds reserved quantity"
        ):
            self.manager.release_stock(
                self.barcode, "T-001", 1
            )

    def test_loop12_complete_release(self):
        # all allocations are removed after a complete release
        self.add_batches(2)

        self.manager.reserve_stock(
            self.barcode, "T-001", 10
        )

        reservation = self.manager.release_stock(
            self.barcode, "T-001", 10
        )

        self.assertEqual(reservation.allocations, ())
        self.assertEqual(reservation.quantity, 0)

        self.assertIsNone(
            self.catalogue.get_reservation(
                self.barcode, "T-001"
            )
        )


if __name__ == "__main__":
    unittest.main()