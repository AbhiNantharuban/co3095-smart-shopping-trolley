import unittest
from source.basket.budget import BudgetManager


class TestBPP04LoopTesting(unittest.TestCase):
    def test_lt01_sequential_basket_updates(self):
        """Simulate repeated product additions/removals recalculating budget status."""
        bm = BudgetManager("100.00")
        totals = ["0.00", "25.00", "55.00", "80.00", "100.00", "110.00", "70.00"]
        expected = ["OK", "OK", "OK", "WARNING", "REACHED", "EXCEEDED", "OK"]
        for total, exp in zip(totals, expected):
            r = bm.calculate_status(total)
            self.assertEqual(r["status"], exp)


if __name__ == "__main__":
    unittest.main()