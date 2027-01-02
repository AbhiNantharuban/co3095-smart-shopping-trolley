"""Boundary value analysis tests for BPP-07.

User Story: BPP-07 - Discount Voucher Management and Validation
Testing Technique: Black-box Boundary Value Analysis (BVA)
Module Under Test: source/basket/voucher.py (VoucherManager)
Author: Delix Chacko (dc459)
"""

import unittest
from decimal import Decimal
from source.basket.voucher import VoucherManager


class TestBPP07BoundaryValueAnalysis(unittest.TestCase):
    """Test boundary values for discount values, min spend, expiry, and redemptions."""

    def setUp(self):
        self.vm = VoucherManager()

    def test_bva01_percentage_at_100(self):
        """BVA-01: Percentage exactly at upper bound (100%)."""
        res = self.vm.create_voucher("FREE100", "percentage", "100")
        self.assertTrue(res["success"])

    def test_bva02_percentage_above_100(self):
        """BVA-02: Percentage just above upper bound (100.01%)."""
        res = self.vm.create_voucher("OVER100", "percentage", "100.01")
        self.assertFalse(res["success"])

    def test_bva03_value_zero_rejected(self):
        """BVA-03: Discount value at 0.00 is rejected."""
        res = self.vm.create_voucher("ZERO", "fixed", "0.00")
        self.assertFalse(res["success"])

    def test_bva04_min_spend_exact_boundary(self):
        """BVA-04: Basket total exactly equal to min_spend succeeds."""
        self.vm.create_voucher("MIN20", "fixed", "5.00", min_spend="20.00")
        items = [{"name": "Item", "price": "20.00"}]
        res = self.vm.apply_voucher("MIN20", items)
        self.assertTrue(res["success"])
        self.assertEqual(res["final_total"], Decimal("15.00"))

    def test_bva05_min_spend_just_below(self):
        """BVA-05: Basket total one penny below min_spend fails."""
        self.vm.create_voucher("MIN20", "fixed", "5.00", min_spend="20.00")
        items = [{"name": "Item", "price": "19.99"}]
        res = self.vm.apply_voucher("MIN20", items)
        self.assertFalse(res["success"])

    def test_bva06_expiry_on_exact_date(self):
        """BVA-06: Applying on the exact expiry date is allowed."""
        self.vm.create_voucher("EXP", "fixed", "5.00", expiry_date="2027-06-01")
        items = [{"name": "Item", "price": "10.00"}]
        res = self.vm.apply_voucher("EXP", items, current_date="2027-06-01")
        self.assertTrue(res["success"])

    def test_bva07_expiry_one_day_after(self):
        """BVA-07: Applying one day after expiry date is rejected."""
        self.vm.create_voucher("EXP", "fixed", "5.00", expiry_date="2027-06-01")
        items = [{"name": "Item", "price": "10.00"}]
        res = self.vm.apply_voucher("EXP", items, current_date="2027-06-02")
        self.assertFalse(res["success"])

    def test_bva08_max_redemptions_boundary(self):
        """BVA-08: Redemption succeeds up to limit and fails on the next attempt."""
        self.vm.create_voucher("ONCE", "fixed", "2.00", max_redemptions=1)
        items = [{"name": "Item", "price": "10.00"}]
        self.assertTrue(self.vm.apply_voucher("ONCE", items)["success"])
        self.assertFalse(self.vm.apply_voucher("ONCE", items)["success"])


if __name__ == "__main__":
    unittest.main()