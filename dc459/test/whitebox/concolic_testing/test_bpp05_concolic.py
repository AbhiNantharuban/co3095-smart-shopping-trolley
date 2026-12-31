"""
User Story: BPP-05
White-box Testing Technique: Concolic Testing (CC)
Module Under Test: source/basket/promotions.py (PromotionManager)
Author: Delix Chacko (dc459)
Tools: Python unittest, coverage.py
Purpose: Combine concrete executions with negated path constraints (min_quantity, date order, redemption limit).
"""

import unittest
from datetime import date
from decimal import Decimal
from source.basket.promotions import PromotionManager


class TestBPP05ConcolicTesting(unittest.TestCase):
    # CC: concrete valid execution followed by negated min_quantity, date, and redemption limit paths
    def test_cc01_concrete_and_negated_paths(self):
        pm = PromotionManager()
        s, e = date(2026, 12, 1), date(2026, 12, 31)

        # Concrete valid execution
        self.assertTrue(pm.create_promotion("C1", "BOGOF", ["A"], 2, s, e, redemption_limit=1)["success"])

        # Negated min_quantity >= 2 (BOGOF) -> min_quantity = 1
        self.assertFalse(pm.create_promotion("C2", "BOGOF", ["A"], 1, s, e)["success"])

        # Negated expiry_date >= start_date -> start > expiry
        self.assertFalse(pm.create_promotion("C3", "BOGOF", ["A"], 2, e, s)["success"])
        r = pm.apply_promotion("C1", "A", 2, "2.50", date(2026, 12, 15))
        self.assertTrue(r["success"])
        self.assertEqual(r["final_total"], Decimal("2.50"))

        # Negated redemptions_used < redemption_limit -> 2nd redemption
        self.assertFalse(pm.apply_promotion("C1", "A", 2, "2.50", date(2026, 12, 15))["success"])


if __name__ == "__main__":
    unittest.main()
