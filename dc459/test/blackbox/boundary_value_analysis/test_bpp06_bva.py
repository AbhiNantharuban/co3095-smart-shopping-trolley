"""
Black-box Testing Technique: Boundary Value Analysis (BVA)
Module Under Test: source/basket/meal_deal.py (MealDealManager)
Author: Delix Chacko (dc459)
Tools: Python unittest
Purpose: Verify behavior at exact deal price boundaries (0.00, 0.01) and combo price vs. deal price edges.
"""
import unittest
from decimal import Decimal
from source.basket.meal_deal import MealDealManager


def _item(name, category, price):
    return {"name": name, "category": category, "price": price}


class TestBPP06BoundaryValueAnalysis(unittest.TestCase):
    # BVA: zero deal price is rejected
    def test_bva01_deal_price_zero_rejected(self):
        mgr = MealDealManager()
        self.assertFalse(mgr.set_deal_price("0.00")["success"])

    # BVA: minimum positive penny deal price is accepted
    def test_bva02_deal_price_min_penny_accepted(self):
        mgr = MealDealManager()
        self.assertTrue(mgr.set_deal_price("0.01")["success"])
        self.assertEqual(mgr.deal_price, Decimal("0.01"))

    # BVA: combo total 0.01 below deal price applies no deal
    def test_bva03_combo_below_deal_price(self):
        mgr = MealDealManager("3.50")
        items = [_item("M", "main", "2.00"), _item("S", "snack", "0.79"), _item("D", "drink", "0.70")]
        r = mgr.evaluate_basket(items)
        self.assertEqual(r["deals_applied"], 0)
        self.assertEqual(r["discount"], Decimal("0.00"))

    # BVA: combo total exactly equal to deal price applies no deal (no saving)
    def test_bva04_combo_equal_to_deal_price(self):
        mgr = MealDealManager("3.50")
        items = [_item("M", "main", "2.00"), _item("S", "snack", "0.80"), _item("D", "drink", "0.70")]
        r = mgr.evaluate_basket(items)
        self.assertEqual(r["deals_applied"], 0)
        self.assertEqual(r["discount"], Decimal("0.00"))

    # BVA: combo total 0.01 above deal price applies 0.01 discount
    def test_bva05_combo_one_penny_above_deal_price(self):
        mgr = MealDealManager("3.50")
        items = [_item("M", "main", "2.00"), _item("S", "snack", "0.81"), _item("D", "drink", "0.70")]
        r = mgr.evaluate_basket(items)
        self.assertEqual(r["deals_applied"], 1)
        self.assertEqual(r["discount"], Decimal("0.01"))
        self.assertEqual(r["final_total"], Decimal("3.50"))


if __name__ == "__main__":
    unittest.main()