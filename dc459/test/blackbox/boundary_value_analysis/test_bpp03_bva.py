# BPP-03 - Dynamic Pricing and Weight-Based Calculations
# Black-box testing - Boundary Value Analysis
# Delix Chacko (dc459)
import unittest
from decimal import Decimal
from source.basket.pricing import calculate_fixed_price, calculate_weight_price


class TestBPP03BoundaryValueAnalysis(unittest.TestCase):
    def test_bva01_quantity_zero_rejected(self):
        # Just below minimum valid quantity (0)
        self.assertFalse(calculate_fixed_price("1.00", 0)["success"])

    def test_bva02_quantity_one_accepted(self):
        # At minimum valid quantity (1)
        r = calculate_fixed_price("1.00", 1)
        self.assertTrue(r["success"])
        self.assertEqual(r["total"], Decimal("1.00"))

    def test_bva03_price_zero_rejected(self):
        # Just below minimum valid unit price (0.00)
        self.assertFalse(calculate_fixed_price("0.00", 1)["success"])

    def test_bva04_price_min_penny_accepted(self):
        # At minimum valid unit price (0.01)
        r = calculate_fixed_price("0.01", 1)
        self.assertTrue(r["success"])
        self.assertEqual(r["total"], Decimal("0.01"))

    def test_bva05_weight_zero_rejected(self):
        # Just below minimum valid weight (0.000)
        self.assertFalse(calculate_weight_price("2.00", "0.000")["success"])

    def test_bva06_weight_min_positive_accepted(self):
        # At minimum positive weight (0.001)
        r = calculate_weight_price("10.00", "0.001")
        self.assertTrue(r["success"])
        self.assertEqual(r["total"], Decimal("0.01"))

    def test_bva07_rounding_below_half(self):
        # Just below half-penny midpoint rounds down (1.004 -> 1.00)
        r = calculate_weight_price("1.00", "1.004")
        self.assertEqual(r["total"], Decimal("1.00"))

    def test_bva08_rounding_at_half(self):
        # At half-penny midpoint rounds up with ROUND_HALF_UP (1.005 -> 1.01)
        r = calculate_weight_price("1.00", "1.005")
        self.assertEqual(r["total"], Decimal("1.01"))


if __name__ == "__main__":
    unittest.main()
