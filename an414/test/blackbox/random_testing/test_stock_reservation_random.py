# INV-04 - Stock Reservation and Availability Management
# Black-box testing - Random Testing
# Abhinajan (an414)

import random
import unittest
from datetime import date, timedelta

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager


class TestStockReservationRandom(unittest.TestCase):

    def setUp(self):
        # use a fixed seed for reproducible random tests
        self.random = random.Random(414)

        self.catalogue = ProductCatalogue()
        self.manager = StockManager(self.catalogue)

        self.barcode = "1234567890123"
        self.trolleys = ["T-001", "T-002", "T-003"]

        self.catalogue.register_product(
            self.barcode, "Milk", "dairy",
            1.50, 100, True, True
        )

        self.manager.replenish_stock(
            self.barcode, 20, "Test Supplier",
            "DEL-001", "BATCH-001",
            date.today() + timedelta(days = 2)
        )

        self.manager.replenish_stock(
            self.barcode, 30, "Test Supplier",
            "DEL-002", "BATCH-002",
            date.today() + timedelta(days = 7)
        )

        # independent expected reservation quantities
        self.expected = {
            trolley: 0 for trolley in self.trolleys
        }

        self.history = self.catalogue.get_replenishment_history()

    def assert_inventory(self):
        # compare actual inventory against the expected state
        total_reserved = sum(self.expected.values())

        product = self.catalogue.get_product(self.barcode)

        self.assertEqual(product.stock, 50)
        self.assertEqual(product.reserved_stock, total_reserved)

        self.assertEqual(
            self.manager.get_available_stock(self.barcode),
            50 - total_reserved
        )

        batches = self.catalogue.get_batches(self.barcode)

        self.assertEqual(
            sum(batch.reserved_quantity for batch in batches),
            total_reserved
        )

        # verify every batch reservation is within its quantity
        for batch in batches:
            self.assertGreaterEqual(batch.reserved_quantity, 0)

            self.assertLessEqual(
                batch.reserved_quantity,
                batch.quantity
            )

        # verify individual trolley reservations
        for trolley in self.trolleys:

            reservation = self.catalogue.get_reservation(
                self.barcode, trolley
            )

            if self.expected[trolley] == 0:
                self.assertIsNone(reservation)
            else:
                self.assertEqual(
                    reservation.quantity,
                    self.expected[trolley]
                )

        self.assertEqual(
            self.catalogue.get_replenishment_history(),
            self.history
        )

    def snapshot(self):
        # capture state before attempting an invalid operation
        return (
            self.catalogue.get_product(self.barcode),
            self.catalogue.get_batches(self.barcode),
            self.catalogue.get_replenishment_history(),
            tuple(
                self.catalogue.get_reservation(
                    self.barcode, trolley
                )
                for trolley in self.trolleys
            )
        )

    def test_random_valid_reservations_and_releases(self):
        # generate 100 valid random inventory operations
        for iteration in range(100):

            with self.subTest(iteration = iteration):

                available = 50 - sum(self.expected.values())

                releasable = [
                    trolley
                    for trolley in self.trolleys
                    if self.expected[trolley] > 0
                ]

                # choose a valid reservation or release operation
                if available > 0 and (
                    not releasable
                    or self.random.choice([True, False])
                ):
                    trolley = self.random.choice(self.trolleys)
                    quantity = self.random.randint(1, available)

                    self.manager.reserve_stock(
                        self.barcode, trolley, quantity
                    )

                    self.expected[trolley] += quantity

                else:
                    trolley = self.random.choice(releasable)

                    quantity = self.random.randint(
                        1, self.expected[trolley]
                    )

                    self.manager.release_stock(
                        self.barcode, trolley, quantity
                    )

                    self.expected[trolley] -= quantity

                self.assert_inventory()

    def test_random_invalid_requests_preserve_state(self):
        # establish existing reservations
        self.manager.reserve_stock(
            self.barcode, "T-001", 10
        )

        self.manager.reserve_stock(
            self.barcode, "T-002", 5
        )

        self.expected["T-001"] = 10
        self.expected["T-002"] = 5

        # generate 100 invalid random requests
        for iteration in range(100):

            with self.subTest(iteration = iteration):

                before = self.snapshot()

                trolley = self.random.choice(self.trolleys)

                scenario = self.random.choice([
                    "excessive_reservation",
                    "excessive_release",
                    "invalid_quantity",
                    "invalid_trolley"
                ])

                with self.assertRaises(ValueError):

                    if scenario == "excessive_reservation":

                        available = 50 - sum(
                            self.expected.values()
                        )

                        quantity = self.random.randint(
                            available + 1,
                            available + 100
                        )

                        self.manager.reserve_stock(
                            self.barcode, trolley, quantity
                        )

                    elif scenario == "excessive_release":

                        quantity = self.random.randint(
                            self.expected[trolley] + 1,
                            self.expected[trolley] + 100
                        )

                        self.manager.release_stock(
                            self.barcode, trolley, quantity
                        )

                    elif scenario == "invalid_quantity":

                        quantity = self.random.randint(-100, 0)

                        self.manager.reserve_stock(
                            self.barcode, trolley, quantity
                        )

                    else:

                        invalid_trolley = (
                            "T@" + str(self.random.randint(1, 100))
                        )

                        self.manager.reserve_stock(
                            self.barcode, invalid_trolley, 1
                        )

                self.assertEqual(self.snapshot(), before)
                self.assert_inventory()


if __name__ == "__main__":
    unittest.main()