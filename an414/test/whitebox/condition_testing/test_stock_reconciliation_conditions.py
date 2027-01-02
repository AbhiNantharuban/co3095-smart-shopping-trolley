# INV-08 - Inventory Discrepancy Reconciliation
# White-box testing - Condition Testing
# Abhinajan (an414)

import unittest
from datetime import date, timedelta

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager


class TestStockReconciliationConditions(unittest.TestCase):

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

    def assert_rejected(self, field, values):
        for value in values:
            with self.subTest(field=field, value=value):
                details = self.details.copy()
                details[field] = value

                with self.assertRaises(ValueError):
                    self.manager.reconcile_stock(**details)

    def test_ct01_identifier_conditions(self):
        self.assert_rejected("barcode", [None, "9999999999999"])
        self.assert_rejected("batch_id", [None, "", "BATCH@001"])
        self.assert_rejected("delivery_reference", [None, "", "   "])

    def test_ct02_count_conditions(self):
        self.assert_rejected("physical_count", [-1, True, 2.5, None])
        self.assert_rejected("approval_threshold", [-1, True, "5"])
        self.assert_rejected("approved", [None, 1, "yes"])

    def test_ct03_approval_conditions(self):
        for count, approved, success in [
            (15, False, True),
            (14, False, False),
            (14, True, True),
            (15, True, True)
        ]:
            with self.subTest(count=count, approved=approved):
                self.setUp()

                details = self.details.copy()
                details["physical_count"] = count
                details["approved"] = approved

                if success:
                    record = self.manager.reconcile_stock(**details)
                    self.assertEqual(record.stock_after, count)
                else:
                    with self.assertRaises(ValueError):
                        self.manager.reconcile_stock(**details)


if __name__ == "__main__":
    unittest.main()