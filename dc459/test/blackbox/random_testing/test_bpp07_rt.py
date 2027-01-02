"""Random testing for BPP-07.

User Story: BPP-07 - Discount Voucher Management and Validation
Testing Technique: Black-box Random Testing (RT)
Module Under Test: source/basket/voucher.py (VoucherManager)
Author: Delix Chacko (dc459)
"""

import random
import unittest
from decimal import Decimal
from source.basket.voucher import VoucherManager


class TestBPP07RandomTesting(unittest.TestCase):
    """Verify VoucherManager invariants across randomised valid baskets."""

    def test_rt01_random_percentage_vouchers_never_negative(self):
        """RT-01: Random percentage vouchers always yield 0 <= final_total <= original_total."""
        rng = random.Random(42)
        vm = VoucherManager()

        for i in range(25):
            code = f"PCT{i}"
            pct = rng.randint(1, 100)
            self.assertTrue(vm.create_voucher(code, "percentage", str(pct))["success"])

            items = [
                {"name": f"Item{j}", "price": f"{rng.uniform(0.50, 50.00):.2f}"}
                for j in range(rng.randint(1, 5))
            ]
            res = vm.apply_voucher(code, items)
            self.assertTrue(res["success"])
            self.assertGreaterEqual(res["final_total"], Decimal("0.00"))
            self.assertLessEqual(res["final_total"], res["original_total"])

    def test_rt02_random_fixed_vouchers_clamped(self):
        """RT-02: Random fixed vouchers never produce a negative final total."""
        rng = random.Random(99)
        vm = VoucherManager()

        for i in range(25):
            code = f"FIX{i}"
            val = f"{rng.uniform(0.50, 100.00):.2f}"
            self.assertTrue(vm.create_voucher(code, "fixed", val)["success"])

            items = [{"name": "Item", "price": f"{rng.uniform(1.00, 40.00):.2f}"}]
            res = vm.apply_voucher(code, items)
            self.assertTrue(res["success"])
            self.assertGreaterEqual(res["final_total"], Decimal("0.00"))
            self.assertLessEqual(res["discount"], res["eligible_total"])


if __name__ == "__main__":
    unittest.main()