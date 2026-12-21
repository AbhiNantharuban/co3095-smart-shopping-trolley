# INV-02 - Controlled Product Information Updates
# Black-box testing - Category Partition Testing
# Abhinajan (an414)

import unittest
from source.inventory.catalogue import ProductCatalogue


class TestProductUpdatesCP(unittest.TestCase):

    def prepare(self):
        self.catalogue = ProductCatalogue()
        self.barcode = "1234567890123"

        return self.catalogue.register_product(
            self.barcode, "Milk", "dairy", "1.50", 100, True, True
        )

    def test_valid_combinations(self):
        # combine editable fields with different product characteristics
        cases = [
            {"name": "Fresh Milk", "price": "2.00"},
            {"category": "drinks", "max_stock": 50},
            {"is_perishable": False, "expiry_required": False},
            {"barcode": "12345678", "active": False},
            {"name": " Organic Milk ", "category": "DAIRY", "max_stock": 1}
        ]

        for changes in cases:
            with self.subTest(changes = changes):
                original = self.prepare()

                updated = self.catalogue.update_product(
                    self.barcode, **changes
                )

                self.assertEqual(updated.stock, original.stock)
                self.assertEqual(len(self.catalogue), 1)

                record = self.catalogue.get_update_history()[-1]

                self.assertEqual(record.before, original)
                self.assertEqual(record.after, updated)

    def test_invalid_combinations(self):
        # an invalid field must prevent the entire update
        cases = [
            {"name": "Fresh Milk", "price": 0},
            {"category": "unknown", "max_stock": 50},
            {"is_perishable": True, "expiry_required": False},
            {"name": "Fresh Milk", "stock": 10},
            {"barcode": "invalid", "active": False}
        ]

        for changes in cases:
            with self.subTest(changes = changes):
                original = self.prepare()

                with self.assertRaises(ValueError):
                    self.catalogue.update_product(self.barcode, **changes)

                self.assertEqual(
                    self.catalogue.get_product(self.barcode), original
                )
                self.assertEqual(len(self.catalogue.get_update_history()), 0)

    def test_duplicate_barcode_combination(self):
        original = self.prepare()

        other = self.catalogue.register_product(
            "1234567890124", "Rice", "pantry", "2.00", 50, False, False
        )

        with self.assertRaises(ValueError):
            self.catalogue.update_product(
                self.barcode, barcode = other.barcode, price = "3.00"
            )

        self.assertEqual(
            self.catalogue.get_product(self.barcode), original
        )
        self.assertEqual(self.catalogue.get_product(other.barcode), other)
        self.assertEqual(len(self.catalogue.get_update_history()), 0)


if __name__ == "__main__":
    unittest.main()