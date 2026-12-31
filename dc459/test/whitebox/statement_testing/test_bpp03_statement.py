"""Statement tests for BPP-03.

User Story: BPP-03 - Dynamic Pricing and Weight-Based Calculations
Testing Technique: White-box Statement Testing
Author: Delix Chacko (dc459)
"""

import unittest
from decimal import Decimal
from source.basket.pricing import (
    round_currency,
    calculate_fixed_price,
    calculate_weight_price,
    calculate_item_price,
    calculate_basket_pricing,
    update_item_measurement,
)


class TestBPP03StatementTesting(unittest.TestCase):
    def test_st01_round_currency_errors(self):
        # Execute invalid string and non-finite (NaN) error paths in round_currency
        with self.assertRaises(ValueError):
            round_currency("abc")
        with self.assertRaises(ValueError):
            round_currency("NaN")

    def test_st02_fixed_price_all_paths(self):
        # Execute boolean, invalid string, zero price, zero quantity, and valid fixed price paths
        self.assertFalse(calculate_fixed_price(True, 1)["success"])
        self.assertFalse(calculate_fixed_price("bad", 1)["success"])
        self.assertFalse(calculate_fixed_price("0", 1)["success"])
        self.assertFalse(calculate_fixed_price("1.00", 0)["success"])
        self.assertEqual(calculate_fixed_price("2.50", 2)["total"], Decimal("5.00"))

    def test_st03_weight_price_all_paths(self):
        # Execute invalid price_per_kg, invalid weight_kg, and valid weight price paths
        self.assertFalse(calculate_weight_price(True, "1")["success"])
        self.assertFalse(calculate_weight_price("bad", "1")["success"])
        self.assertFalse(calculate_weight_price("-1", "1")["success"])
        self.assertFalse(calculate_weight_price("2.00", True)["success"])
        self.assertFalse(calculate_weight_price("2.00", "bad")["success"])
        self.assertFalse(calculate_weight_price("2.00", "0")["success"])
        self.assertEqual(calculate_weight_price("2.00", "1.5")["total"], Decimal("3.00"))

    def test_st04_item_and_basket_paths(self):
        # Execute type validation, unknown pricing_type, and valid item/basket paths
        self.assertFalse(calculate_item_price("not-a-dict")["success"])
        self.assertFalse(calculate_item_price({"pricing_type": "other"})["success"])
        self.assertTrue(calculate_item_price({"pricing_type": "weight", "price_per_kg": "2", "weight_kg": "1"})["success"])
        self.assertFalse(calculate_basket_pricing("not-a-list")["success"])
        self.assertFalse(calculate_basket_pricing([{"pricing_type": "other"}])["success"])

    def test_st05_update_measurement_paths(self):
        # Execute container/barcode validation, fixed/weight updates, and unknown pricing_type paths
        self.assertFalse(update_item_measurement("bad", "1001", quantity=1)["success"])
        self.assertFalse(update_item_measurement({}, "", quantity=1)["success"])
        self.assertFalse(update_item_measurement({}, "1001", quantity=1)["success"])
        items = {
            "1": {"pricing_type": "fixed", "unit_price": "1.00", "quantity": 1},
            "2": {"pricing_type": "weight", "price_per_kg": "2.00", "weight_kg": Decimal("1.0")},
            }
        self.assertFalse(update_item_measurement(items, "1", quantity=0)["success"])
        self.assertTrue(update_item_measurement(items, "1", quantity=2)["success"])
        self.assertFalse(update_item_measurement(items, "2", weight_kg=0)["success"])
        self.assertTrue(update_item_measurement(items, "2", weight_kg="2.0")["success"])
        items["3"] = {"pricing_type": "other"}
        self.assertFalse(update_item_measurement(items, "3", quantity=1)["success"])


if __name__ == "__main__":
    unittest.main()
