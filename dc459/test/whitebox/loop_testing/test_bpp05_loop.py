"""
User Story: BPP-05
White-box Testing Technique: Loop Testing (LT)
Module Under Test: source/basket/promotions.py (PromotionManager)
Author: Delix Chacko (dc459)
Tools: Python unittest, coverage.py
Purpose: Verify repeated iterations across multiple eligible products until the redemption limit is reached.
"""

import unittest
from datetime import date
from source.basket.promotions import PromotionManager


class TestBPP05LoopTesting(unittest.TestCase):
    # LT: iterate through 3 eligible products up to redemption limit, then verify 4th fails
    def test_lt01_multiple_products_and_redemptions(self):
        pm = PromotionManager()
        s, e = date(2026, 12, 1), date(2026, 12, 31)
        pm.create_promotion("L1", "BOGOF", ["A", "B", "C"], 2, s, e, redemption_limit=3)
        for code in ["A", "B", "C"]:
            r = pm.apply_promotion("L1", code, 2, "3.00", date(2026, 12, 15))
            self.assertTrue(r["success"])
        self.assertFalse(pm.apply_promotion("L1", "A", 2, "3.00", date(2026, 12, 15))["success"])


if __name__ == "__main__":
    unittest.main()
