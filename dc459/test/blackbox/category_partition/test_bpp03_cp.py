"""Category partition testing for BPP-03.

User Story: BPP-03 - Dynamic Pricing and Weight-Based Calculations
Testing Technique: Black-box Category Partition Testing
Author: Delix Chacko (dc459)
"""

import unittest
from decimal import Decimal
from source.basket.pricing import calculate_basket_pricing, update_item_measurement


class TestBPP03CategoryPartition(unittest.TestCase):
    def test_cp01_fixed_only_basket(self):
        # Basket containing only fixed-price items
        items = [{"pricing_type": "fixed", "unit_price": "1.20", "quantity": 3}]
        r = calculate_basket_pricing(items)
        self.assertTrue(r["success"])
        self.assertEqual(r["total"], Decimal("3.60"))

    def test_cp02_weight_only_basket(self):
        # Basket containing only weight-based items
        items = [{"pricing_type": "weight", "price_per_kg": "3.50", "weight_kg": "0.5"}]
        r = calculate_basket_pricing(items)
        self.assertTrue(r["success"])
        self.assertEqual(r["total"], Decimal("1.75"))

    def test_cp03_mixed_basket(self):
        # Basket combining fixed-price and weight-based items
        items = [
            {"pricing_type": "fixed", "unit_price": "1.50", "quantity": 2},
            {"pricing_type": "weight", "price_per_kg": "4.00", "weight_kg": "0.75"},
        ]
        r = calculate_basket_pricing(items)
        self.assertTrue(r["success"])
        self.assertEqual(r["total"], Decimal("6.00"))

    def test_cp04_update_weight_item(self):
        # Updating the weight of an existing weight-based item recalculates total
        items = {
            "2001": {"pricing_type": "weight", "price_per_kg": "5.00", "weight_kg": Decimal("1.0")},
        }
        r = update_item_measurement(items, "2001", weight_kg="1.5")
        self.assertTrue(r["success"])
        self.assertEqual(r["total"], Decimal("7.50"))

    def test_cp05_invalid_mixed_item_rejects_all(self):
        # One invalid item in a mixed basket causes the whole calculation to fail
        items = [
            {"pricing_type": "fixed", "unit_price": "1.50", "quantity": 2},
            {"pricing_type": "weight", "price_per_kg": "4.00", "weight_kg": "-1"},
        ]
        self.assertFalse(calculate_basket_pricing(items)["success"])


if __name__ == "__main__":
    unittest.main()
