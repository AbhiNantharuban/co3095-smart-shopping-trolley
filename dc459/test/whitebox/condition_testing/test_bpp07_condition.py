"""Condition testing for BPP-07.

User Story: BPP-07 - Discount Voucher Management and Validation
Testing Technique: White-box Condition Testing
Module Under Test: source/basket/voucher.py (VoucherManager)
Tools: Python unittest, coverage.py
Author: Delix Chacko (dc459)
"""

import unittest
from source.basket.voucher import VoucherManager


class TestBPP07ConditionTesting(unittest.TestCase):
    """Exercise atomic boolean sub-conditions in compound decisions."""

    def setUp(self):
        self.vm = VoucherManager()

    def test_ct01_max_redemptions_type_vs_value(self):
        """CT-01: Boolean or negative max_redemptions rejected independently."""
        self.assertFalse(self.vm.create_voucher("C1", "fixed", "5.00", max_redemptions=True)["success"])
        self.assertFalse(self.vm.create_voucher("C2", "fixed", "5.00", max_redemptions=-3)["success"])

    def test_ct02_restricted_products_type_vs_empty(self):
        """CT-02: Non-collection vs empty collection restricted_products."""
        self.assertFalse(self.vm.create_voucher("C3", "fixed", "5.00", restricted_products="apple")["success"])
        self.assertFalse(self.vm.create_voucher("C4", "fixed", "5.00", restricted_products=())["success"])

    def test_ct03_update_missing_vs_blank_code(self):
        """CT-03: Blank code vs non-existent code in update_voucher."""
        self.assertFalse(self.vm.update_voucher("  ", value="5.00")["success"])
        self.assertFalse(self.vm.update_voucher("UNKNOWN", value="5.00")["success"])


if __name__ == "__main__":
    unittest.main()