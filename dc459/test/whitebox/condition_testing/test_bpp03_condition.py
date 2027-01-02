"""Condition tests for BPP-03.

User Story: BPP-03 - Dynamic Pricing and Weight-Based Calculations
Testing Technique: White-box Condition Testing
Author: Delix Chacko (dc459)
"""

import unittest
from source.basket.pricing import calculate_fixed_price, calculate_weight_price, update_item_measurement


class TestBPP03ConditionTesting(unittest.TestCase):
    def test_ct01_price_conditions(self):
        # Individual Boolean conditions: non-finite price, negative price, non-integer quantity, negative quantity
        self.assertFalse(calculate_fixed_price("NaN", 1)["success"])
        self.assertFalse(calculate_fixed_price("-1.00", 1)["success"])
        self.assertFalse(calculate_fixed_price("1.00", "2")["success"])
        self.assertFalse(calculate_fixed_price("1.00", -3)["success"])

    def test_ct02_weight_conditions(self):
        # Individual Boolean conditions: zero rate, negative weight, and zero weight
        self.assertFalse(calculate_weight_price("0", "1.0")["success"])
        self.assertFalse(calculate_weight_price("2.0", "-0.1")["success"])
        self.assertFalse(calculate_weight_price("2.0", "0.0")["success"])

    def test_ct03_barcode_conditions(self):
        # Individual Boolean conditions: non-string barcode and whitespace-only barcode
        self.assertFalse(update_item_measurement({}, 123, quantity=1)["success"])
        self.assertFalse(update_item_measurement({}, "   ", quantity=1)["success"])


if __name__ == "__main__":
    unittest.main()
