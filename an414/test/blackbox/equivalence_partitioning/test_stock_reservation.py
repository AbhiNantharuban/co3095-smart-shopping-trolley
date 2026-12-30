# INV-04 - Stock Reservation and Availability Management
# Black-box testing - Equivalence Partitioning
# Abhinajan (an414)

import unittest
from dataclasses import replace
from datetime import date, timedelta
from unittest.mock import patch

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager


class TestStockReservationEP(unittest.TestCase):

    def setUp(self):
        self.catalogue = ProductCatalogue()
        self.manager = StockManager(self.catalogue)

        self.barcode = "1234567890123"
        self.today = date.today()

        self.catalogue.register_product(
            self.barcode, "Milk", "dairy",
            1.50, 100, True, True
        )

        # later expiry batch containing 20 units
        self.manager.replenish_stock(
            self.barcode, 20, "Test Supplier",
            "DEL-001", "BATCH-001",
            self.today + timedelta(days = 7)
        )

        # earlier expiry batch containing 10 units
        self.manager.replenish_stock(
            self.barcode, 10, "Test Supplier",
            "DEL-002", "BATCH-002",
            self.today + timedelta(days = 2)
        )

    def snapshot(self):
        # capture inventory state before validation
        return (
            self.catalogue.get_product(self.barcode),
            self.catalogue.get_batches(self.barcode),
            self.catalogue.get_replenishment_history(),
            self.catalogue.get_update_history(),
            self.catalogue.get_reservation(self.barcode, "T-001"),
            self.catalogue.get_reservation(self.barcode, "T-002"),
            self.catalogue.get_reservation(self.barcode, "T-003")
        )

    def assert_rejected(self, message, operation):
        # rejected operations must preserve inventory state
        before = self.snapshot()

        with self.assertRaisesRegex(ValueError, message):
            operation()

        self.assertEqual(self.snapshot(), before)

    def test_ep01_valid_reservation(self):
        # reserve stock without reducing physical inventory
        reservation = self.manager.reserve_stock(
            self.barcode, "T-001", 5
        )

        self.assertEqual(reservation.quantity, 5)
        self.assertEqual(reservation.trolley_id, "T-001")
        self.assertEqual(
            reservation.allocations,
            (("DEL-002", 5),)
        )

        product = self.catalogue.get_product(self.barcode)

        self.assertEqual(product.stock, 30)
        self.assertEqual(product.reserved_stock, 5)
        self.assertEqual(
            self.manager.get_available_stock(self.barcode),
            25
        )

    def test_ep02_reservation_across_batches(self):
        # allocate from the earliest expiry batch first
        reservation = self.manager.reserve_stock(
            self.barcode, "T-001", 15
        )

        self.assertEqual(
            reservation.allocations,
            (("DEL-002", 10), ("DEL-001", 5))
        )

        self.assertEqual(reservation.quantity, 15)

    def test_ep03_multiple_trolleys(self):
        # separate managers must share inventory reservations
        self.manager.reserve_stock(
            self.barcode, "T-001", 18
        )

        second_manager = StockManager(self.catalogue)

        second_manager.reserve_stock(
            self.barcode, "T-002", 12
        )

        self.assertEqual(
            self.manager.get_available_stock(self.barcode),
            0
        )

        self.assertEqual(
            self.catalogue.get_product(self.barcode).reserved_stock,
            30
        )

        self.assert_rejected(
            "Insufficient available stock",
            lambda: second_manager.reserve_stock(
                self.barcode, "T-003", 1
            )
        )

    def test_ep04_repeated_reservation(self):
        # additional reservations must accumulate correctly
        self.manager.reserve_stock(
            self.barcode, "T-001", 6
        )

        reservation = self.manager.reserve_stock(
            self.barcode, "T-001", 7
        )

        self.assertEqual(reservation.quantity, 13)
        self.assertEqual(
            self.catalogue.get_product(self.barcode).reserved_stock,
            13
        )

    def test_ep05_invalid_identifiers(self):
        # reject unknown products
        self.assert_rejected(
            "Product not found",
            lambda: self.manager.reserve_stock(
                "9999999999999", "T-001", 1
            )
        )

        # reject invalid product identifier types
        self.assert_rejected(
            "Invalid product barcode",
            lambda: self.manager.reserve_stock(
                123, "T-001", 1
            )
        )

        # reject invalid trolley identifiers
        for trolley in ["", "   ", None, 123, "T@001"]:
            with self.subTest(trolley = trolley):
                self.assert_rejected(
                    "Invalid trolley identifier",
                    lambda: self.manager.reserve_stock(
                        self.barcode, trolley, 1
                    )
                )

    def test_ep06_invalid_quantities(self):
        # reject invalid reserve and release quantities
        self.manager.reserve_stock(
            self.barcode, "T-001", 5
        )

        for quantity in [0, -1, 2.5, True, "2", None]:
            with self.subTest(quantity = quantity):

                self.assert_rejected(
                    "Quantity must be a positive integer",
                    lambda: self.manager.reserve_stock(
                        self.barcode, "T-001", quantity
                    )
                )

                self.assert_rejected(
                    "Quantity must be a positive integer",
                    lambda: self.manager.release_stock(
                        self.barcode, "T-001", quantity
                    )
                )

    def test_ep07_inactive_product(self):
        # inactive products cannot be reserved
        self.catalogue.update_product(
            self.barcode,
            active = False
        )

        self.assert_rejected(
            "Cannot reserve an inactive product",
            lambda: self.manager.reserve_stock(
                self.barcode, "T-001", 1
            )
        )

    def test_ep08_insufficient_available_stock(self):
        # failed allocation must not partially modify batches
        self.manager.reserve_stock(
            self.barcode, "T-001", 4
        )

        self.assert_rejected(
            "Insufficient available stock",
            lambda: self.manager.reserve_stock(
                self.barcode, "T-002", 27
            )
        )

        self.assertEqual(
            self.manager.get_available_stock(self.barcode),
            26
        )

    def test_ep09_partial_and_full_release(self):
        # release stock across multiple allocated batches
        self.manager.reserve_stock(
            self.barcode, "T-001", 15
        )

        reservation = self.manager.release_stock(
            self.barcode, "T-001", 7
        )

        self.assertEqual(reservation.quantity, 8)
        self.assertEqual(
            reservation.allocations,
            (("DEL-002", 8),)
        )

        self.assertEqual(
            self.manager.get_available_stock(self.barcode),
            22
        )

        # release all remaining reserved stock
        reservation = self.manager.release_stock(
            self.barcode, "T-001", 8
        )

        self.assertEqual(reservation.quantity, 0)

        self.assertIsNone(
            self.catalogue.get_reservation(
                self.barcode, "T-001"
            )
        )

        product = self.catalogue.get_product(self.barcode)

        self.assertEqual(product.stock, 30)
        self.assertEqual(product.reserved_stock, 0)

        self.assertEqual(
            self.manager.get_available_stock(self.barcode),
            30
        )

    def test_ep10_invalid_release(self):
        # a trolley cannot release more than its own reservation
        self.manager.reserve_stock(
            self.barcode, "T-001", 5
        )

        self.assert_rejected(
            "Release exceeds reserved quantity",
            lambda: self.manager.release_stock(
                self.barcode, "T-001", 6
            )
        )

        # another trolley cannot release the reserved stock
        self.assert_rejected(
            "Release exceeds reserved quantity",
            lambda: self.manager.release_stock(
                self.barcode, "T-002", 1
            )
        )

    def test_ep11_expired_batch_excluded(self):
        # simulate the earlier batch expiring
        with patch("source.inventory.stock.date") as mock_date:

            mock_date.today.return_value = (
                self.today + timedelta(days = 3)
            )

            reservation = self.manager.reserve_stock(
                self.barcode, "T-001", 5
            )

            self.assertEqual(
                reservation.allocations,
                (("DEL-001", 5),)
            )

    def test_ep12_damaged_batch_excluded(self):
        # simulate the earlier batch being fully damaged
        batches = self.catalogue.get_batches(self.barcode)

        modified_batches = tuple(
            replace(batch, damaged_quantity = batch.quantity)
            if batch.delivery_reference == "DEL-002"
            else batch
            for batch in batches
        )

        with patch.object(
            self.catalogue,
            "get_batches",
            return_value = modified_batches
        ):
            reservation = self.manager.reserve_stock(
                self.barcode, "T-001", 5
            )

            self.assertEqual(
                reservation.allocations,
                (("DEL-001", 5),)
            )

    def test_ep13_release_expired_reservation(self):
        # expired reservations must still be releasable
        self.manager.reserve_stock(
            self.barcode, "T-001", 5
        )

        with patch("source.inventory.stock.date") as mock_date:

            mock_date.today.return_value = (
                self.today + timedelta(days = 3)
            )

            reservation = self.manager.release_stock(
                self.barcode, "T-001", 5
            )

            self.assertEqual(reservation.quantity, 0)

            # expired stock does not become available after release
            self.assertEqual(
                self.manager.get_available_stock(self.barcode),
                20
            )


if __name__ == "__main__":
    unittest.main()