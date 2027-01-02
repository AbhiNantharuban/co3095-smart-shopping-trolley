
"""Boundary value analysis tests for BPP-01.

User Story: Basket Management and Product Scanning
Testing Technique: Black-box Boundary Value Analysis
Written by Delix Chacko (dc459)
"""

import unittest

from source.basket.basket import Basket


class TestBPP01BoundaryValueAnalysis(unittest.TestCase):
    """Test boundaries for quantity and stock restrictions."""

    def setUp(self):
        """Create fresh product data before each test."""

        self.catalogue = {
            "5001234567890": {
                "name": "Milk",
                "unit_price": "1.50",
                "stock": 20,
                "max_quantity": 5,
                "available": True
            },
            "5001234567891": {
                "name": "Bread",
                "unit_price": "1.20",
                "stock": 3,
                "max_quantity": 10,
                "available": True
            },
            "5001234567892": {
                "name": "Eggs",
                "unit_price": "2.50",
                "stock": 0,
                "max_quantity": 5,
                "available": True
            }
        }

        self.basket = Basket(self.catalogue)

    def assert_accepted(self, barcode, quantity, expected_quantity):
        """Verify successful addition and resulting quantity."""

        result = self.basket.add_product(barcode, quantity)

        self.assertTrue(result["success"])
        self.assertEqual(
            result["product"]["quantity"], expected_quantity
        )
        self.assertEqual(
            self.basket.get_items()[barcode]["quantity"],
            expected_quantity
        )

    def assert_rejected(self, barcode, quantity, expected_message):
        """Verify rejection without modifying the basket."""

        before = self.basket.get_items()

        result = self.basket.add_product(barcode, quantity)

        self.assertFalse(result["success"])
        self.assertEqual(result["message"], expected_message)
        self.assertIsNone(result["product"])
        self.assertEqual(self.basket.get_items(), before)

    def test_bva01_below_minimum(self):
        """BVA-01: Quantity below minimum is rejected."""

        self.assert_rejected(
            "5001234567890", 0,
            "Quantity must be a positive integer."
        )

    def test_bva02_at_minimum(self):
        """BVA-02: Minimum permitted quantity is accepted."""

        self.assert_accepted("5001234567890", 1, 1)

    def test_bva03_above_minimum(self):
        """BVA-03: Quantity above minimum is accepted."""

        self.assert_accepted("5001234567890", 2, 2)

    def test_bva04_below_maximum(self):
        """BVA-04: Quantity below maximum is accepted."""

        self.assert_accepted("5001234567890", 4, 4)

    def test_bva05_at_maximum(self):
        """BVA-05: Maximum permitted quantity is accepted."""

        self.assert_accepted("5001234567890", 5, 5)

    def test_bva06_above_maximum(self):
        """BVA-06: Quantity above maximum is rejected."""

        self.assert_rejected(
            "5001234567890", 6,
            "Maximum quantity exceeded."
        )

    def test_bva07_below_stock_limit(self):
        """BVA-07: Quantity below available stock is accepted."""

        self.assert_accepted("5001234567891", 2, 2)

    def test_bva08_at_stock_limit(self):
        """BVA-08: Quantity equal to available stock is accepted."""

        self.assert_accepted("5001234567891", 3, 3)

    def test_bva09_above_stock_limit(self):
        """BVA-09: Quantity above available stock is rejected."""

        self.assert_rejected(
            "5001234567891", 4,
            "Insufficient product stock."
        )

    def test_bva10_zero_stock(self):
        """BVA-10: Product with zero stock is rejected."""

        self.assert_rejected(
            "5001234567892", 1,
            "Product is unavailable."
        )

    def test_bva11_repeated_scan_at_maximum(self):
        """BVA-11: Repeated scans can reach maximum quantity."""

        self.assert_accepted("5001234567890", 4, 4)
        self.assert_accepted("5001234567890", 1, 5)

    def test_bva12_repeated_scan_above_maximum(self):
        """BVA-12: Repeated scans cannot exceed maximum quantity."""

        self.assert_accepted("5001234567890", 5, 5)

        self.assert_rejected(
            "5001234567890", 1,
            "Maximum quantity exceeded."
        )

    def test_bva13_repeated_scan_at_stock_limit(self):
        """BVA-13: Repeated scans can reach available stock."""

        self.assert_accepted("5001234567891", 2, 2)
        self.assert_accepted("5001234567891", 1, 3)

    def test_bva14_repeated_scan_above_stock_limit(self):
        """BVA-14: Repeated scans cannot exceed available stock."""

        self.assert_accepted("5001234567891", 3, 3)

        self.assert_rejected(
            "5001234567891", 1,
            "Insufficient product stock."
        )


if __name__ == "__main__":
    unittest.main()
