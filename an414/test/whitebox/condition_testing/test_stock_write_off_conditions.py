# INV-07 - Damaged Stock Processing and Write Offs
# White-box testing - Condition Testing
# Abhinajan (an414)

import unittest
from datetime import date, timedelta

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager


class TestStockWriteOffConditions(unittest.TestCase):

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
            "quantity": 5,
            "reason": "damaged",
            "write_off_reference": "WO-001"
        }

    def assert_rejected(self, field, values):
        for value in values:
            with self.subTest(field=field, value=value):
                details = self.details.copy()
                details[field] = value

                with self.assertRaises(ValueError):
                    self.manager.write_off_stock(**details)

    def test_ct01_identifier_conditions(self):
        self.assert_rejected("barcode", [None, "9999999999999"])
        self.assert_rejected("batch_id", [None, "", "BATCH@001"])
        self.assert_rejected("delivery_reference", [None, "", "UNKNOWN"])

    def test_ct02_quantity_conditions(self):
        self.assert_rejected("quantity", [True, 2.5, "5", 0, -1])

    def test_ct03_reason_and_reference_conditions(self):
        self.assert_rejected("reason", [None, "", "unknown"])
        self.assert_rejected("write_off_reference", [None, "", "   "])

    def test_ct04_valid_conditions(self):
        record = self.manager.write_off_stock(**self.details)
        self.assertEqual(record.quantity, 5)
        self.assertEqual(record.stock_after, 15)


if __name__ == "__main__":
    unittest.main()