# INV-04 - Stock Reservation and Availability Management
# Black-box testing - Category Partition
# Abhinajan (an414)

import unittest
from dataclasses import replace
from datetime import date, timedelta
from unittest.mock import patch

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager


class TestStockReservationCP(unittest.TestCase):

    def setUp(self):
        self.catalogue = ProductCatalogue()
        self.manager = StockManager(self.catalogue)

        self.barcode = "1234567890123"
        self.dry_barcode = "9876543210987"
        self.expiry = date.today() + timedelta(days = 7)

        self.catalogue.register_product(
            self.barcode, "Milk", "dairy",
            1.50, 100, True, True
        )

        self.catalogue.register_product(
            self.dry_barcode, "Rice", "pantry",
            2.50, 100, False, False
        )

        self.manager.replenish_stock(
            self.barcode, 10, "Test Supplier",
            "DEL-001", "BATCH-001", self.expiry
        )

        self.manager.replenish_stock(
            self.dry_barcode, 12, "Test Supplier",
            "DEL-002", "BATCH-002"
        )

    def test_cp01_perishable_valid_sufficient_stock(self):
        # active, perishable, valid expiry, sufficient stock
        reservation = self.manager.reserve_stock(
            self.barcode, "T-001", 4
        )

        self.assertEqual(reservation.quantity, 4)

        self.assertEqual(
            self.manager.get_available_stock(self.barcode),
            6
        )

    def test_cp02_non_perishable_exact_stock(self):
        # active, non-perishable, no expiry, exact availability
        reservation = self.manager.reserve_stock(
            self.dry_barcode, "T-001", 12
        )

        self.assertEqual(reservation.quantity, 12)

        self.assertEqual(
            self.manager.get_available_stock(self.dry_barcode),
            0
        )

    def test_cp03_inactive_product_with_stock(self):
        # inactive product with otherwise sufficient stock
        self.catalogue.update_product(
            self.barcode,
            active = False
        )

        before = self.catalogue.get_batches(self.barcode)

        with self.assertRaisesRegex(
            ValueError, "Cannot reserve an inactive product"
        ):
            self.manager.reserve_stock(
                self.barcode, "T-001", 1
            )

        self.assertEqual(
            self.catalogue.get_batches(self.barcode),
            before
        )

    def test_cp04_perishable_expired_stock(self):
        # active product containing only expired stock
        before = self.catalogue.get_batches(self.barcode)

        with patch("source.inventory.stock.date") as mock_date:

            mock_date.today.return_value = (
                self.expiry + timedelta(days = 1)
            )

            with self.assertRaisesRegex(
                ValueError, "Insufficient available stock"
            ):
                self.manager.reserve_stock(
                    self.barcode, "T-001", 1
                )

        self.assertEqual(
            self.catalogue.get_batches(self.barcode),
            before
        )

    def test_cp05_other_trolley_insufficient_stock(self):
        # stock already reserved by another trolley
        self.manager.reserve_stock(
            self.barcode, "T-001", 7
        )

        before = self.catalogue.get_batches(self.barcode)

        with self.assertRaisesRegex(
            ValueError, "Insufficient available stock"
        ):
            self.manager.reserve_stock(
                self.barcode, "T-002", 4
            )

        self.assertEqual(
            self.catalogue.get_batches(self.barcode),
            before
        )

        self.assertIsNone(
            self.catalogue.get_reservation(
                self.barcode, "T-002"
            )
        )

    def test_cp06_same_trolley_multiple_products(self):
        # same trolley reserves different product categories
        self.manager.reserve_stock(
            self.barcode, "T-001", 5
        )

        self.manager.reserve_stock(
            self.dry_barcode, "T-001", 3
        )

        self.manager.release_stock(
            self.barcode, "T-001", 2
        )

        self.assertEqual(
            self.catalogue.get_reservation(
                self.barcode, "T-001"
            ).quantity,
            3
        )

        self.assertEqual(
            self.catalogue.get_reservation(
                self.dry_barcode, "T-001"
            ).quantity,
            3
        )

    def test_cp07_partially_damaged_batch(self):
        # simulate valid stock with some damaged units
        batch = self.catalogue.get_batches(self.barcode)[0]

        damaged_batch = replace(
            batch,
            damaged_quantity = 3
        )

        with patch.object(
            self.catalogue,
            "get_batches",
            return_value = (damaged_batch,)
        ):
            reservation = self.manager.reserve_stock(
                self.barcode, "T-001", 7
            )

            self.assertEqual(reservation.quantity, 7)

        self.assertEqual(
            self.manager.get_available_stock(self.barcode),
            0
        )

    def test_cp08_release_with_other_trolley_reservations(self):
        # partial release must preserve another trolley's stock
        self.manager.reserve_stock(
            self.barcode, "T-001", 6
        )

        self.manager.reserve_stock(
            self.barcode, "T-002", 3
        )

        self.manager.release_stock(
            self.barcode, "T-001", 2
        )

        self.assertEqual(
            self.catalogue.get_reservation(
                self.barcode, "T-001"
            ).quantity,
            4
        )

        self.assertEqual(
            self.catalogue.get_reservation(
                self.barcode, "T-002"
            ).quantity,
            3
        )

        self.assertEqual(
            self.manager.get_available_stock(self.barcode),
            3
        )

    def test_cp09_missing_required_expiry(self):
        # existing non-perishable batch now requires expiry
        self.catalogue.update_product(
            self.dry_barcode,
            expiry_required = True
        )

        with self.assertRaisesRegex(
            ValueError, "Insufficient available stock"
        ):
            self.manager.reserve_stock(
                self.dry_barcode, "T-001", 1
            )


if __name__ == "__main__":
    unittest.main()