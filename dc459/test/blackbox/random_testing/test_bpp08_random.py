"""
Black-Box Testing Technique: Random Testing (RT)
User Story: BPP-08 - Promotion Conflict Resolution and Optimal Discount Selection
Module Under Test: source/basket/promotion_conflict.py (PromotionConflictResolver)
Tools: Python unittest, random (seeded), coverage.py
Purpose: Verify invariants across randomly generated baskets and promotion sets so totals never become negative and discounts stay capped.
Author: dc459
"""
import random
import unittest
from decimal import Decimal
from source.basket.promotion_conflict import PromotionConflictResolver


class TestBPP08RandomTesting(unittest.TestCase):
    def test_random_baskets_never_negative_and_valid(self):
        rng = random.Random(3095)
        products = ["milk", "bread", "coffee", "apple", "cheese"]
        for trial in range(50):
            resolver = PromotionConflictResolver()
            for p in range(rng.randint(1, 4)):
                pid = f"P{p}"
                dtype = rng.choice(["fixed", "percentage"])
                val = str(rng.randint(1, 50))
                stackable = rng.choice([True, False])
                resolver.register_promotion(pid, dtype, val, stackable=stackable)

            basket = [
                {"name": rng.choice(products), "price": f"{rng.randint(100, 3000) / 100:.2f}"}
                for _ in range(rng.randint(0, 5))
            ]
            r = resolver.select_optimal_promotions(basket)
            self.assertTrue(r["success"])
            self.assertGreaterEqual(r["final_total"], Decimal("0.00"))
            self.assertLessEqual(r["discount"], r["original_total"])


if __name__ == "__main__":
    unittest.main()