"""
User Story: BPP-05
White-box Testing Technique: Mutation Testing (MT)
Module Under Test: source/basket/promotions.py (PromotionManager)
Author: Delix Chacko (dc459)
Tools: Python unittest, coverage.py
Purpose: Kill arithmetic/operator mutants in BOGOF and FIXED_BUNDLE discount calculations.
"""

import unittest
from datetime import date
from decimal import Decimal
from source.basket.promotions import PromotionManager


class TestBPP05MutationTesting(unittest.TestCase):
    # MT: kills mutant returning zero discount for BOGOF (4 x £2.00 must discount £4.00)
    def test_mt01_bogof_discount_not_zero(self):
        pm = PromotionManager()
        pm.create_promotion("M1", "BOGOF", ["A"], 2, date(2026, 12, 1), date(2026, 12, 31))
        r = pm.apply_promotion("M1", "A", 4, "2.00", date(2026, 12, 15))
        self.assertEqual(r["discount"], Decimal("4.00"))
        self.assertEqual(r["final_total"], Decimal("4.00"))

    # MT: kills mutant adding instead of subtracting discount on FIXED_BUNDLE total
    def test_mt02_fixed_bundle_discount_subtracts(self):
        pm = PromotionManager()
        pm.create_promotion(
            "M2", "FIXED_BUNDLE", ["A"], 3, date(2026, 12, 1), date(2026, 12, 31), fixed_price="5.00"
        )
        r = pm.apply_promotion("M2", "A", 3, "2.00", date(2026, 12, 15))
        self.assertEqual(r["discount"], Decimal("1.00"))
        self.assertEqual(r["final_total"], Decimal("5.00"))


if __name__ == "__main__":
    unittest.main()
