"""
Black-box Testing Technique: Random Testing (RT)
Module Under Test: source/basket/meal_deal.py (MealDealManager)
Tools: Python unittest, random (seeded for reproducibility)
Purpose: Fuzz basket combinations and deal prices to verify core financial invariants.
"""
import random
import unittest
from decimal import Decimal
from source.basket.meal_deal import MealDealManager


class TestBPP06RandomTesting(unittest.TestCase):
    # RT: seeded random baskets maintain final_total == original_total - discount and non-negative discount
    def test_rt01_random_baskets_invariants(self):
        rng = random.Random(42)
        mgr = MealDealManager("3.50")
        categories = ["main", "snack", "drink", "other"]
        for _ in range(25):
            count = rng.randint(0, 12)
            items = [
                {
                    "name": f"Item {i}",
                    "category": rng.choice(categories),
                    "price": f"{rng.uniform(0.0, 5.0):.2f}",
                }
                for i in range(count)
            ]
            r = mgr.evaluate_basket(items)
            self.assertTrue(r["success"])
            self.assertGreaterEqual(r["discount"], Decimal("0.00"))
            self.assertEqual(r["final_total"], r["original_total"] - r["discount"])

    # RT: random non-positive deal prices are rejected and preserve existing price
    def test_rt02_random_invalid_deal_prices(self):
        rng = random.Random(99)
        mgr = MealDealManager("3.50")
        for _ in range(15):
            bad_price = f"{rng.uniform(-50.0, 0.0):.2f}"
            self.assertFalse(mgr.set_deal_price(bad_price)["success"])
            self.assertEqual(mgr.deal_price, Decimal("3.50"))


if __name__ == "__main__":
    unittest.main()