# INV-03 - Stock Replenishment and Capacity Validation
# White-box testing - Concolic Testing
# Abhinajan (an414)

import unittest
from datetime import date, timedelta

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager


class TestStockReplenishmentConcolic(unittest.TestCase):

    def prepare(self):
        # establish the same starting state for each execution
        self.catalogue = ProductCatalogue()
        self.manager = StockManager(self.catalogue)
        self.barcode = "1234567890123"

        self.catalogue.register_product(
            self.barcode, "Milk", "dairy", "1.50", 100, True, True
        )

        self.deliver(delivery_reference = "DEL-001")

    def deliver(self, **changes):
        details = {
            "barcode": self.barcode,
            "quantity": 20,
            "supplier": "Test Supplier",
            "delivery_reference": "DEL-002",
            "batch_id": "BATCH-002",
            "expiry_date": date.today() + timedelta(days = 7)
        }

        details.update(changes)

        return self.manager.replenish_stock(**details)

    def test_concolic_path_exploration(self):
        self.prepare()

        # execute the initial concrete input
        product = self.catalogue.get_product(self.barcode)
        seed = self.deliver()

        self.assertEqual(seed.stock_after, 40)

        # derive alternative inputs from the observed execution
        stock = seed.stock_before
        capacity = product.max_stock

        # negate individual conditions on the successful path
        cases = [
            ("CT01", {"quantity": 0}, "Quantity must be a positive integer"),
            ("CT02", {"quantity": capacity - stock + 1},
             "Maximum stock capacity exceeded"),
            ("CT03", {"supplier": ""}, "Invalid supplier information"),
            ("CT04", {"delivery_reference": ""},
             "Invalid delivery reference"),
            ("CT05", {"delivery_reference": "DEL-001"},
             "Duplicate delivery reference"),
            ("CT06", {"batch_id": "BATCH@"}, "Invalid batch identifier"),
            ("CT07", {"expiry_date": None}, "Expiry date is required"),
            ("CT08", {"expiry_date": "invalid"}, "Invalid expiry date"),
            ("CT09", {"expiry_date": date.today() - timedelta(days = 1)},
             "Product batch has expired"),
            ("CT10", {"barcode": 123}, "Invalid product barcode"),
            ("CT11", {"barcode": "9999999999999"}, "Product not found")
        ]

        for path, changes, message in cases:
            with self.subTest(path = path):
                self.prepare()

                before = self.catalogue.get_product(self.barcode)
                history = self.catalogue.get_replenishment_history()

                with self.assertRaisesRegex(ValueError, message):
                    self.deliver(**changes)

                # confirm the rejected execution leaves stock unchanged
                self.assertEqual(
                    self.catalogue.get_product(self.barcode), before
                )
                self.assertEqual(
                    self.catalogue.get_replenishment_history(), history
                )

    def test_concolic_capacity_boundary(self):
        self.prepare()

        # observe a successful execution
        product = self.catalogue.get_product(self.barcode)
        seed = self.deliver()

        # solve S + Q = M using the observed starting stock
        quantity = product.max_stock - seed.stock_before

        self.prepare()
        record = self.deliver(quantity = quantity)

        self.assertEqual(record.stock_after, product.max_stock)

    def test_concolic_inactive_product(self):
        self.prepare()

        # successful execution with an active product
        self.deliver()

        # negate the active product condition
        self.prepare()
        self.catalogue.update_product(self.barcode, active = False)

        with self.assertRaisesRegex(ValueError, "inactive product"):
            self.deliver()

    def test_concolic_optional_expiry(self):
        self.prepare()

        barcode = "1234567890124"

        self.catalogue.register_product(
            barcode, "Rice", "pantry", "2.50", 100, False, False
        )

        # initial execution without an optional expiry date
        seed = self.deliver(
            barcode = barcode,
            expiry_date = None
        )

        self.assertIsNone(seed.expiry_date)

        # explore the alternative path with an expiry date
        record = self.deliver(
            barcode = barcode,
            delivery_reference = "DEL-003",
            expiry_date = date.today() + timedelta(days = 7)
        )

        self.assertEqual(record.stock_after, 40)
        self.assertIsNotNone(record.expiry_date)


if __name__ == "__main__":
    unittest.main()