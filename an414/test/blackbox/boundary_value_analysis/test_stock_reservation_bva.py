# INV-04 - Stock Reservation and Availability Management
# Black-box testing - Boundary Value Analysis
# Abhinajan (an414)

import unittest
from datetime import date, timedelta
from unittest.mock import patch

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager


class TestStockReservationBVA(unittest.TestCase):

    def setUp(self):
        self.catalogue = ProductCatalogue()
        self.manager = StockManager(self.catalogue)

        self.barcode = "1234567890123"
        self.expiry = date.today() + timedelta(days = 7)

        self.catalogue.register_product(
            self.barcode, "Milk", "dairy",
            1.50, 100, True, True
        )

        self.manager.replenish_stock(
            self.barcode, 10, "Test Supplier",
            "DEL-001", "BATCH-001", self.expiry
        )

    def snapshot(self):
        # capture inventory state before validation
        return (
            self.catalogue.get_product(self.barcode),
            self.catalogue.get_batches(self.barcode),
            self.catalogue.get_reservation(self.barcode, "T-001"),
            self.catalogue.get_reservation(self.barcode, "T-002"),
            self.catalogue.get_replenishment_history()
        )

    def assert_rejected(self, message, operation):
        before = self.snapshot()

        with self.assertRaisesRegex(ValueError, message):
            operation()

        self.assertEqual(self.snapshot(), before)

    def assert_valid_reservation(self, quantity):
        reservation = self.manager.reserve_stock(
            self.barcode, "T-001", quantity
        )

        product = self.catalogue.get_product(self.barcode)

        self.assertEqual(reservation.quantity, quantity)
        self.assertEqual(product.stock, 10)
        self.assertEqual(product.reserved_stock, quantity)

        self.assertEqual(
            self.manager.get_available_stock(self.barcode),
            10 - quantity
        )

    def assert_valid_release(self, quantity):
        self.manager.reserve_stock(
            self.barcode, "T-001", 5
        )

        reservation = self.manager.release_stock(
            self.barcode, "T-001", quantity
        )

        self.assertEqual(reservation.quantity, 5 - quantity)

        product = self.catalogue.get_product(self.barcode)

        self.assertEqual(product.stock, 10)
        self.assertEqual(product.reserved_stock, 5 - quantity)

        self.assertEqual(
            self.manager.get_available_stock(self.barcode),
            5 + quantity
        )

    def test_bva01_reservation_below_minimum(self):
        # minimum valid quantity - 1
        self.assert_rejected(
            "Quantity must be a positive integer",
            lambda: self.manager.reserve_stock(
                self.barcode, "T-001", 0
            )
        )

    def test_bva02_reservation_at_minimum(self):
        # minimum valid quantity
        self.assert_valid_reservation(1)

    def test_bva03_reservation_above_minimum(self):
        # minimum valid quantity + 1
        self.assert_valid_reservation(2)

    def test_bva04_reservation_below_maximum(self):
        # available stock - 1
        self.assert_valid_reservation(9)

    def test_bva05_reservation_at_maximum(self):
        # exact available stock
        self.assert_valid_reservation(10)

    def test_bva06_reservation_above_maximum(self):
        # available stock + 1
        self.assert_rejected(
            "Insufficient available stock",
            lambda: self.manager.reserve_stock(
                self.barcode, "T-001", 11
            )
        )

    def test_bva07_release_below_minimum(self):
        # minimum release quantity - 1
        self.manager.reserve_stock(
            self.barcode, "T-001", 5
        )

        self.assert_rejected(
            "Quantity must be a positive integer",
            lambda: self.manager.release_stock(
                self.barcode, "T-001", 0
            )
        )

    def test_bva08_release_at_minimum(self):
        # minimum valid release quantity
        self.assert_valid_release(1)

    def test_bva09_release_above_minimum(self):
        # minimum valid release quantity + 1
        self.assert_valid_release(2)

    def test_bva10_release_below_maximum(self):
        # reserved quantity - 1
        self.assert_valid_release(4)

    def test_bva11_release_at_maximum(self):
        # exact reserved quantity
        self.assert_valid_release(5)

        self.assertIsNone(
            self.catalogue.get_reservation(
                self.barcode, "T-001"
            )
        )

    def test_bva12_release_above_maximum(self):
        # reserved quantity + 1
        self.manager.reserve_stock(
            self.barcode, "T-001", 5
        )

        self.assert_rejected(
            "Release exceeds reserved quantity",
            lambda: self.manager.release_stock(
                self.barcode, "T-001", 6
            )
        )

    def test_bva13_other_trolley_availability_boundary(self):
        # remaining availability after another trolley reserves
        self.manager.reserve_stock(
            self.barcode, "T-001", 4
        )

        # remaining available stock + 1
        self.assert_rejected(
            "Insufficient available stock",
            lambda: self.manager.reserve_stock(
                self.barcode, "T-002", 7
            )
        )

        # exact remaining available stock
        self.manager.reserve_stock(
            self.barcode, "T-002", 6
        )

        self.assertEqual(
            self.manager.get_available_stock(self.barcode),
            0
        )

    def test_bva14_expiry_date_boundary(self):
        # test availability before, on and after expiry
        with patch("source.inventory.stock.date") as mock_date:

            mock_date.today.return_value = (
                self.expiry - timedelta(days = 1)
            )

            self.assertEqual(
                self.manager.get_available_stock(self.barcode),
                10
            )

            mock_date.today.return_value = self.expiry

            self.assertEqual(
                self.manager.get_available_stock(self.barcode),
                10
            )

            mock_date.today.return_value = (
                self.expiry + timedelta(days = 1)
            )

            self.assertEqual(
                self.manager.get_available_stock(self.barcode),
                0
            )


if __name__ == "__main__":
    unittest.main()