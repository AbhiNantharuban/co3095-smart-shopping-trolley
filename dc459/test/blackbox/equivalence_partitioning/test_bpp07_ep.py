"""Equivalence partitioning tests for BPP-07.

User Story: BPP-07 - Discount Voucher Management and Validation
Testing Technique: Black-box Equivalence Partitioning (EP)
Module Under Test: source/basket/voucher.py (VoucherManager)
Author: Delix Chacko (dc459)
"""

import unittest
from decimal import Decimal
from source.basket.voucher import VoucherManager


class TestBPP07EquivalencePartitioning(unittest.TestCase):
    """Test valid and invalid equivalence partitions for VoucherManager."""

    def setUp(self):
        self.vm = VoucherManager()
        self.vm.create_voucher(
            "SAVE10",
            "fixed",
            "10.00",
            min_spend="20.00",
            expiry_date="2027-12-31",
            max_redemptions=5,
        )

    def test_ep01_valid_fixed_voucher_creation(self):
        """EP-01: Valid fixed voucher partition."""
        result = self.vm.create_voucher("WELCOME5", "fixed", "5.00")
        self.assertTrue(result["success"])
        self.assertEqual(result["voucher"]["code"], "WELCOME5")
        self.assertEqual(result["voucher"]["value"], Decimal("5.00"))

    def test_ep02_valid_percentage_voucher_creation(self):
        """EP-02: Valid percentage voucher partition."""
        result = self.vm.create_voucher("OFF20", "percentage", "20")
        self.assertTrue(result["success"])
        self.assertEqual(result["voucher"]["discount_type"], "percentage")

    def test_ep03_invalid_discount_type(self):
        """EP-03: Unsupported discount type partition."""
        result = self.vm.create_voucher("BAD1", "bogof", "10.00")
        self.assertFalse(result["success"])

    def test_ep04_invalid_empty_code(self):
        """EP-04: Blank/invalid voucher code partition."""
        result = self.vm.create_voucher("   ", "fixed", "5.00")
        self.assertFalse(result["success"])

    def test_ep05_duplicate_code(self):
        """EP-05: Duplicate voucher code partition."""
        result = self.vm.create_voucher("save10", "fixed", "5.00")
        self.assertFalse(result["success"])

    def test_ep06_apply_valid_voucher(self):
        """EP-06: Apply active valid voucher meeting min spend."""
        items = [{"name": "Milk", "price": "15.00"}, {"name": "Cheese", "price": "10.00"}]
        result = self.vm.apply_voucher("save10", items, current_date="2027-01-01")
        self.assertTrue(result["success"])
        self.assertEqual(result["discount"], Decimal("10.00"))
        self.assertEqual(result["final_total"], Decimal("15.00"))

    def test_ep07_apply_inactive_voucher(self):
        """EP-07: Deactivated voucher cannot be applied."""
        self.vm.deactivate_voucher("SAVE10")
        items = [{"name": "Milk", "price": "25.00"}]
        result = self.vm.apply_voucher("SAVE10", items, current_date="2027-01-01")
        self.assertFalse(result["success"])

    def test_ep08_apply_expired_voucher(self):
        """EP-08: Expired voucher cannot be applied."""
        items = [{"name": "Milk", "price": "25.00"}]
        result = self.vm.apply_voucher("SAVE10", items, current_date="2028-01-01")
        self.assertFalse(result["success"])


if __name__ == "__main__":
    unittest.main()