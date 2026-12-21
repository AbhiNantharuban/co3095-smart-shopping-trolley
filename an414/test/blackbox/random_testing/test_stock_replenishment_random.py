# test_stock_replenishment_random.py
# INV-03 - Stock Replenishment and Capacity Validation
# Black-box testing - Random Testing
# Abhinajan (an414)

import random
import unittest
from datetime import date, timedelta

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager


class TestStockReplenishmentRandom(unittest.TestCase):

    def setUp(self):
        # use a fixed seed for reproducible random inputs
        self.random = random.Random(42)
        self.iterations = 100
        self.barcode = "1234567890123"
        self.today = date.today()

    def create_inventory(self, capacity):
        # create a fresh inventory with the selected storage capacity
        self.catalogue = ProductCatalogue()

        self.catalogue.register_product(
            self.barcode, "Milk", "dairy",
            1.50, capacity, True, True
        )

        self.manager = StockManager(self.catalogue)

    def make_delivery(self, **changes):
        delivery = {
            "barcode": self.barcode,
            "quantity": 10,
            "supplier": "Test Supplier",
            "delivery_reference": "DEL-001",
            "batch_id": "BATCH-001",
            "expiry_date": self.today + timedelta(days = 7)
        }

        delivery.update(changes)
        return delivery

    def assert_rejected(self, message, **changes):
        # verify that invalid random deliveries preserve inventory
        before = self.catalogue.get_product(self.barcode)
        history = self.catalogue.get_replenishment_history()

        with self.assertRaisesRegex(ValueError, message):
            self.manager.replenish_stock(
                **self.make_delivery(**changes)
            )

        self.assertEqual(
            self.catalogue.get_product(self.barcode), before
        )

        self.assertEqual(
            self.catalogue.get_replenishment_history(), history
        )

    def test_rt01_random_valid_deliveries(self):
        # random capacities, quantities and valid expiry dates
        for _ in range(self.iterations):

            capacity = self.random.randint(1, 500)
            quantity = self.random.randint(1, capacity)
            days = self.random.randint(0, 365)

            with self.subTest(
                capacity = capacity,
                quantity = quantity,
                days = days
            ):
                self.create_inventory(capacity)

                record = self.manager.replenish_stock(
                    **self.make_delivery(
                        quantity = quantity,
                        expiry_date = self.today + timedelta(days = days)
                    )
                )

                self.assertEqual(record.stock_after, quantity)

                self.assertEqual(
                    self.catalogue.get_product(self.barcode).stock,
                    quantity
                )

                self.assertEqual(
                    self.catalogue.get_replenishment_history(),
                    (record,)
                )

    def test_rt02_random_invalid_quantities(self):
        # randomly select invalid quantity values
        self.create_inventory(100)

        for _ in range(self.iterations):

            quantity = self.random.randint(-1000, 0)

            with self.subTest(quantity = quantity):
                self.assert_rejected(
                    "Quantity must be a positive integer",
                    quantity = quantity
                )

    def test_rt03_random_capacity_violations(self):
        # generate deliveries exceeding randomly selected capacities
        for _ in range(self.iterations):

            capacity = self.random.randint(1, 500)
            quantity = capacity + self.random.randint(1, 100)

            with self.subTest(
                capacity = capacity, quantity = quantity
            ):
                self.create_inventory(capacity)

                self.assert_rejected(
                    "Maximum stock capacity exceeded",
                    quantity = quantity
                )

    def test_rt04_random_expired_batches(self):
        # generate random expiry dates in the past
        self.create_inventory(100)

        for _ in range(self.iterations):

            days = self.random.randint(1, 365)

            with self.subTest(days = days):
                self.assert_rejected(
                    "Product batch has expired",
                    expiry_date = self.today - timedelta(days = days)
                )

    def test_rt05_random_invalid_batch_identifiers(self):
        # generate batch identifiers containing invalid characters
        self.create_inventory(100)

        for _ in range(self.iterations):

            number = self.random.randint(1, 999999)
            character = self.random.choice("@#!%&")

            batch_id = f"BATCH{character}{number}"

            with self.subTest(batch_id = batch_id):
                self.assert_rejected(
                    "Invalid batch identifier",
                    batch_id = batch_id
                )

    def test_rt06_random_repeated_deliveries(self):
        # random sequences of deliveries must respect total capacity
        for iteration in range(self.iterations):

            self.create_inventory(100)
            expected_stock = 0
            expected_deliveries = 0

            for delivery_number in range(10):

                quantity = self.random.randint(1, 30)
                reference = f"DEL-{delivery_number}"

                with self.subTest(
                    iteration = iteration,
                    delivery = delivery_number,
                    quantity = quantity
                ):
                    if expected_stock + quantity <= 100:

                        self.manager.replenish_stock(
                            **self.make_delivery(
                                quantity = quantity,
                                delivery_reference = reference
                            )
                        )

                        expected_stock += quantity
                        expected_deliveries += 1

                    else:
                        self.assert_rejected(
                            "Maximum stock capacity exceeded",
                            quantity = quantity,
                            delivery_reference = reference
                        )

                    self.assertEqual(
                        self.catalogue.get_product(self.barcode).stock,
                        expected_stock
                    )

                    self.assertEqual(
                        len(self.catalogue.get_replenishment_history()),
                        expected_deliveries
                    )

    def test_rt07_random_duplicate_deliveries(self):
        # randomly generated references cannot be processed twice
        for _ in range(self.iterations):

            self.create_inventory(100)

            reference = f"DEL-{self.random.randint(1, 999999)}"

            self.manager.replenish_stock(
                **self.make_delivery(delivery_reference = reference)
            )

            with self.subTest(reference = reference):
                self.assert_rejected(
                    "Duplicate delivery reference",
                    delivery_reference = reference
                )


if __name__ == "__main__":
    unittest.main()