"""Category partition tests for BPP-07.

User Story: BPP-07 - Discount Voucher Management and Validation
Testing Technique: Black-box Category Partition (CP)
Module Under Test: source/basket/voucher.py (VoucherManager)
Author: Delix Chacko (dc459)
"""

import unittest
from decimal import Decimal
from source.basket.voucher import VoucherManager


class TestBPP07CategoryPartition(unittest.TestCase):
    """Test combinations of voucher categories and basket restrictions."""

    def setUp(self):
        self.vm = VoucherManager()

    def test_cp01_restricted_products_eligible(self):
        """CP-01: Restricted voucher applies only to eligible product prices."""
        self.vm.create_voucher(
            "FRUIT50", "percentage", "50", restricted_products=["Apple", "Pear"]
        )
        items = [
            {"name": "apple", "price": "4.00"},
            {"name": "Milk", "price": "6.00"},
        ]
        res = self.vm.apply_voucher("FRUIT50", items)
        self.assertTrue(res["success"])
        self.assertEqual(res["eligible_total"], Decimal("4.00"))
        self.assertEqual(res["discount"], Decimal("2.00"))
        self.assertEqual(res["final_total"], Decimal("8.00"))

    def test_cp02_restricted_products_none_eligible(self):
        """CP-02: Restricted voucher fails when no basket items are eligible."""
        self.vm.create_voucher("FRUIT50", "percentage", "50", restricted_products=["Apple"])
        items = [{"name": "Bread", "price": "3.00"}]
        res = self.vm.apply_voucher("FRUIT50", items)
        self.assertFalse(res["success"])

    def test_cp03_fixed_discount_clamped_to_eligible_total(self):
        """CP-03: Fixed discount larger than basket is clamped so total never goes negative."""
        self.vm.create_voucher("BIG20", "fixed", "20.00")
        items = [{"name": "Gum", "price": "3.50"}]
        res = self.vm.apply_voucher("BIG20", items)
        self.assertTrue(res["success"])
        self.assertEqual(res["discount"], Decimal("3.50"))
        self.assertEqual(res["final_total"], Decimal("0.00"))

    def test_cp04_update_voucher_atomic_on_failure(self):
        """CP-04: Failed update preserves original voucher values."""
        self.vm.create_voucher("UP1", "fixed", "5.00", max_redemptions=2)
        self.vm.apply_voucher("UP1", [{"name": "A", "price": "10.00"}])
        self.vm.apply_voucher("UP1", [{"name": "A", "price": "10.00"}])
        res = self.vm.update_voucher("UP1", max_redemptions=1)
        self.assertFalse(res["success"])
        self.assertEqual(self.vm.get_voucher("UP1")["max_redemptions"], 2)


if __name__ == "__main__":
    unittest.main()