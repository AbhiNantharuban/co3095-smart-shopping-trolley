# ACC-07 - Equivalence Partitioning
# Loyalty Balance and Points Expiry

import unittest
from copy import deepcopy
from datetime import date, timedelta

from source.accounts.customers import CustomerAccounts
from source.accounts.loyalty import LoyaltyAccounts


class TestBalanceEquivalence(unittest.TestCase):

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

        # Checking the balance should not change the account
        self.assertEqual(self.customer, before)

    def check_rejection(self, message):
        before = deepcopy(self.customer)

        result = self.loyalty.get_loyalty_balance(self.email)

        self.assertEqual(result, (False, message))
        self.assertEqual(self.customer, before)

    # customer account checks

    def test_unknown_customer(self):
        result = self.loyalty.get_loyalty_balance(
            "unknown@example.com"
        )

        self.assertEqual(
            result,
            (False, "Customer account not found")
        )

    def test_invalid_email_type(self):
        result = self.loyalty.get_loyalty_balance(123)

        self.assertEqual(
            result,
            (False, "Invalid customer email")
        )

    def test_normalised_email(self):
        self.set_batches([(100, 60)])

        success, result = self.loyalty.get_loyalty_balance(
            " TEST@EXAMPLE.COM "
        )

        self.assertTrue(success)
        self.assertEqual(result["available_points"], 100)

    # accounts without available points

    def test_new_customer(self):
        self.check_balance(0, 0, 0)

    def test_empty_points_records(self):
        self.set_batches([])

        self.check_balance(0, 0, 0)

    def test_zero_points(self):
        self.set_batches([(0, 15)])

        self.check_balance(0, 0, 0)

    # different expiry groups

    def test_all_points_available(self):
        self.set_batches([(300, 90)])

        self.check_balance(300, 0, 0)

    def test_all_points_expired(self):
        self.set_batches([(200, -10)])

        self.check_balance(0, 200, 0)

    def test_all_points_approaching_expiry(self):
        self.set_batches([(150, 15)])

        self.check_balance(150, 0, 150)

    def test_mixed_expiry_dates(self):
        self.set_batches([
            (100, -5),
            (200, 15),
            (300, 90)
        ])

        self.check_balance(500, 100, 200)

    def test_multiple_expiring_batches(self):
        self.set_batches([
            (100, 10),
            (200, 20),
            (300, 60)
        ])

        self.check_balance(600, 0, 300)

    def test_multiple_expired_batches(self):
        self.set_batches([
            (100, -10),
            (200, -20)
        ])

        self.check_balance(0, 300, 0)

    # Invalid points records

    def test_invalid_records_collection(self):
        self.customer["point_batches"] = "invalid"

        self.check_rejection("Invalid loyalty points records")

    def test_invalid_individual_record(self):
        self.customer["point_batches"] = [100]

        self.check_rejection("Invalid loyalty points record")

    def test_negative_points(self):
        self.set_batches([(-100, 60)])

        self.check_rejection("Invalid recorded points")

    def test_string_points(self):
        self.customer["point_batches"] = [{
            "points": "100",
            "expiry_date": self.today
        }]

        self.check_rejection("Invalid recorded points")

    def test_decimal_points(self):
        self.set_batches([(100.5, 60)])

        self.check_rejection("Invalid recorded points")

    def test_boolean_points(self):
        self.set_batches([(True, 60)])

        self.check_rejection("Invalid recorded points")

    def test_missing_points(self):
        self.customer["point_batches"] = [{
            "expiry_date": self.today
        }]

        self.check_rejection("Invalid recorded points")

    def test_invalid_expiry_date(self):
        self.customer["point_batches"] = [{
            "points": 100,
            "expiry_date": "2027-12-31"
        }]

        self.check_rejection("Invalid expiry date")

    def test_missing_expiry_date(self):
        self.customer["point_batches"] = [{
            "points": 100
        }]

        self.check_rejection("Invalid expiry date")

    def test_valid_batch_followed_by_invalid_batch(self):
        self.set_batches([
            (200, 60),
            (-100, 15)
        ])

        self.check_rejection("Invalid recorded points")


if __name__ == "__main__":
    unittest.main()