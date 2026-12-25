import unittest
from decimal import Decimal
from source.basket.budget import BudgetManager


class TestBPP04EquivalencePartitioning(unittest.TestCase):
    def test_ep01_set_valid_budget(self):
        bm = BudgetManager()
        r = bm.set_budget("50.00")
        self.assertTrue(r["success"])
        self.assertEqual(r["budget"], Decimal("50.00"))

    def test_ep02_invalid_budget_zero_and_negative(self):
        bm = BudgetManager("40.00")
        self.assertFalse(bm.set_budget("0")["success"])
        self.assertFalse(bm.set_budget("-10.00")["success"])
        self.assertEqual(bm.budget, Decimal("40.00"))

    def test_ep03_invalid_budget_type(self):
        bm = BudgetManager("30.00")
        self.assertFalse(bm.set_budget("abc")["success"])
        self.assertFalse(bm.set_budget(True)["success"])
        self.assertEqual(bm.budget, Decimal("30.00"))

    def test_ep04_remove_budget(self):
        bm = BudgetManager("25.00")
        self.assertTrue(bm.remove_budget()["success"])
        self.assertIsNone(bm.budget)
        self.assertFalse(bm.remove_budget()["success"])

    def test_ep05_status_ok(self):
        bm = BudgetManager("100.00")
        r = bm.calculate_status("50.00")
        self.assertTrue(r["success"])
        self.assertEqual(r["status"], "OK")
        self.assertEqual(r["remaining"], Decimal("50.00"))
        self.assertIsNone(r["alert"])

    def test_ep06_status_warning(self):
        bm = BudgetManager("100.00")
        r = bm.calculate_status("85.00")
        self.assertEqual(r["status"], "WARNING")
        self.assertIsNotNone(r["alert"])

    def test_ep07_status_reached_and_exceeded(self):
        bm = BudgetManager("100.00")
        self.assertEqual(bm.calculate_status("100.00")["status"], "REACHED")
        self.assertEqual(bm.calculate_status("115.00")["status"], "EXCEEDED")

    def test_ep08_no_budget_configured(self):
        bm = BudgetManager()
        r = bm.calculate_status("20.00")
        self.assertTrue(r["success"])
        self.assertEqual(r["status"], "NO_BUDGET")
        self.assertIsNone(r["remaining"])


if __name__ == "__main__":
    unittest.main()