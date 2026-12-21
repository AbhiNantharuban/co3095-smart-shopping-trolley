# INV-03 - Stock Replenishment and Capacity Validation
# White-box testing - Symbolic Execution
# Abhinajan (an414)

import unittest
from datetime import date, timedelta

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager


class TestStockReplenishmentSymbolic(unittest.TestCase):

    def setUp(self):
        # create products for the different symbolic paths
        self.catalogue = ProductCatalogue()
        self.manager = StockManager(self.catalogue)

        self.perishable = "1234567890123"
        self.non_perishable = "1234567890124"
        self.inactive = "1234567890125"
        self.expiry_required = "1234567890126"

        self.catalogue.register_product(
            self.perishable, "Milk", "dairy", "1.50", 100, True, True
        )

        self.catalogue.register_product(
            self.non_perishable, "Rice", "pantry", "2.50", 100, False, False
        )

        self.catalogue.register_product(
            self.inactive, "Bread", "bakery", "1.20", 100, True, True
        )

        self.catalogue.register_product(
            self.expiry_required, "Juice", "drinks", "2.00", 100, False, True
        )

        self.catalogue.update_product(self.inactive, active = False)

        self.future = date.today() + timedelta(days = 7)
        self.yesterday = date.today() - timedelta(days = 1)

        # establish existing stock S = 20 and capacity M = 100
        self.deliver(delivery_reference = "DEL-001")

    def deliver(self, **changes):
        # default values satisfy the successful path constraints
        details = {
            "barcode": self.perishable,
            "quantity": 20,
            "supplier": "Test Supplier",
            "delivery_reference": "DEL-002",
            "batch_id": "BATCH-002",
            "expiry_date": self.future
        }

        details.update(changes)

        return self.manager.replenish_stock(**details)

    def test_symbolic_rejection_paths(self):
        # concrete inputs derived from the rejected symbolic paths
        cases = [
            ("SE01", {"barcode": 123}, "Invalid product barcode"),
            ("SE02", {"barcode": "9999999999999"}, "Product not found"),
            ("SE03", {"barcode": self.inactive}, "inactive product"),
            ("SE04", {"quantity": 0}, "Quantity must be a positive integer"),
            ("SE05", {"quantity": 81}, "Maximum stock capacity exceeded"),
            ("SE06", {"supplier": ""}, "Invalid supplier information"),
            ("SE07", {"delivery_reference": ""}, "Invalid delivery reference"),
            ("SE08", {"delivery_reference": "DEL-001"}, "Duplicate delivery reference"),
            ("SE09", {"batch_id": "BATCH@1"}, "Invalid batch identifier"),
            ("SE10", {"expiry_date": None}, "Expiry date is required"),
            ("SE11", {"expiry_date": "invalid"}, "Invalid expiry date"),
            ("SE12", {"expiry_date": self.yesterday}, "Product batch has expired")
        ]

        barcodes = [
            self.perishable,
            self.non_perishable,
            self.inactive,
            self.expiry_required
        ]

        for path, changes, message in cases:
            with self.subTest(path = path):
                before = [self.catalogue.get_product(b) for b in barcodes]
                history = self.catalogue.get_replenishment_history()

                with self.assertRaisesRegex(ValueError, message):
                    self.deliver(**changes)

                # rejected paths must not change catalogue data
                after = [self.catalogue.get_product(b) for b in barcodes]

                self.assertEqual(before, after)
                self.assertEqual(
                    history, self.catalogue.get_replenishment_history()
                )

    def test_se13_valid_perishable_delivery(self):
        # S + Q <= M, therefore 20 + 80 <= 100
        record = self.deliver(quantity = 80)

        self.assertEqual(record.stock_before, 20)
        self.assertEqual(record.stock_after, 100)
        self.assertEqual(
            self.catalogue.get_product(self.perishable).stock, 100
        )

    def test_se14_non_perishable_without_expiry(self):
        # expiry is not required and no date is supplied
        record = self.deliver(
            barcode = self.non_perishable,
            expiry_date = None
        )

        self.assertEqual(record.stock_after, 20)
        self.assertIsNone(record.expiry_date)

    def test_se15_non_perishable_with_expiry(self):
        # expiry is optional but the supplied date is valid
        record = self.deliver(barcode = self.non_perishable)

        self.assertEqual(record.expiry_date, self.future)
        self.assertEqual(record.stock_after, 20)

    def test_se16_expiry_required_for_non_perishable(self):
        # P is false but R is true, so an expiry date is required
        with self.assertRaisesRegex(ValueError, "Expiry date is required"):
            self.deliver(
                barcode = self.expiry_required,
                expiry_date = None
            )

        self.assertEqual(
            self.catalogue.get_product(self.expiry_required).stock, 0
        )

    def test_se17_successful_delivery_record(self):
        # successful paths update both stock and delivery history
        self.assertFalse(
            self.catalogue.has_delivery_reference("DEL-002")
        )

        record = self.deliver()

        self.assertTrue(
            self.catalogue.has_delivery_reference("DEL-002")
        )

        self.assertEqual(
            self.catalogue.get_replenishment_history()[-1], record
        )

        self.assertEqual(record.stock_after, 40)


if __name__ == "__main__":
    unittest.main()