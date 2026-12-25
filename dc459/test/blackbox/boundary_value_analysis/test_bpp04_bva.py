import unittest
from decimal import Decimal
from source.basket.budget import BudgetManager


class TestBPP04BoundaryValueAnalysis(unittest.TestCase):
    def test_bva01_budget_zero_rejected(self):
        bm = BudgetManager()
        self.assertFalse(bm.set_budget("0.00")["success"])

    def test_bva02_budget_min_penny_accepted(self):
        bm = BudgetManager()
        r = bm.set_budget("0.01")
        self.assertTrue(r["success"])
        self.assertEqual(r["budget"], Decimal("0.01"))

    def test_bva03_below_80_percent_is_ok(self):
        bm = BudgetManager("100.00")
        r = bm.calculate_status("79.99")
        self.assertEqual(r["status"], "OK")

    def test_bva04_at_80_percent_is_warning(self):
        bm = BudgetManager("100.00")
        r = bm.calculate_status("80.00")
        self.assertEqual(r["status"], "WARNING")

    def test_bva05_below_100_percent_is_warning(self):
        bm = BudgetManager("100.00")
        r = bm.calculate_status("99.99")
        self.assertEqual(r["status"], "WARNING")

    def test_bva06_at_100_percent_is_reached(self):
        bm = BudgetManager("100.00")
        r = bm.calculate_status("100.00")
        self.assertEqual(r["status"], "REACHED")
        self.assertEqual(r["remaining"], Decimal("0.00"))

    def test_bva07_above_100_percent_is_exceeded(self):
        bm = BudgetManager("100.00")
        r = bm.calculate_status("100.01")
        self.assertEqual(r["status"], "EXCEEDED")
        self.assertEqual(r["remaining"], Decimal("-0.01"))


if __name__ == "__main__":
    unittest.main()