"""
Black-box Testing Technique: Equivalence Partitioning (EP)
Module Under Test: source/basket/meal_deal.py (MealDealManager)
Tools: Python unittest
Purpose: Partition inputs into valid and invalid equivalence classes for deal prices, item categories, and meal deal combinations.
"""
import unittest
from decimal import Decimal
from source.basket.meal_deal import MealDealManager


def _item(name, category, price):
    return {"name": name, "category": category, "price": price}


class TestBPP06EquivalencePartitioning(unittest.TestCase):
    # EP: valid positive deal price updates successfully
    def test_ep01_set_valid_deal_price(self):
        mgr = MealDealManager()
        result = mgr.set_deal_price("4.00")
        self.assertTrue(result["success"])
        self.assertEqual(mgr.deal_price, Decimal("4.00"))

    # EP: invalid zero and negative deal prices are rejected and preserve existing price
    def test_ep02_invalid_deal_price_zero_and_negative(self):
        mgr = MealDealManager("3.50")
        self.assertFalse(mgr.set_deal_price("0.00")["success"])
        self.assertFalse(mgr.set_deal_price("-2.00")["success"])
        self.assertEqual(mgr.deal_price, Decimal("3.50"))

    # EP: invalid non-numeric and bool deal prices are rejected
    def test_ep03_invalid_deal_price_type(self):
        mgr = MealDealManager("3.50")
        self.assertFalse(mgr.set_deal_price("abc")["success"])
        self.assertFalse(mgr.set_deal_price(True)["success"])
        self.assertEqual(mgr.deal_price, Decimal("3.50"))

    # EP: single complete eligible combination receives meal deal discount
    def test_ep04_single_complete_deal(self):
        mgr = MealDealManager("3.50")
        items = [
            _item("Chicken Sandwich", "main", "2.75"),
            _item("Crisps", "snack", "1.00"),
            _item("Cola", "drink", "1.25"),
        ]
        r = mgr.evaluate_basket(items)
        self.assertTrue(r["success"])
        self.assertEqual(r["deals_applied"], 1)
        self.assertEqual(r["original_total"], Decimal("5.00"))
        self.assertEqual(r["discount"], Decimal("1.50"))
        self.assertEqual(r["final_total"], Decimal("3.50"))

    # EP: incomplete combination receives no discount
    def test_ep05_incomplete_combination_no_discount(self):
        mgr = MealDealManager("3.50")
        items = [
            _item("Wrap", "main", "3.00"),
            _item("Water", "drink", "1.00"),
        ]
        r = mgr.evaluate_basket(items)
        self.assertTrue(r["success"])
        self.assertEqual(r["deals_applied"], 0)
        self.assertEqual(r["discount"], Decimal("0.00"))
        self.assertEqual(r["final_total"], Decimal("4.00"))

    # EP: ineligible category items are counted but excluded from deals
    def test_ep06_ineligible_items_excluded(self):
        mgr = MealDealManager("3.50")
        items = [
            _item("Soap", "household", "2.50"),
            _item("Sandwich", "main", "2.50"),
            _item("Crisps", "snack", "1.00"),
            _item("Juice", "drink", "1.50"),
        ]
        r = mgr.evaluate_basket(items)
        self.assertTrue(r["success"])
        self.assertEqual(r["deals_applied"], 1)
        self.assertEqual(r["ineligible_count"], 1)
        self.assertEqual(r["final_total"], Decimal("6.00"))


if __name__ == "__main__":
    unittest.main()