# INV-04 - Batch-Level Inventory Tracking
# Black-box testing - Equivalence Partitioning and Regression
# Abhinajan (an414)

import unittest
from datetime import date, timedelta

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager


class TestBatchTracking(unittest.TestCase):

    def setUp(self):
        # initialise the catalogue and stock manager
        self.catalogue = ProductCatalogue()
        self.manager = StockManager(self.catalogue)

        self.barcode = "1234567890123"
        self.dry_barcode = "9876543210987"

        # register a perishable product
        self.catalogue.register_product(
            self.barcode, "Milk", "dairy",
            1.50, 100, True, True
        )

        # register a non-perishable product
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

    def test_ep01_perishable_batch_created(self):
        # valid perishable delivery creates a batch
        record = self.manager.replenish_stock(**self.delivery)

        batches = self.catalogue.get_batches(self.barcode)

        self.assertEqual(len(batches), 1)

        batch = batches[0]

        self.assertEqual(batch.barcode, self.barcode)
        self.assertEqual(batch.quantity, 20)
        self.assertEqual(batch.batch_id, "BATCH-001")
        self.assertEqual(batch.delivery_reference, "DEL-001")
        self.assertEqual(batch.expiry_date, record.expiry_date)
        self.assertEqual(batch.received_at, record.received_at)
        self.assertEqual(batch.reserved_quantity, 0)
        self.assertEqual(batch.damaged_quantity, 0)

    def test_ep02_non_perishable_batch_created(self):
        # non-perishable stock does not require an expiry date
        self.delivery["barcode"] = self.dry_barcode
        self.delivery["expiry_date"] = None

        self.manager.replenish_stock(**self.delivery)

        batches = self.catalogue.get_batches(self.dry_barcode)

        self.assertEqual(len(batches), 1)
        self.assertEqual(batches[0].quantity, 20)
        self.assertIsNone(batches[0].expiry_date)

    def test_ep03_multiple_deliveries(self):
        # separate deliveries must not overwrite existing batches
        self.manager.replenish_stock(**self.delivery)

        self.delivery["delivery_reference"] = "DEL-002"
        self.delivery["quantity"] = 30

        self.manager.replenish_stock(**self.delivery)

        batches = self.catalogue.get_batches(self.barcode)

        self.assertEqual(len(batches), 2)

        self.assertEqual(
            sum(batch.quantity for batch in batches),
            50
        )

        self.assertEqual(
            self.catalogue.get_product(self.barcode).stock,
            50
        )

    def test_ep04_failed_delivery_preserves_batches(self):
        # duplicate delivery must not change existing inventory
        self.manager.replenish_stock(**self.delivery)

        batches_before = self.catalogue.get_batches(self.barcode)
        product_before = self.catalogue.get_product(self.barcode)
        history_before = self.catalogue.get_replenishment_history()

        with self.assertRaisesRegex(
            ValueError, "Duplicate delivery reference"
        ):
            self.manager.replenish_stock(**self.delivery)

        self.assertEqual(
            self.catalogue.get_batches(self.barcode),
            batches_before
        )

        self.assertEqual(
            self.catalogue.get_product(self.barcode),
            product_before
        )

        self.assertEqual(
            self.catalogue.get_replenishment_history(),
            history_before
        )

    def test_ep05_barcode_update_preserves_batches(self):
        # changing a barcode must preserve associated inventory
        record = self.manager.replenish_stock(**self.delivery)

        new_barcode = "1234567890124"

        self.catalogue.update_product(
            self.barcode,
            barcode = new_barcode
        )

        batches = self.catalogue.get_batches(new_barcode)

        self.assertEqual(len(batches), 1)
        self.assertEqual(batches[0].barcode, new_barcode)
        self.assertEqual(batches[0].quantity, 20)

        # historical delivery records must remain unchanged
        self.assertEqual(
            self.catalogue.get_replenishment_history(),
            (record,)
        )

        with self.assertRaisesRegex(ValueError, "Product not found"):
            self.catalogue.get_batches(self.barcode)

    def test_ep06_invalid_product_identifier(self):
        # reject unknown barcodes and invalid barcode types
        for barcode in ["9999999999999", 123, None, ""]:
            with self.subTest(barcode = barcode):
                with self.assertRaisesRegex(
                    ValueError, "Product not found"
                ):
                    self.catalogue.get_batches(barcode)


if __name__ == "__main__":
    unittest.main()