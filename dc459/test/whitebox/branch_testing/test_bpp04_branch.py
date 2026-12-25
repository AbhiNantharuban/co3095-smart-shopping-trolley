import unittest
from source.basket.budget import BudgetManager

class TestBPP04BranchTesting(unittest.TestCase):
    def test_bt01_set_and_update_braches(self):
        bm = BudgetManager()
        self.assertIn("set", bm.set_budget("20.00")["message"])
        self.assertIn("updated", bm.set_budget("30.00")["message"])
        self.assertFalse(bm.set_budget("Infinity")["success"])

    def test_bt02_status_braches(self):
        bm = BudgetManager("50.00")
        self.assertEqual(bm.calculate_status("0.00")["status"], "OK")
        self.assertEqual(bm.calculate_status("40.00")["status"], "WARNING")
        self.assertEqual(bm.calculate_status("50.00")["status"], "REACHED")
        self.assertEqual(bm.calculate_status("60.00")["status"], "EXCEEDED")

if __name__ == "__main__":
    unittest.main()