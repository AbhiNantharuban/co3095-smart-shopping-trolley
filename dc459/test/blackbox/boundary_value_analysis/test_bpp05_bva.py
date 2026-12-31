"""
Black-box Testing Technique: Boundary Value Analysis (BVA)
Module Under Test: source/basket/promotions.py (PromotionManager)
Author: Delix Chacko (dc459)
Tools: Python unittest, coverage.py
Purpose: Verify behavior immediately below, at, and above exact quantity, date, and redemption limit boundaries.
"""

import unittest
from datetime import date
from source.basket.promotions import PromotionManager


class TestBPP05BoundaryValueAnalysis(unittest.TestCase):
    def setUp(self):
        self.pm = PromotionManager()
        self.start = date(2026, 12, 10)
        self.end = date(2026, 12, 20)

    # BVA: BOGOF minimum quantity (1 = invalid, 2 = minimum valid)
    def test_bva01_bogof_min_qty_boundaries(self):
        self.assertFalse(
            self.pm.create_promotion("B1", "BOGOF", ["A"], 1, self.start, self.end)["success"]
        )
        self.assertTrue(
            self.pm.create_promotion("B2", "BOGOF", ["A"], 2, self.start, self.end)["success"]
        )

    # BVA: active date window (day before, start date, expiry date, day after)
    def test_bva02_date_boundaries(self):
        self.pm.create_promotion("B1", "BOGOF", ["A"], 2, self.start, self.end)
        self.assertFalse(
            self.pm.apply_promotion("B1", "A", 2, "1.00", date(2026, 12, 9))["success"]
        )
        self.assertTrue(
            self.pm.apply_promotion("B1", "A", 2, "1.00", date(2026, 12, 10))["success"]
        )
        self.assertTrue(
            self.pm.apply_promotion("B1", "A", 2, "1.00", date(2026, 12, 20))["success"]
        )
        self.assertFalse(
            self.pm.apply_promotion("B1", "A", 2, "1.00", date(2026, 12, 21))["success"]
        )

    # BVA: redemption limit = 2 (1st & 2nd accepted, 3rd rejected)
    def test_bva03_redemption_limit_boundary(self):
        self.pm.create_promotion(
            "LIM1", "BOGOF", ["A"], 2, self.start, self.end, redemption_limit=2
        )
        self.assertTrue(
            self.pm.apply_promotion("LIM1", "A", 2, "1.00", date(2026, 12, 15))["success"]
        )
        self.assertTrue(
            self.pm.apply_promotion("LIM1", "A", 2, "1.00", date(2026, 12, 15))["success"]
        )
        self.assertFalse(
            self.pm.apply_promotion("LIM1", "A", 2, "1.00", date(2026, 12, 15))["success"]
        )

    # BVA: purchase quantity vs minimum quantity (1 = rejected, 2 = accepted)
    def test_bva04_quantity_below_and_at_min(self):
        self.pm.create_promotion("B1", "BOGOF", ["A"], 2, self.start, self.end)
        self.assertFalse(
            self.pm.apply_promotion("B1", "A", 1, "1.00", date(2026, 12, 15))["success"]
        )
        self.assertTrue(
            self.pm.apply_promotion("B1", "A", 2, "1.00", date(2026, 12, 15))["success"]
        )


if __name__ == "__main__":
    unittest.main()
