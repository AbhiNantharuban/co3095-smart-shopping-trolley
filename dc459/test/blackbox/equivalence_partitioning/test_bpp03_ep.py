import unittest
from decimal import Decimal
from source.basket.pricing import (
    calculate_fixed_price,
    calculate_weight_price,
    calculate_item_price,
    calculate_basket_pricing,
    update_item_measurement,
)


class TestBPP03EquivalencePartitioning(unittest.TestCase):
    def test_ep01_valid_fixed_price(self):
        r = calculate_fixed_price("1.50", 3)
        self.assertTrue(r["success"])
        self.assertEqual(r["total"], Decimal("4.50"))

    def test_ep02_invalid_fixed_price_zero(self):
        r = calculate_fixed_price("0.00", 2)
        self.assertFalse(r["success"])

    def test_ep03_invalid_fixed_price_negative(self):
        r = calculate_fixed_price("-1.50", 2)
        self.assertFalse(r["success"])

    def test_ep04_invalid_fixed_quantity_type(self):
        r = calculate_fixed_price("1.50", 2.5)
        self.assertFalse(r["success"])

    def test_ep05_valid_weight_price(self):
        r = calculate_weight_price("4.00", "1.25")
        self.assertTrue(r["success"])
        self.assertEqual(r["total"], Decimal("5.00"))

    def test_ep06_invalid_weight_zero(self):
        r = calculate_weight_price("4.00", "0")
        self.assertFalse(r["success"])

    def test_ep07_invalid_weight_negative(self):
        r = calculate_weight_price("4.00", "-0.5")
        self.assertFalse(r["success"])

    def test_ep08_unsupported_pricing_type(self):
        r = calculate_item_price({"pricing_type": "bundle", "unit_price": "2.00", "quantity": 1})
        self.assertFalse(r["success"])

    def test_ep09_rounding_half_up(self):
        r = calculate_weight_price("1.00", "1.005")
        self.assertTrue(r["success"])
        self.assertEqual(r["total"], Decimal("1.01"))

    def test_ep10_invalid_update_preserves_data(self):
        items = {"1001": {"pricing_type": "fixed", "unit_price": "2.00", "quantity": 2}}
        r = update_item_measurement(items, "1001", quantity=-1)
        self.assertFalse(r["success"])
        self.assertEqual(items["1001"]["quantity"], 2)


if __name__ == "__main__":
    unittest.main()
