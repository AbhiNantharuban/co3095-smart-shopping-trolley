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
        self.assertTrue(calculate_fixed_price("1.25", 2)["success"])
        self.assertFalse(calculate_fixed_price("Infinity", 2)["success"])
        self.assertFalse(calculate_fixed_price("1.25", True)["success"])

    def test_bt02_weight_branches(self):
        self.assertTrue(calculate_weight_price("3.00", "0.5")["success"])
        self.assertFalse(calculate_weight_price("Infinity", "0.5")["success"])
        self.assertFalse(calculate_weight_price("3.00", "NaN")["success"])

    def test_bt03_basket_and_update_branches(self):
        items = {"1001": {"pricing_type": "fixed", "unit_price": "2.00", "quantity": 1}}
        r = update_item_measurement(items, "1001", quantity=3)
        self.assertTrue(r["success"])
        self.assertEqual(r["total"], Decimal("6.00"))
        self.assertEqual(calculate_basket_pricing([])["total"], Decimal("0.00"))


if __name__ == "__main__":
    unittest.main()
