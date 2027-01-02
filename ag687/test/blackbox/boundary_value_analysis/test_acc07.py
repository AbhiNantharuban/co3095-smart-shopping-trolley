# ACC-07 - Boundary Value Analysis
# Loyalty Balance and Points Expiry

import unittest
from copy import deepcopy
from datetime import date, timedelta

from source.accounts.customers import CustomerAccounts
from source.accounts.loyalty import LoyaltyAccounts


class TestBalanceBoundaries(unittest.TestCase):

    def setUp(self):
        self.accounts = CustomerAccounts()
        self.email = "test@example.com"

        self.accounts.register_customer(
            "Test Customer",
            self.email,
            "07123456789",
            "Password123!",
            "Password123!"
        )

        self.loyalty = LoyaltyAccounts(self.accounts)
        self.customer = self.accounts.customers[self.email]
        self.today = date.today()

    def set_batches(self, records):
        self.customer["point_batches"] = []

        for points, days in records:
            self.customer["point_batches"].append({
                "points": points,
                "expiry_date": self.today + timedelta(days=days)
            })

        self.customer["loyalty_points"] = sum(
            points for points, days in records
        )

    def check_balance(self, available, expired, expiring):
        before = deepcopy(self.customer)

        success, result = self.loyalty.get_loyalty_balance(
            self.email
        )

        self.assertTrue(success)
        self.assertEqual(result["available_points"], available)
        self.assertEqual(result["expired_points"], expired)
        self.assertEqual(result["expiring_points"], expiring)

        if expiring > 0:
            self.assertEqual(
                result["warning"],
                f"{expiring} loyalty points are due "
                "to expire within 30 days"
            )
        else:
            self.assertIsNone(result["warning"])

        self.assertEqual(self.customer, before)

    # minimum points boundary

    def test_points_below_zero(self):
        self.set_batches([(-1, 60)])

        before = deepcopy(self.customer)

        result = self.loyalty.get_loyalty_balance(self.email)

        self.assertEqual(
            result,
            (False, "Invalid recorded points")
        )

        self.assertEqual(self.customer, before)

    def test_points_at_zero(self):
        self.set_batches([(0, 60)])

        self.check_balance(0, 0, 0)

    def test_points_above_zero(self):
        self.set_batches([(1, 60)])

        self.check_balance(1, 0, 0)

    # expiry boundary

    def test_expired_yesterday(self):
        self.set_batches([(100, -1)])

        self.check_balance(0, 100, 0)

    def test_expiry_today(self):
        self.set_batches([(100, 0)])

        self.check_balance(0, 100, 0)

    def test_expiry_tomorrow(self):
        self.set_batches([(100, 1)])

        self.check_balance(100, 0, 100)

    # 30 day warning boundary

    def test_warning_below_threshold(self):
        self.set_batches([(100, 29)])

        self.check_balance(100, 0, 100)

    def test_warning_at_threshold(self):
        self.set_batches([(100, 30)])

        self.check_balance(100, 0, 100)

    def test_warning_above_threshold(self):
        self.set_batches([(100, 31)])

        self.check_balance(100, 0, 0)

    # points approaching expiry

    def test_zero_expiring_points(self):
        self.set_batches([(0, 30)])

        self.check_balance(0, 0, 0)

    def test_one_expiring_point(self):
        self.set_batches([(1, 30)])

        self.check_balance(1, 0, 1)

    def test_two_expiring_points(self):
        self.set_batches([(2, 30)])

        self.check_balance(2, 0, 2)

    # number of points records

    def test_zero_batches(self):
        self.set_batches([])

        self.check_balance(0, 0, 0)

    def test_one_batch(self):
        self.set_batches([(100, 31)])

        self.check_balance(100, 0, 0)

    def test_two_batches(self):
        self.set_batches([
            (100, 30),
            (200, 31)
        ])

        self.check_balance(300, 0, 100)

    # combined boundary values

    def test_combined_expiry_boundaries(self):
        self.set_batches([
            (100, -1),
            (100, 0),
            (100, 1)
        ])

        self.check_balance(100, 200, 100)

    def test_combined_warning_boundaries(self):
        self.set_batches([
            (100, 29),
            (100, 30),
            (100, 31)
        ])

        self.check_balance(300, 0, 200)

    def test_all_date_boundaries(self):
        self.set_batches([
            (100, -1),
            (100, 0),
            (100, 1),
            (100, 29),
            (100, 30),
            (100, 31)
        ])

        self.check_balance(400, 200, 300)

    def test_zero_points_on_expiry_date(self):
        self.set_batches([(0, 0)])

        self.check_balance(0, 0, 0)

    def test_one_point_on_expiry_date(self):
        self.set_batches([(1, 0)])

        self.check_balance(0, 1, 0)


    def test_large_points_balance(self):
        self.set_batches([(1000000, 30)])

        self.check_balance(1000000, 0, 1000000)


if __name__ == "__main__":
    unittest.main()