"""
User Story: BPP-05
Black-box Testing Technique: Category Partition (CP)
Module Under Test: source/basket/promotions.py (PromotionManager)
Author: Delix Chacko (dc459)
Tools: Python unittest, coverage.py
Purpose: Test combinations of categories such as update validation, product list normalisation, and duplicate IDs.
"""

import unittest
from datetime import date
from decimal import Decimal
from source.basket.promotions import PromotionManager


class TestBPP05CategoryPartition(unittest.TestCase):
    def setUp(self):
        self.pm = PromotionManager()
        self.start = date(2026, 12, 1)
        self.end = date(2026, 12, 31)

    # CP: invalid update preserves existing fixed price; valid update overwrites it
    def test_cp01_update_valid_and_invalid_preserves_existing(self):
        self.pm.create_promotion(
            "P1", "FIXED_BUNDLE", ["TEA"], 3, self.start, self.end, fixed_price="5.00"
        )
        bad = self.pm.update_promotion("P1", fixed_price="-2.00")
        self.assertFalse(bad["success"])
        self.assertEqual(self.pm.promotions["P1"]["fixed_price"], Decimal("5.00"))

        good = self.pm.update_promotion("P1", fixed_price="4.50")
        self.assertTrue(good["success"])
        self.assertEqual(self.pm.promotions["P1"]["fixed_price"], Decimal("4.50"))

    # CP: duplicate and whitespace-padded product codes are trimmed and deduplicated
    def test_cp02_duplicate_products_normalised(self):
        r = self.pm.create_promotion(
            "P2", "BOGOF", ["TEA", "TEA", " COFFEE "], 2, self.start, self.end
        )
        self.assertTrue(r["success"])
        self.assertEqual(r["promotion"]["eligible_products"], ["TEA", "COFFEE"])

    # CP: creating a promotion with an existing ID is rejected and preserves original
    def test_cp03_duplicate_promo_id_rejected(self):
        self.pm.create_promotion("P1", "BOGOF", ["A"], 2, self.start, self.end)
        r = self.pm.create_promotion("P1", "BOGOF", ["B"], 2, self.start, self.end)
        self.assertFalse(r["success"])
        self.assertEqual(self.pm.promotions["P1"]["eligible_products"], ["A"])


if __name__ == "__main__":
    unittest.main()
