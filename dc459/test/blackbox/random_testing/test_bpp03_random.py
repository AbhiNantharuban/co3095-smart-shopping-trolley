"""Random tests for BPP-03.

User Story: BPP-03 - Dynamic Pricing and Weight-Based Calculations
Testing Technique: Black-box Random Testing
Author: Delix Chacko (dc459)
"""

import random
import unittest
from decimal import Decimal
from source.basket.pricing import calculate_fixed_price, calculate_weight_price, round_currency


class TestBPP03RandomTesting(unittest.TestCase):
    def test_rt01_random_fixed_prices(self):
        # Verify fixed-price calculation across 25 seeded random price/quantity pairs
        rng = random.Random(42)
        for _ in range(25):
            price = f"{rng.uniform(0.01, 50.00):.2f}"
            qty = rng.randint(1, 20)
            r = calculate_fixed_price(price, qty)
            self.assertTrue(r["success"])
            self.assertEqual(r["total"], round_currency(Decimal(price) * qty))

    def test_rt02_random_weight_prices(self):
        # Verify weight-based calculation across 25 seeded random rate/weight pairs
        rng = random.Random(99)
        for _ in range(25):
            rate = f"{rng.uniform(0.50, 30.00):.2f}"
            weight = f"{rng.uniform(0.05, 5.00):.3f}"
            r = calculate_weight_price(rate, weight)
            self.assertTrue(r["success"])
            self.assertEqual(r["total"], round_currency(Decimal(rate) * Decimal(weight)))


if __name__ == "__main__":
    unittest.main()
