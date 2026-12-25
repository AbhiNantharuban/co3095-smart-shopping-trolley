import unittest
from decimal import Decimal
from source.basket.budget import BudgetManager


class TestBPP04MutationTesting(unittest.TestCase):
    def test_mt01_warning_threshold_is_80_not_90(self):
        bm = BudgetManager("100.00")
        self.assertEqual(bm.calculate_status("80.00")["status"], "WARNING")

    def test_mt02_remaining_subtracts_not_adds(self):
        bm = BudgetManager("100.00")
        r = bm.calculate_status("40.00")
        self.assertEqual(r["remaining"], Decimal("60.00"))
        self.assertNotEqual(r["remaining"], Decimal("140.00"))

    def test_mt03_discount_subtracts_from_total(self):
        bm = BudgetManager("100.00")
        r = bm.calculate_status("50.00", discount="10.00")
        self.assertEqual(r["basket_total"], Decimal("40.00"))

    def test_mt04_zero_budget_rejected(self):
        bm = BudgetManager()
        self.assertFalse(bm.set_budget("0.00")["success"])


if __name__ == "__main__":
    unittest.main()