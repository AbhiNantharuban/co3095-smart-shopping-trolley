import unittest
from decimal import Decimal
from source.basket.budget import BudgetManager


class TestBPP04StatementTesting(unittest.TestCase):
    def test_st01_init_invalid_raises(self):
        with self.assertRaises(ValueError):
            BudgetManager("-5.00")

    def test_st02_validate_amount_paths(self):
        bm = BudgetManager()
        self.assertFalse(bm.set_budget(True)["success"])
        self.assertFalse(bm.set_budget("not-a-number")["success"])
        self.assertFalse(bm.set_budget("NaN")["success"])
        self.assertFalse(bm.set_budget("0")["success"])
        self.assertTrue(bm.set_budget("10.00")["success"])
        self.assertFalse(bm.calculate_status("-1")["success"])
        self.assertFalse(bm.calculate_status("5", discount="-1")["success"])

    def test_st03_remove_and_all_status_paths(self):
        bm = BudgetManager()
        self.assertFalse(bm.remove_budget()["success"])
        self.assertEqual(bm.calculate_status("5.00")["status"], "NO_BUDGET")
        bm.set_budget("100.00")
        self.assertEqual(bm.calculate_status("50.00")["status"], "OK")
        self.assertEqual(bm.calculate_status("85.00")["status"], "WARNING")
        self.assertEqual(bm.calculate_status("100.00")["status"], "REACHED")
        self.assertEqual(bm.calculate_status("120.00")["status"], "EXCEEDED")
        self.assertTrue(bm.remove_budget()["success"])


if __name__ == "__main__":
    unittest.main()