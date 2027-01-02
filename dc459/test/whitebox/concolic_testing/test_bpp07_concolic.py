"""Concolic testing for BPP-07.

User Story: BPP-07 - Discount Voucher Management and Validation
Testing Technique: White-box Concolic Testing
Module Under Test: source/basket/voucher.py (VoucherManager)
Tools: Python unittest, coverage.py, z3-solver
Author: Delix Chacko (dc459)
"""

import unittest
from z3 import Real, Solver, sat
from source.basket.voucher import VoucherManager


class TestBPP07ConcolicTesting(unittest.TestCase):
    """Concrete seed execution followed by negated Z3 path condition for min_spend."""

    def test_cc01_min_spend_negated_path(self):
        """CC-01: Start from passing total >= 20.00, negate to 0 <= total < 20.00."""
        vm = VoucherManager()
        vm.create_voucher("CC1", "fixed", "5.00", min_spend="20.00")

        # Concrete passing path
        self.assertTrue(vm.apply_voucher("CC1", [{"name": "A", "price": "25.00"}])["success"])

        # Negate path condition: 0 <= total < 20
        t = Real("t")
        s = Solver()
        s.add(t >= 0, t < 20)
        self.assertEqual(s.check(), sat)
        failing_total = s.model()[t].as_decimal(2).replace("?", "")

        self.assertFalse(vm.apply_voucher("CC1", [{"name": "A", "price": failing_total}])["success"])


if __name__ == "__main__":
    unittest.main()