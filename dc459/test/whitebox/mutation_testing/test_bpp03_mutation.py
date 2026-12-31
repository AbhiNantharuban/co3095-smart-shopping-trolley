"""Mutation tests for BPP-03.

User Story: BPP-03 - Dynamic Pricing and Weight-Based Calculations
Testing Technique: White-box Mutation Testing
Author: Delix Chacko (dc459)
"""

import unittest
from decimal import Decimal, ROUND_DOWN
from source.basket.pricing import calculate_fixed_price, calculate_weight_price


class TestBPP03MutationTesting(unittest.TestCase):
    def test_mt01_fixed_adds_instead_of_multiplies(self):
        # MT-01: Mutant changes unit_price * quantity to unit_price + quantity
        original = calculate_fixed_price("2.00", 3)["total"]
        mutant = Decimal("2.00") + 3
        self.assertNotEqual(original, mutant)

    def test_mt02_weight_wrong_rounding_mode(self):
        # MT-02: Mutant changes ROUND_HALF_UP to ROUND_DOWN on the 1.005 boundary
        original = calculate_weight_price("1.00", "1.005")["total"]
        mutant = (Decimal("1.00") * Decimal("1.005")).quantize(Decimal("0.01"), rounding=ROUND_DOWN)
        self.assertNotEqual(original, mutant)

    def test_mt03_zero_quantity_rejected(self):
        # MT-03: Detect mutant accepting zero quantity (quantity <= 0 -> quantity < 0)
        self.assertFalse(calculate_fixed_price("1.00", 0)["success"])

    def test_mt04_zero_weight_rejected(self):
        # MT-04: Detect mutant accepting zero weight (weight_kg <= 0 -> weight_kg < 0)
        self.assertFalse(calculate_weight_price("1.00", "0")["success"])


if __name__ == "__main__":
    unittest.main()
