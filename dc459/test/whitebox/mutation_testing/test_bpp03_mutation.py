import unittest
from decimal import Decimal, ROUND_DOWN
from source.basket.pricing import calculate_fixed_price, calculate_weight_price


class TestBPP03MutationTesting(unittest.TestCase):
    def test_mt01_fixed_adds_instead_of_multiplies(self):
        original = calculate_fixed_price("2.00", 3)["total"]
        mutant = Decimal("2.00") + 3
        self.assertNotEqual(original, mutant)

    def test_mt02_weight_wrong_rounding_mode(self):
        original = calculate_weight_price("1.00", "1.005")["total"]
        mutant = (Decimal("1.00") * Decimal("1.005")).quantize(Decimal("0.01"), rounding=ROUND_DOWN)
        self.assertNotEqual(original, mutant)

    def test_mt03_zero_quantity_rejected(self):
        self.assertFalse(calculate_fixed_price("1.00", 0)["success"])

    def test_mt04_zero_weight_rejected(self):
        self.assertFalse(calculate_weight_price("1.00", "0")["success"])


if __name__ == "__main__":
    unittest.main()
