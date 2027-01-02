"""Branch testing for BPP-07.

User Story: BPP-07 - Discount Voucher Management and Validation
Testing Technique: White-box Branch Testing
Module Under Test: source/basket/voucher.py (VoucherManager)
Tools: Python unittest, coverage.py
Author: Delix Chacko (dc459)
"""

import unittest
from source.basket.voucher import VoucherManager


class TestBPP07BranchTesting(unittest.TestCase):
    """Cover True/False outcomes for basket item, amount, and date parsing branches."""

    def setUp(self):
        self.vm = VoucherManager()
        self.vm.create_voucher("BR1", "fixed", "2.00")

    def test_br01_basket_item_not_dict(self):
        """BR-01: Non-dict basket item fails validation."""
        self.assertFalse(self.vm.apply_voucher("BR1", ["not-a-dict"])["success"])

    def test_br02_basket_item_blank_name(self):
        """BR-02: Item with blank name fails validation."""
        self.assertFalse(self.vm.apply_voucher("BR1", [{"name": "   ", "price": "5.00"}])["success"])

    def test_br03_basket_item_invalid_price(self):
        """BR-03: Item with negative or non-numeric price fails validation."""
        self.assertFalse(self.vm.apply_voucher("BR1", [{"name": "Milk", "price": "-2.00"}])["success"])
        self.assertFalse(self.vm.apply_voucher("BR1", [{"name": "Milk", "price": "abc"}])["success"])

    def test_br04_amount_bool_and_non_finite(self):
        """BR-04: Boolean and NaN/Infinity amounts are rejected."""
        self.assertFalse(self.vm.create_voucher("B1", "fixed", True)["success"])
        self.assertFalse(self.vm.create_voucher("B2", "fixed", "NaN")["success"])
        self.assertFalse(self.vm.create_voucher("B3", "fixed", "Infinity")["success"])

    def test_br05_date_blank_and_non_string(self):
        """BR-05: Blank or non-string dates fail parsing."""
        self.assertFalse(self.vm.create_voucher("D1", "fixed", "5.00", expiry_date="   ")["success"])
        self.assertFalse(self.vm.create_voucher("D2", "fixed", "5.00", expiry_date=20270101)["success"])


if __name__ == "__main__":
    unittest.main()