import unittest
from datetime import date
from decimal import Decimal
from source.basket.promotions import PromotionManager


class TestBPP05ConcolicTesting(unittest.TestCase):
    def test_cc01_concrete_and_negated_paths(self):
        pm = PromotionManager()
        s, e = date(2026, 12, 1), date(2026, 12, 31)
        self.assertTrue(pm.create_promotion("C1", "BOGOF", ["A"], 2, s, e, redemption_limit=1)["success"])
        self.assertFalse(pm.create_promotion("C2", "BOGOF", ["A"], 1, s, e)["success"])
        self.assertFalse(pm.create_promotion("C3", "BOGOF", ["A"], 2, e, s)["success"])
        r = pm.apply_promotion("C1", "A", 2, "2.50", date(2026, 12, 15))
        self.assertTrue(r["success"])
        self.assertEqual(r["final_total"], Decimal("2.50"))
        self.assertFalse(pm.apply_promotion("C1", "A", 2, "2.50", date(2026, 12, 15))["success"])


if __name__ == "__main__":
    unittest.main()