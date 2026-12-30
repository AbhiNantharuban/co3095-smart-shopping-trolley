# INV-04 - Stock Availability Management
# White-box testing - Branch Testing
# Abhinajan (an414)

import unittest
from dataclasses import replace
from datetime import date, timedelta
from unittest.mock import patch

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager


class TestStockAvailabilityBranches(unittest.TestCase):

    def setUp(self):
        self.catalogue = ProductCatalogue()
        self.manager = StockManager(self.catalogue)

        self.barcode = "1234567890123"
        self.dry_barcode = "9876543210987"

        self.catalogue.register_product(
            self.barcode, "Milk", "dairy",
            1.50, 100, True, True
        )

        self.catalogue.register_product(
            self.dry_barcode, "Rice", "pantry",
            2.50, 100, False, False
        )

        self.delivery = {
            "barcode": self.barcode,
            "quantity": 20,
            "supplier": "Test Supplier",
            "delivery_reference": "DEL-001",
            "batch_id": "BATCH-001",
            "expiry_date": date.today() + timedelta(days = 7)
        }

    def test_br01_no_available_batches(self):
        # product has no stock
        self.assertEqual(
            self.manager.get_available_stock(self.barcode),
            0
        )

    def test_br02_multiple_available_batches(self):
        # available quantities are combined across batches
        self.manager.replenish_stock(**self.delivery)

        self.delivery["delivery_reference"] = "DEL-002"
        self.delivery["quantity"] = 30

        self.manager.replenish_stock(**self.delivery)

        self.assertEqual(
            self.manager.get_available_stock(self.barcode),
            50
        )

    def test_br03_inactive_product(self):
        # inactive products must return zero availability
        self.manager.replenish_stock(**self.delivery)

        self.catalogue.update_product(
            self.barcode,
            active = False
        )

        self.assertEqual(
            self.manager.get_available_stock(self.barcode),
            0
        )

    def test_br04_invalid_product_identifier(self):
        # invalid barcode type
        with self.assertRaisesRegex(
            ValueError, "Invalid product barcode"
        ):
            self.manager.get_available_stock(123)

        # valid barcode type but unknown product
        with self.assertRaisesRegex(
            ValueError, "Product not found"
        ):
            self.manager.get_available_stock("9999999999999")

    def test_br05_expiry_date_boundary(self):
        # simulate stock reaching and passing its expiry date
        self.manager.replenish_stock(**self.delivery)

        expiry = self.delivery["expiry_date"]

        with patch("source.inventory.stock.date") as mock_date:

            mock_date.today.return_value = expiry

            self.assertEqual(
                self.manager.get_available_stock(self.barcode),
                20
            )

            mock_date.today.return_value = (
                expiry + timedelta(days = 1)
            )

            self.assertEqual(
                self.manager.get_available_stock(self.barcode),
                0
            )

    def test_br06_reserved_and_damaged_stock(self):
        # simulate a batch containing reserved and damaged stock
        self.manager.replenish_stock(**self.delivery)

        batch = self.catalogue.get_batches(self.barcode)[0]

        modified = replace(
            batch,
            reserved_quantity = 5,
            damaged_quantity = 2
        )

        with patch.object(
            self.catalogue,
            "get_batches",
            return_value = (modified,)
        ):
            self.assertEqual(
                self.manager.get_available_stock(self.barcode),
                13
            )

    def test_br07_non_perishable_without_expiry(self):
        # non-perishable stock is eligible without an expiry date
        self.delivery["barcode"] = self.dry_barcode
        self.delivery["expiry_date"] = None

        self.manager.replenish_stock(**self.delivery)

        self.assertEqual(
            self.manager.get_available_stock(self.dry_barcode),
            20
        )

    def test_br08_missing_required_expiry(self):
        # exclude existing batches missing a newly required expiry
        self.delivery["barcode"] = self.dry_barcode
        self.delivery["expiry_date"] = None

        self.manager.replenish_stock(**self.delivery)

        self.catalogue.update_product(
            self.dry_barcode,
            expiry_required = True
        )

        self.assertEqual(
            self.manager.get_available_stock(self.dry_barcode),
            0
        )


if __name__ == "__main__":
    unittest.main()