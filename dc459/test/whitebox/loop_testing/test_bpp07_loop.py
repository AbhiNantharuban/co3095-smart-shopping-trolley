"""Loop testing for BPP-07.

User Story: BPP-07 - Discount Voucher Management and Validation
Testing Technique: White-box Loop Testing
Module Under Test: source/basket/voucher.py (VoucherManager)
Tools: Python unittest, coverage.py
Author: Delix Chacko (dc459)
"""

import unittest
from decimal import Decimal
from source.basket.voucher import VoucherManager


class TestBPP07LoopTesting(unittest.TestCase):
    """Test 0, 1, and multiple iterations across basket and restricted_products loops."""

    def setUp(self):
        self.vm = VoucherManager()
        self.vm.create_voucher("LP1", "fixed", "1.00")

    def test_lt01_empty_basket_zero_iterations(self):
        """LT-01: 0 iterations through basket_items loop."""
        res = self.vm.apply_voucher("LP1", [])
        self.assertTrue(res["success"])
        self.assertEqual(res["original_total"], Decimal("0.00"))
        self.assertEqual(res["discount"], Decimal("0.00"))

    def test_lt02_single_item_one_iteration(self):
        """LT-02: 1 iteration through basket_items loop."""
        res = self.vm.apply_voucher("LP1", [{"name": "Bread", "price": "2.50"}])
        self.assertTrue(res["success"])
        self.assertEqual(res["final_total"], Decimal("1.50"))

    def test_lt03_multiple_items_and_duplicate_restrictions(self):
        """LT-03: Multiple iterations with duplicate restricted product names deduplicated."""
        self.vm.create_voucher(
            "LP2", "percentage", "10", restricted_products=["Apple", "apple", "Pear"]
        )
        items = [
            {"name": "Apple", "price": "2.00"},
            {"name": "Pear", "price": "3.00"},
            {"name": "Milk", "price": "5.00"},
        ]
        res = self.vm.apply_voucher("LP2", items)
        self.assertTrue(res["success"])
        self.assertEqual(res["eligible_total"], Decimal("5.00"))
        self.assertEqual(res["discount"], Decimal("0.50"))


if __name__ == "__main__":
    unittest.main()