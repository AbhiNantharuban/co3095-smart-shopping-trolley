import unittest
from datetime import date
from source.basket.promotions import PromotionManager


class TestBPP05BranchTesting(unittest.TestCase):
    def test_bt01_all_main_branches(self):
        pm = PromotionManager()
        s, e = date(2026, 12, 1), date(2026, 12, 31)
        pm.create_promotion("B1", "BOGOF", ["MILK"], 2, s, e)
        pm.create_promotion("F1", "FIXED_BUNDLE", ["SODA"], 3, s, e, fixed_price="5.00")
        self.assertTrue(pm.apply_promotion("B1", "MILK", 4, "1.50", date(2026, 12, 10))["success"])
        self.assertTrue(pm.apply_promotion("F1", "SODA", 3, "2.00", date(2026, 12, 10))["success"])
        self.assertTrue(pm.update_promotion("F1", min_quantity=2, fixed_price="3.00")["success"])
        self.assertTrue(pm.deactivate_promotion("B1")["success"])


if __name__ == "__main__":
    unittest.main()