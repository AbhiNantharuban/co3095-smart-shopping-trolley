"""
Black-box Testing Technique: Category Partition (CP)
Module Under Test: source/basket/meal_deal.py (MealDealManager)
Tools: Python unittest
Purpose: Test multi-combo optimal pairing, removal recalculation, and non-destructive validation failures.
"""
import unittest
from decimal import Decimal
from source.basket.meal_deal import MealDealManager


def _item(name, category, price):
    return {"name": name, "category": category, "price": price}


class TestBPP06CategoryPartition(unittest.TestCase):
    # CP: multiple complete deals pair highest-priced items first for maximum savings
    def test_cp01_multiple_deals_optimal_savings(self):
        mgr = MealDealManager("3.50")
        items = [
            _item("Basic Sandwich", "main", "2.00"),
            _item("Deluxe Wrap", "main", "4.00"),
            _item("Crisps", "snack", "1.00"),
            _item("Brownie", "snack", "1.50"),
            _item("Water", "drink", "0.80"),
            _item("Smoothie", "drink", "2.00"),
        ]
        r = mgr.evaluate_basket(items)
        self.assertTrue(r["success"])
        self.assertEqual(r["deals_applied"], 2)
        self.assertEqual(r["final_total"], Decimal("7.00"))
        self.assertEqual(r["combos"][0]["main"], "Deluxe Wrap")

    # CP: removing an eligible item recalculates and removes the discount
    def test_cp02_remove_item_recalculates_discount(self):
        mgr = MealDealManager("3.50")
        items = [
            _item("Wrap", "main", "3.00"),
            _item("Crisps", "snack", "1.00"),
            _item("Cola", "drink", "1.50"),
        ]
        before = mgr.evaluate_basket(items)
        self.assertEqual(before["deals_applied"], 1)
        items_after = items[:-1]
        after = mgr.evaluate_basket(items_after)
        self.assertEqual(after["deals_applied"], 0)
        self.assertEqual(after["discount"], Decimal("0.00"))

    # CP: invalid basket leaves caller data untouched
    def test_cp03_validation_failure_preserves_basket(self):
        mgr = MealDealManager("3.50")
        items = [
            _item("Wrap", "main", "3.00"),
            _item("Bad Item", "snack", "-1.00"),
        ]
        snapshot = [dict(i) for i in items]
        r = mgr.evaluate_basket(items)
        self.assertFalse(r["success"])
        self.assertEqual(items, snapshot)


if __name__ == "__main__":
    unittest.main()