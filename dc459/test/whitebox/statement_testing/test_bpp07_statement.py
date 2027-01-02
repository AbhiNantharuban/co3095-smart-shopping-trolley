"""Statement testing for BPP-07.

User Story: BPP-07 - Discount Voucher Management and Validation
Testing Technique: White-box Statement Testing
Module Under Test: source/basket/voucher.py (VoucherManager)
Tools: Python unittest, coverage.py
Author: Delix Chacko (dc459)
"""

import unittest
from decimal import Decimal
from source.basket.voucher import VoucherManager


class TestBPP07StatementTesting(unittest.TestCase):
    """Execute uncovered statements across CRUD and validation paths."""

    def setUp(self):
        self.vm = VoucherManager()

    def test_st01_update_and_get_missing_voucher(self):
        """ST-01: Missing voucher returns failure on update/deactivate and None on get."""
        self.assertFalse(self.vm.update_voucher("NOPE", value="5.00")["success"])
        self.assertFalse(self.vm.deactivate_voucher("NOPE")["success"])
        self.assertIsNone(self.vm.get_voucher("NOPE"))

    def test_st02_deactivate_already_inactive(self):
        """ST-02: Deactivating an already inactive voucher hits the duplicate-deactivation branch."""
        self.vm.create_voucher("DEACT", "fixed", "5.00")
        self.assertTrue(self.vm.deactivate_voucher("DEACT")["success"])
        self.assertFalse(self.vm.deactivate_voucher("DEACT")["success"])

    def test_st03_update_voucher_success_and_validation_failure(self):
        """ST-03: Update succeeds with valid fields and fails cleanly on invalid fields."""
        self.vm.create_voucher("UPD", "fixed", "5.00", min_spend="10.00")
        ok = self.vm.update_voucher("UPD", value="7.50", min_spend="15.00")
        self.assertTrue(ok["success"])
        self.assertEqual(ok["voucher"]["value"], Decimal("7.50"))
        bad = self.vm.update_voucher("UPD", discount_type="invalid")
        self.assertFalse(bad["success"])

    def test_st04_apply_invalid_code_date_and_basket(self):
        """ST-04: Hit invalid voucher code, invalid current_date, and invalid basket checks."""
        self.assertFalse(self.vm.apply_voucher("MISSING", [{"name": "A", "price": "5.00"}])["success"])
        self.vm.create_voucher("VAL", "fixed", "2.00")
        self.assertFalse(self.vm.apply_voucher("VAL", "not-a-list")["success"])
        self.assertFalse(
            self.vm.apply_voucher("VAL", [{"name": "A", "price": "5.00"}], current_date="bad-date")["success"]
        )

    def test_st05_validation_error_branches(self):
        """ST-05: Cover non-string type, bad min_spend, bad expiry, bad products, bad max_redemptions, bad active."""
        self.assertFalse(self.vm.create_voucher("T1", 123, "5.00")["success"])
        self.assertFalse(self.vm.create_voucher("T2", "fixed", "5.00", min_spend="-1.00")["success"])
        self.assertFalse(self.vm.create_voucher("T3", "fixed", "5.00", expiry_date="2027/01/01")["success"])
        self.assertFalse(self.vm.create_voucher("T4", "fixed", "5.00", restricted_products=[])["success"])
        self.assertFalse(self.vm.create_voucher("T5", "fixed", "5.00", restricted_products=[""])["success"])
        self.assertFalse(self.vm.create_voucher("T6", "fixed", "5.00", max_redemptions=0)["success"])
        self.assertFalse(self.vm.create_voucher("T7", "fixed", "5.00", active="yes")["success"])


if __name__ == "__main__":
    unittest.main()