"""Branch tests for BPP-03.

User Story: BPP-03 - Dynamic Pricing and Weight-Based Calculations
Testing Technique: White-box Branch Testing
Author: Delix Chacko (dc459)
"""

import unittest
from decimal import Decimal
from source.basket.pricing import (
    calculate_fixed_price,
    calculate_weight_price,
    calculate_basket_pricing,
    update_item_measurement,
)


class TestBPP03BranchTesting(unittest.TestCase):
    def test_bt01_fixed_branches(self):
        # Valid fixed price, non-finite price (Infinity), and boolean quantity branches
        self.assertTrue(calculate_fixed_price("1.25", 2)["success"])
        self.assertFalse(calculate_fixed_price("Infinity", 2)["success"])
        self.assertFalse(calculate_fixed_price("1.25", True)["success"])

    def test_bt02_weight_branches(self):
        # Valid weight price, non-finite rate (Infinity), and NaN weight branches
        self.assertTrue(calculate_weight_price("3.00", "0.5")["success"])
        self.assertFalse(calculate_weight_price("Infinity", "0.5")["success"])
        self.assertFalse(calculate_weight_price("3.00", "NaN")["success"])

    def test_bt03_basket_and_update_branches(self):
        # Updating an existing item's quantity and empty basket pricing branches
        items = {"1001": {"pricing_type": "fixed", "unit_price": "2.00", "quantity": 1}}
        r = update_item_measurement(items, "1001", quantity=3)
        self.assertTrue(r["success"])
        self.assertEqual(r["total"], Decimal("6.00"))
        self.assertEqual(calculate_basket_pricing([])["total"], Decimal("0.00"))


if __name__ == "__main__":
    unittest.main()
