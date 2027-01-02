"""
User Story: BPP-05
White-box Testing Technique: Statement Testing (ST)
Module Under Test: source/basket/promotions.py (PromotionManager)
Author: Delix Chacko (dc459)
Tools: Python unittest, coverage.py
Purpose: Ensure every executable statement in validation, update, deactivate, and apply methods is reached.
"""

import unittest
from datetime import date
from source.basket.promotions import PromotionManager


class TestBPP05StatementTesting(unittest.TestCase):
    def setUp(self):
        self.pm = PromotionManager()
        self.start = date(2026, 12, 1)
        self.end = date(2026, 12, 31)

    # ST: execute every validation error statement inside _build_promotion()
    def test_st01_build_validation_errors(self):
        self.assertFalse(self.pm.create_promotion("", "BOGOF", ["A"], 2, self.start, self.end)["success"])
        self.assertFalse(self.pm.create_promotion("P1", "BAD", ["A"], 2, self.start, self.end)["success"])
        self.assertFalse(self.pm.create_promotion("P2", "BOGOF", [], 2, self.start, self.end)["success"])
        self.assertFalse(self.pm.create_promotion("P3", "BOGOF", [""], 2, self.start, self.end)["success"])
        self.assertFalse(self.pm.create_promotion("P4", "BOGOF", ["A"], 0, self.start, self.end)["success"])
        self.assertFalse(self.pm.create_promotion("P5", "BOGOF", ["A"], 1, self.start, self.end)["success"])
        self.assertFalse(self.pm.create_promotion("P6", "FIXED_BUNDLE", ["A"], 3, self.start, self.end)["success"])
        self.assertFalse(self.pm.create_promotion("P7", "FIXED_BUNDLE", ["A"], 3, self.start, self.end, fixed_price=True)["success"])
        self.assertFalse(self.pm.create_promotion("P8", "FIXED_BUNDLE", ["A"], 3, self.start, self.end, fixed_price="abc")["success"])
        self.assertFalse(self.pm.create_promotion("P9", "FIXED_BUNDLE", ["A"], 3, self.start, self.end, fixed_price="-1")["success"])
        self.assertFalse(self.pm.create_promotion("P10", "BOGOF", ["A"], 2, "bad", self.end)["success"])
        self.assertFalse(self.pm.create_promotion("P11", "BOGOF", ["A"], 2, self.end, self.start)["success"])
        self.assertFalse(self.pm.create_promotion("P12", "BOGOF", ["A"], 2, self.start, self.end, redemption_limit=0)["success"])

    # ST: execute missing-ID, bad-date, bad-qty, negative-price, and double-deactivate statements
    def test_st02_update_deactivate_apply_errors(self):
        self.assertFalse(self.pm.update_promotion("MISSING")["success"])
        self.assertFalse(self.pm.deactivate_promotion("MISSING")["success"])
        self.assertFalse(self.pm.apply_promotion("MISSING", "A", 2, "1.00", self.start)["success"])

        self.pm.create_promotion("P1", "BOGOF", ["A"], 2, self.start, self.end, redemption_limit=1)
        self.assertFalse(self.pm.apply_promotion("P1", "A", 2, "1.00", "not-a-date")["success"])
        self.assertFalse(self.pm.apply_promotion("P1", "A", 0, "1.00", self.start)["success"])
        self.assertFalse(self.pm.apply_promotion("P1", "A", 2, "-1.00", self.start)["success"])
        self.assertTrue(self.pm.deactivate_promotion("P1")["success"])
        self.assertFalse(self.pm.deactivate_promotion("P1")["success"])


if __name__ == "__main__":
    unittest.main()
