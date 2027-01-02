"""
Black-box Testing Technique: Equivalence Partitioning (EP)
Module Under Test: source/basket/promotions.py (PromotionManager)
Author: Delix Chacko (dc459)
Tools: Python unittest, coverage.py
Purpose: Verify representative valid and invalid input partitions across creation, application, and deactivation.
"""

import unittest
from datetime import date
from decimal import Decimal
from source.basket.promotions import PromotionManager

class TestBpp05EquivalencePartitioning(unittest.TestCase):
    def setUp(self):
        self.pm = PromotionManager()
        self.start = date(2026, 12, 1)
        self.end = date(2026, 12, 31)

    # EP (Valid partition): create a valid BOGOF promotion
    def test_ep01_create_valid_bogof(self):
        r = self.pm.create_promotion("BOGOF1", "BOGOF", ["MILK"], 2, self.start, self.end)
        self.assertTrue(r["success"])
        self.assertEqual(r["promotion"]["promo_type"], "BOGOF")

    # EP (Valid partition): create a valid FIXED_BUNDLE promotion
    def test_ep02_create_valid_fixed_bundle(self):
        r = self.pm.create_promotion("BUNDLE3", "FIXED_BUNDLE", ["SODA"], 3, self.start, self.end, fixed_price = "5.00")
        self.assertTrue(r["success"])
        self.assertEqual(r["promotion"]["fixed_price"], Decimal("5.00"))

    # EP (Invalid partition): unsupported promotion type rejected
    def test_ep03_invalid_promo_type(self):
        r = self.pm.create_promotion("BAD1", "PERCENT_OFF", ["MILK"], 2, self.start, self.end)
        self.assertFalse(r["success"])

    # EP (Invalid partition): expiry date earlier than start date rejected
    def test_ep04_invalid_dates_rejected(self):
        r = self.pm.create_promotion("BAD2", "BOGOF", ["MILK"], 2, self.end, self.start)
        self.assertFalse(r["success"])

    # EP (Valid partition): apply BOGOF and FIXED_BUNDLE discounts
    def test_ep05_apply_bogof_and_fixed_bundle(self):
        self.pm.create_promotion("BOGOF1", "BOGOF", ["MILK"], 2, self.start, self.end)
        self.pm.create_promotion("BUNDLE3", "FIXED_BUNDLE", ["SODA"], 3, self.start, self.end, fixed_price = "5.00")
        r1 = self.pm.apply_promotion("BOGOF1", "MILK", 2, "2.00", date(2026, 12, 15))
        self.assertTrue(r1["success"])
        self.assertEqual(r1["discount"], Decimal("2.00"))

        r2 = self.pm.apply_promotion("BUNDLE3", "SODA", 3, "2.50", date(2026, 12, 15))
        self.assertTrue(r2["success"])
        self.assertEqual(r2["discount"], Decimal("2.50"))
        self.assertEqual(r2["final_total"], Decimal("5.00"))

    # EP (Invalid partition): ineligible product and deactivated promotion rejected
    def test_ep06_ineligible_product_and_deactivated_promo(self):
        self.pm.create_promotion("BOGOF1", "BOGOF", ["MILK"], 2, self.start, self.end)
        self.assertFalse(
            self.pm.apply_promotion("BOGOF1", "BREAD", 2, "2.00", date(2026, 12, 15))["success"])
        self.assertTrue(self.pm.deactivate_promotion("BOGOF1")["success"])
        self.assertFalse(self.pm.apply_promotion("BOGOF1", "MILK", 2, "2.00", date(2026, 12, 15))["success"])

if __name__ == "__main__":
    unittest.main()
