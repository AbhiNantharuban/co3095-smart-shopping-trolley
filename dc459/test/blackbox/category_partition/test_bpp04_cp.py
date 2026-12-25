import unittest
from decimal import Decimal
from source.basket.budget import BudgetManager


class TestBPP04CategoryPartition(unittest.TestCase):
    def test_cp01_set_then_update_budget(self):
        bm = BudgetManager()
        self.assertTrue(bm.set_budget("50.00")["success"])
        r = bm.set_budget("75.00")
        self.assertTrue(r["success"])
        self.assertIn("updated", r["message"])
        self.assertEqual(r["budget"], Decimal("75.00"))

    def test_cp02_discount_reduces_warning_to_ok(self):
        bm = BudgetManager("50.00")
        self.assertEqual(bm.calculate_status("45.00")["status"], "WARNING")
        r = bm.calculate_status("45.00", discount="10.00")
        self.assertEqual(r["status"], "OK")
        self.assertEqual(r["basket_total"], Decimal("35.00"))

    def test_cp03_discount_larger_than_total_clamps_to_zero(self):
        bm = BudgetManager("50.00")
        r = bm.calculate_status("10.00", discount="20.00")
        self.assertEqual(r["basket_total"], Decimal("0.00"))
        self.assertEqual(r["remaining"], Decimal("50.00"))

    def test_cp04_invalid_basket_total_and_discount(self):
        bm = BudgetManager("50.00")
        self.assertFalse(bm.calculate_status("-5.00")["success"])
        self.assertFalse(bm.calculate_status("10.00", discount="-1.00")["success"])


if __name__ == "__main__":
    unittest.main()