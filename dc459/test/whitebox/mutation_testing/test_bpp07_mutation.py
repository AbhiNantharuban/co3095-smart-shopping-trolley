"""Mutation testing for BPP-07.

User Story: BPP-07 - Discount Voucher Management and Validation
Testing Technique: White-box Mutation Testing
Module Under Test: source/basket/voucher.py (VoucherManager)
Tools: Python unittest, coverage.py
Author: Delix Chacko (dc459)
"""

import unittest
from decimal import Decimal
from source.basket.voucher import VoucherManager


class TestBPP07MutationTesting(unittest.TestCase):
    """Kill common relational, arithmetic, and state-mutation faults in VoucherManager."""

    def setUp(self):
        self.vm = VoucherManager()

    def test_mt01_used_count_not_incremented_on_failure(self):
        """MT-01: Failed apply must not mutate used_count."""
        self.vm.create_voucher("M1", "fixed", "5.00", min_spend="20.00")
        res = self.vm.apply_voucher("M1", [{"name": "A", "price": "10.00"}])
        self.assertFalse(res["success"])
        self.assertEqual(self.vm.get_voucher("M1")["used_count"], 0)

    def test_mt02_percentage_calculation_precision(self):
        """MT-02: Verify percentage discount divides by 100 and rounds correctly."""
        self.vm.create_voucher("M2", "percentage", "15")
        res = self.vm.apply_voucher("M2", [{"name": "A", "price": "10.00"}])
        self.assertTrue(res["success"])
        self.assertEqual(res["discount"], Decimal("1.50"))
        self.assertEqual(res["final_total"], Decimal("8.50"))

    def test_mt03_get_voucher_returns_copy(self):
        """MT-03: Mutating returned voucher dict must not affect internal state."""
        self.vm.create_voucher("M3", "fixed", "5.00", restricted_products=["Milk"])
        copy = self.vm.get_voucher("M3")
        copy["restricted_products"].append("Hacked")
        self.assertEqual(self.vm.get_voucher("M3")["restricted_products"], ["milk"])


if __name__ == "__main__":
    unittest.main()