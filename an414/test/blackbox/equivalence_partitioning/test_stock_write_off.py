# INV-07 - Damaged Stock Processing and Write Offs
# Black-box testing - Equivalence Partitioning
# Abhinajan (an414)

import unittest
from dataclasses import replace
from datetime import date, timedelta
from decimal import Decimal

from source.inventory.catalogue import ProductCatalogue
from source.inventory.stock import StockManager
from source.inventory.stock_analysis import StockAnalysis


class TestStockWriteOffEP(unittest.TestCase):

    def setUp(self):
        self.catalogue = ProductCatalogue()
        self.manager = StockManager(self.catalogue)
        self.analysis = StockAnalysis(self.catalogue)

        self.barcode = "1234567890123"
        self.expiry = date.today() + timedelta(days=7)

        self.catalogue.register_product(
            self.barcode, "Milk", "dairy",
            1.50, 100, True, True
        )

        self.manager.replenish_stock(
            self.barcode, 20, "Supplier",
            "DEL-001", "BATCH-001", self.expiry
        )

        self.request = {
            "barcode": self.barcode,
            "batch_id": "BATCH-001",
            "delivery_reference": "DEL-001",
            "quantity": 5,
            "reason": "damaged",
            "write_off_reference": "WO-001"
        }

    def assert_rejected(self, message, **changes):
        product = self.catalogue.get_product(self.barcode)
        batches = self.catalogue.get_batches(self.barcode)
        reservations = self.catalogue.get_reservations(self.barcode)
        history = self.catalogue.get_write_off_history()
        deliveries = self.catalogue.get_replenishment_history()

        request = self.request.copy()
        request.update(changes)

        with self.assertRaisesRegex(ValueError, message):
            self.manager.write_off_stock(**request)

        self.assertEqual(
            self.catalogue.get_product(self.barcode), product
        )
        self.assertEqual(
            self.catalogue.get_batches(self.barcode), batches
        )
        self.assertEqual(
            self.catalogue.get_reservations(self.barcode),
            reservations
        )
        self.assertEqual(
            self.catalogue.get_write_off_history(), history
        )
        self.assertEqual(
            self.catalogue.get_replenishment_history(), deliveries
        )

    def test_ep01_successful_write_off(self):
        record = self.manager.write_off_stock(**self.request)

        self.assertEqual(record.stock_before, 20)
        self.assertEqual(record.stock_after, 15)
        self.assertEqual(record.financial_value, Decimal("7.50"))

        self.assertEqual(
            self.manager.get_available_stock(self.barcode), 15
        )

        self.assertEqual(
            self.catalogue.get_write_off_history(), (record,)
        )

        report = self.analysis.get_stock_availability(self.barcode)
        self.assertEqual(report.physical_stock, 15)

    def test_ep02_invalid_identifiers(self):
        self.assert_rejected(
            "Product not found", barcode="9999999999999"
        )

        self.assert_rejected(
            "Invalid product barcode", barcode=None
        )

        for identifier in ["", None, "BATCH@001"]:
            self.assert_rejected(
                "Invalid batch identifier", batch_id=identifier
            )

        self.assert_rejected(
            "Batch not found", batch_id="UNKNOWN"
        )

        self.assert_rejected(
            "Invalid delivery reference", delivery_reference=""
        )

    def test_ep03_invalid_quantity_reason_and_reference(self):
        for quantity in [-1, 0, True, 2.5, "5"]:
            self.assert_rejected(
                "Quantity must be a positive integer",
                quantity=quantity
            )

        for reason in ["", None, "unknown", 123]:
            self.assert_rejected(
                "Invalid write-off reason", reason=reason
            )

        for reference in ["", "   ", None, 123]:
            self.assert_rejected(
                "Invalid write-off reference",
                write_off_reference=reference
            )

    def test_ep04_duplicate_transaction(self):
        self.manager.write_off_stock(**self.request)

        self.assert_rejected(
            "Duplicate write-off reference",
            write_off_reference=" WO-001 "
        )

    def test_ep05_physical_and_reserved_stock(self):
        self.assert_rejected(
            "Write-off exceeds physical stock", quantity=21
        )

        self.manager.reserve_stock(
            self.barcode, "TROLLEY-01", 6
        )

        self.assert_rejected(
            "Write-off conflicts with reserved stock",
            quantity=15
        )

        self.request["quantity"] = 14
        self.manager.write_off_stock(**self.request)

        product = self.catalogue.get_product(self.barcode)

        self.assertEqual(product.stock, 6)
        self.assertEqual(product.reserved_stock, 6)
        self.assertEqual(
            self.manager.get_available_stock(self.barcode), 0
        )

    def test_ep06_previously_damaged_stock(self):
        self.catalogue._batches["DEL-001"] = replace(
            self.catalogue._batches["DEL-001"],
            damaged_quantity=8
        )

        self.request["quantity"] = 3
        self.manager.write_off_stock(**self.request)

        batch = self.catalogue.get_batches(self.barcode)[0]

        self.assertEqual(batch.quantity, 17)
        self.assertEqual(batch.damaged_quantity, 5)

        self.assertEqual(
            self.manager.get_available_stock(self.barcode), 12
        )

    def test_ep07_repeated_batch_identifier(self):
        self.manager.replenish_stock(
            self.barcode, 10, "Supplier",
            "DEL-002", "BATCH-001", self.expiry
        )

        self.request["delivery_reference"] = "DEL-002"

        self.manager.write_off_stock(**self.request)

        batches = {
            batch.delivery_reference: batch.quantity
            for batch in self.catalogue.get_batches(self.barcode)
        }

        self.assertEqual(
            batches, {"DEL-001": 20, "DEL-002": 5}
        )

    def test_ep08_full_inactive_stock_write_off(self):
        self.catalogue.update_product(self.barcode, active=False)

        self.request["quantity"] = 20
        self.manager.write_off_stock(**self.request)

        self.assertEqual(
            self.catalogue.get_product(self.barcode).stock, 0
        )


if __name__ == "__main__":
    unittest.main()