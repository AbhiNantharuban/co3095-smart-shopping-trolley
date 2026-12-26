import unittest
from datetime import date
from source.basket.promotions import PromotionManager


class TestBPP05BoundaryValueAnalysis(unittest.TestCase):
    def setUp(self):
        self.pm = PromotionManager()
        self.start = date(2026, 12, 10)
        self.end = date(2026, 12, 20)

    def test_bva01_bogof_min_qty_boundaries(self):
        self.assertFalse(
            self.pm.create_promotion("B1", "BOGOF", ["A"], 1, self.start, self.end)["success"]
        )
        self.assertTrue(
            self.pm.create_promotion("B2", "BOGOF", ["A"], 2, self.start, self.end)["success"]
        )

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