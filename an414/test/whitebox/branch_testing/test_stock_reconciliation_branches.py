# INV-08 - Inventory Discrepancy Reconciliation
# White-box testing - Branch Testing
# Abhinajan (an414)

import unittest
from dataclasses import replace
from datetime import date, timedelta

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager


class TestStockReconciliationBranches(unittest.TestCase):

    def setUp(self):
        self.catalogue = ProductCatalogue()
        self.manager = StockManager(self.catalogue)
        self.barcode = "1234567890123"

        self.catalogue.register_product(
            self.barcode, "Milk", "dairy", 1.50, 100, True, True
        )

        self.manager.replenish_stock(
            self.barcode, 20, "Supplier", "DEL-001",
            "BATCH-001", date.today() + timedelta(days=7)
        )

    def reconcile(self, count, approved=False):
        return self.manager.reconcile_stock(
            self.barcode, "BATCH-001", "DEL-001",
            count, approved=approved
        )

    def test_br01_approval_branches(self):
        with self.assertRaisesRegex(ValueError, "requires approval"):
            self.reconcile(10)

        record = self.reconcile(10, True)
        self.assertEqual(record.status, "SHORTAGE")

    def test_br02_reserved_and_damaged_branches(self):
        self.manager.reserve_stock(self.barcode, "TROLLEY-01", 6)

        batch = self.catalogue.get_batches(self.barcode)[0]
        self.catalogue._batches["DEL-001"] = replace(
            batch, damaged_quantity=2
        )

        with self.assertRaisesRegex(ValueError, "conflicts"):
            self.reconcile(7, True)

        self.reconcile(8, True)
        self.assertEqual(self.manager.get_available_stock(self.barcode), 0)

    def test_br03_batch_selection_branches(self):
        self.manager.replenish_stock(
            self.barcode, 10, "Supplier", "DEL-002",
            "BATCH-001", date.today() + timedelta(days=7)
        )

        with self.assertRaisesRegex(ValueError, "Batch not found"):
            self.manager.reconcile_stock(
                self.barcode, "BATCH-001", "UNKNOWN", 10
            )

        self.manager.reconcile_stock(
            self.barcode, "BATCH-001", "DEL-002", 12
        )

        batches = self.catalogue.get_batches(self.barcode)
        self.assertEqual(batches[0].quantity, 20)
        self.assertEqual(batches[1].quantity, 12)

        self.assertEqual(
            self.catalogue.get_product(self.barcode).stock, 32
        )


if __name__ == "__main__":
    unittest.main()