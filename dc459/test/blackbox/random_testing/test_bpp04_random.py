import random
import unittest
from decimal import Decimal
from source.basket.budget import BudgetManager


class TestBPP04RandomTesting(unittest.TestCase):
    def test_rt01_random_budgets_and_totals(self):
        rng = random.Random(42)
        for _ in range(30):
            budget = f"{rng.uniform(10.00, 200.00):.2f}"
            total = f"{rng.uniform(0.00, 250.00):.2f}"
            discount = f"{rng.uniform(0.00, 15.00):.2f}"
            bm = BudgetManager(budget)
            r = bm.calculate_status(total, discount=discount)
            self.assertTrue(r["success"])
            self.assertIn(r["status"], ("OK", "WARNING", "REACHED", "EXCEEDED"))
            self.assertEqual(r["remaining"], bm.budget - r["basket_total"])

    def test_rt02_random_invalid_budgets_preserve_existing(self):
        bm = BudgetManager("50.00")
        rng = random.Random(99)
        for _ in range(15):
            bad = f"{rng.uniform(-100.00, 0.00):.2f}"
            r = bm.set_budget(bad)
            self.assertFalse(r["success"])
            self.assertEqual(bm.budget, Decimal("50.00"))


if __name__ == "__main__":
    unittest.main()