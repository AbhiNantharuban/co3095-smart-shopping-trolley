# test_stock_replenishment_branches.py
# INV-03 - Stock Replenishment and Capacity Validation
# White-box testing - Branch Testing
# Abhinajan (an414)

import unittest
from datetime import date, timedelta

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager


class TestStockReplenishmentBranches(unittest.TestCase):

    def setUp(self):
        self.catalogue = ProductCatalogue()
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

        self.manager = StockManager(self.catalogue)

        self.delivery = {
            "barcode": self.barcode,
            "quantity": 20,
            "supplier": "Test Supplier",
            "delivery_reference": "DEL-001",
            "batch_id": "BATCH-001",
            "expiry_date": date.today() + timedelta(days = 7)
        }

    def assert_accepted(self, **changes):
        # execute the successful branch and verify stock changes
        delivery = self.delivery.copy()
        delivery.update(changes)

        before = self.catalogue.get_product(delivery["barcode"])
        history = self.catalogue.get_replenishment_history()

        record = self.manager.replenish_stock(**delivery)

        expected = before.stock + delivery["quantity"]

        self.assertEqual(record.stock_after, expected)

        self.assertEqual(
            self.catalogue.get_product(delivery["barcode"]).stock,
            expected
        )

        self.assertEqual(
            self.catalogue.get_replenishment_history(),
            history + (record,)
        )

    def assert_rejected(self, message, **changes):
        # execute the rejection branch and verify unchanged state
        before = self.catalogue.get_product(self.barcode)
        dry_before = self.catalogue.get_product(self.dry_barcode)
        history = self.catalogue.get_replenishment_history()

        delivery = self.delivery.copy()
        delivery.update(changes)

        with self.assertRaisesRegex(ValueError, message):
            self.manager.replenish_stock(**delivery)

        self.assertEqual(
            self.catalogue.get_product(self.barcode), before
        )

        self.assertEqual(
            self.catalogue.get_product(self.dry_barcode), dry_before
        )

        self.assertEqual(
            self.catalogue.get_replenishment_history(), history
        )

    def test_br01_barcode_type_branches(self):
        # invalid barcode type - true branch
        self.assert_rejected(
            "Invalid product barcode",
            barcode = 123
        )

        # valid barcode type - false branch
        self.assert_accepted()

    def test_br02_product_lookup_paths(self):
        # exception path - product does not exist
        self.assert_rejected(
            "Product not found",
            barcode = "9999999999999"
        )

        # normal path - product exists
        self.assert_accepted()

    def test_br03_active_status_branches(self):
        # inactive product - rejection branch
        self.catalogue.update_product(
            self.barcode, active = False
        )

        self.assert_rejected(
            "Cannot replenish an inactive product"
        )

        # active product - successful branch
        self.catalogue.update_product(
            self.barcode, active = True
        )

        self.assert_accepted()

    def test_br04_quantity_branches(self):
        # invalid quantity - rejection branch
        self.assert_rejected(
            "Quantity must be a positive integer",
            quantity = 0
        )

        # valid quantity - continue execution
        self.assert_accepted(quantity = 1)

    def test_br05_capacity_branches(self):
        # capacity exceeded - true branch
        self.assert_rejected(
            "Maximum stock capacity exceeded",
            quantity = 101
        )

        # capacity not exceeded - false branch
        self.assert_accepted(quantity = 100)

    def test_br06_supplier_branches(self):
        self.assert_rejected(
            "Invalid supplier information",
            supplier = ""
        )

        self.assert_accepted()

    def test_br07_delivery_reference_branches(self):
        self.assert_rejected(
            "Invalid delivery reference",
            delivery_reference = ""
        )

        self.assert_accepted()

    def test_br08_duplicate_delivery_branches(self):
        # new reference - false branch
        self.assert_accepted()

        # existing reference - true branch
        self.assert_rejected(
            "Duplicate delivery reference"
        )

        # another unique reference - successful branch
        self.assert_accepted(
            delivery_reference = "DEL-002"
        )

    def test_br09_batch_identifier_branches(self):
        self.assert_rejected(
            "Invalid batch identifier",
            batch_id = "@INVALID"
        )

        self.assert_accepted()

    def test_br10_required_expiry_branches(self):
        # expiry required but missing
        self.assert_rejected(
            "Expiry date is required",
            expiry_date = None
        )

        # expiry required and supplied
        self.assert_accepted()

    def test_br11_optional_expiry_branches(self):
        # expiry not required and not supplied
        self.assert_accepted(
            barcode = self.dry_barcode,
            expiry_date = None
        )

        # expiry not required but supplied
        self.assert_accepted(
            barcode = self.dry_barcode,
            delivery_reference = "DEL-002"
        )

    def test_br12_expiry_type_branches(self):
        self.assert_rejected(
            "Invalid expiry date",
            expiry_date = "invalid"
        )

        self.assert_accepted()

    def test_br13_expired_date_branches(self):
        # expiry date is before today's date
        self.assert_rejected(
            "Product batch has expired",
            expiry_date = date.today() - timedelta(days = 1)
        )

        # expiry date is not before today's date
        self.assert_accepted(
            expiry_date = date.today()
        )


if __name__ == "__main__":
    unittest.main()