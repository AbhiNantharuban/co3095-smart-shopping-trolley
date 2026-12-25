import unittest
from source.basket.budget import BudgetManager


class TestBPP04ConditionTesting(unittest.TestCase):
    def test_ct01_validation_conditions(self):
        bm = BudgetManager("50.00")
        self.assertFalse(bm.set_budget(False)["success"])
        self.assertFalse(bm.set_budget("NaN")["success"])
        self.assertFalse(bm.set_budget("Infinity")["success"])
        self.assertFalse(bm.set_budget("0.00")["success"])
        self.assertFalse(bm.set_budget("-0.01")["success"])
        self.assertFalse(bm.calculate_status("-0.01")["success"])
        self.assertFalse(bm.calculate_status("10.00", discount="bad")["success"])


if __name__ == "__main__":
    unittest.main()