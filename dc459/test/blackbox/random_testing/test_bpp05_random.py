"""
User Story: BPP-05
Black-box Testing Technique: Random Testing (RT)
Module Under Test: source/basket/promotions.py (PromotionManager)
Author: Delix Chacko (dc459)
Tools: Python unittest, coverage.py, random (seeded=42)
Purpose: Verify discount and total invariants hold across 20 randomly generated FIXED_BUNDLE scenarios.
"""

import random
import unittest
from datetime import date
from decimal import Decimal
from source.basket.promotions import PromotionManager


class TestBPP05RandomTesting(unittest.TestCase):
    # RT: seeded random quantities/prices always satisfy discount >= 0 and final = original - discount
    def test_rt01_random_fixed_bundle_discounts(self):
        rng = random.Random(42)
        start = date(2026, 12, 1)
        end = date(2026, 12, 31)
        for i in range(20):
            pm = PromotionManager()
            min_qty = rng.randint(2, 5)
            bundle_price = f"{rng.uniform(1.00, 10.00):.2f}"
            unit_price = f"{rng.uniform(2.00, 10.00):.2f}"
            qty = rng.randint(min_qty, min_qty * 3)
            pm.create_promotion(
                f"R{i}", "FIXED_BUNDLE", ["ITEM"], min_qty, start, end, fixed_price=bundle_price
            )
            r = pm.apply_promotion(f"R{i}", "ITEM", qty, unit_price, date(2026, 12, 15))
            self.assertTrue(r["success"])
            self.assertGreaterEqual(r["discount"], Decimal("0.00"))
            self.assertEqual(r["final_total"], r["original_total"] - r["discount"])


if __name__ == "__main__":
    unittest.main()
