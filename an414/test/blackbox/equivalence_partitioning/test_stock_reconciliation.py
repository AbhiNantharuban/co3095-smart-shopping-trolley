# INV-08 - Inventory Discrepancy Reconciliation
# Black-box testing - Equivalence Partitioning
# Abhinajan (an414)

import unittest
from decimal import Decimal
from datetime import date, timedelta

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager


class TestStockReconciliationEP(unittest.TestCase):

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

        self.details = {
            "barcode": self.barcode,
            "batch_id": "BATCH-001",
            "delivery_reference": "DEL-001",
            "physical_count": 20
        }

    def reconcile(self, **changes):
        details = self.details.copy()
        details.update(changes)
        return self.manager.reconcile_stock(**details)

    def assert_rejected(self, **changes):
        before = self.catalogue.get_product(self.barcode)
        batches = self.catalogue.get_batches(self.barcode)
        history = self.catalogue.get_reconciliation_history()

        with self.assertRaises(ValueError):
            self.reconcile(**changes)

        self.assertEqual(
            self.catalogue.get_product(self.barcode), before
        )
        self.assertEqual(self.catalogue.get_batches(self.barcode), batches)
        self.assertEqual(self.catalogue.get_reconciliation_history(), history)

    def test_ep01_matching_stock(self):
        record = self.reconcile()
        self.assertEqual(record.status, "MATCHED")
        self.assertEqual(record.discrepancy, 0)

    def test_ep02_shortage(self):
        record = self.reconcile(physical_count=15)
        self.assertEqual(record.status, "SHORTAGE")
        self.assertEqual(record.discrepancy, -5)
        self.assertEqual(record.financial_value, Decimal("-7.50"))
        self.assertEqual(record.stock_after, 15)

    def test_ep03_surplus(self):
        record = self.reconcile(physical_count=25)
        self.assertEqual(record.status, "SURPLUS")
        self.assertEqual(record.discrepancy, 5)
        self.assertEqual(record.financial_value, Decimal("7.50"))
        self.assertEqual(record.stock_after, 25)

    def test_ep04_approval_required(self):
        self.assert_rejected(physical_count=14)
        self.assert_rejected(physical_count=26)

        record = self.reconcile(physical_count=14, approved=True)
        self.assertEqual(record.stock_after, 14)
        self.assertTrue(record.approved)

    def test_ep05_invalid_identifiers(self):
        self.assert_rejected(barcode="9999999999999")
        self.assert_rejected(batch_id="INVALID")
        self.assert_rejected(batch_id="BATCH@001")
        self.assert_rejected(delivery_reference="UNKNOWN")

    def test_ep06_invalid_inputs(self):
        for count in [-1, 2.5, True, "20", None]:
            with self.subTest(count=count):
                self.assert_rejected(physical_count=count)

        self.assert_rejected(approval_threshold=-1)
        self.assert_rejected(approval_threshold=2.5)
        self.assert_rejected(approved="yes")

    def test_ep07_reserved_stock_and_capacity(self):
        self.manager.reserve_stock(self.barcode, "TROLLEY-01", 6)

        self.assert_rejected(physical_count=5, approved=True)
        self.assert_rejected(physical_count=101, approved=True)

        record = self.reconcile(physical_count=6, approved=True)
        self.assertEqual(record.stock_after, 6)
        self.assertEqual(self.manager.get_available_stock(self.barcode), 0)

    def test_ep08_reconciliation_history(self):
        first = self.reconcile(physical_count=18)
        second = self.reconcile(physical_count=21)

        self.assertEqual(second.recorded_quantity, 18)
        self.assertEqual(second.physical_count, 21)
        self.assertEqual(second.stock_before, 18)
        self.assertEqual(second.stock_after, 21)

        self.assertEqual(
            self.catalogue.get_reconciliation_history(), (first, second)
        )


if __name__ == "__main__":
    unittest.main()