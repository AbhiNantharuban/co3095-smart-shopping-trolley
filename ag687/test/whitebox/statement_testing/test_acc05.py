# ACC-05 - Statement testing
# Loyalty Points Redemption

import unittest
from datetime import date, timedelta

from source.accounts.customers import CustomerAccounts
from source.accounts.loyalty import LoyaltyAccounts


class TestRedemptionStatements(unittest.TestCase):

    def setUp(self):
        self.accounts = CustomerAccounts()
        self.email = "test@example.com"

        self.accounts.register_customer(
            "Test Customer", self.email,
            "07123456789", "Password123!", "Password123!"
        )

        self.loyalty = LoyaltyAccounts(self.accounts)
        self.customer = self.accounts.customers[self.email]

        self.customer["loyalty_points"] = 500

        self.customer["point_batches"] = [
            {
                "points": 500,
                "expiry_date": date.today() + timedelta(days=100),
                "transaction_id": "TXN-001"
            }
        ]

    def test_unknown_customer(self):
        result = self.loyalty.redeem_points(
            "unknown@example.com", 100, 20, True
        )
        self.assertEqual(
            result, (False, "Customer account not found")
        )

    def test_invalid_points_type(self):
        result = self.loyalty.redeem_points(
            self.email, "100", 20, True
        )
        self.assertEqual(
            result, (False, "Invalid number of points")
        )

    def test_zero_points(self):
        result = self.loyalty.redeem_points(
            self.email, 0, 20, True
        )
        self.assertEqual(
            result, (False, "Invalid number of points")
        )

    def test_insufficient_balance(self):
        result = self.loyalty.redeem_points(
            self.email, 600, 20, True
        )
        self.assertEqual(
            result, (False, "Insufficient loyalty points")
        )

    def test_expired_points(self):
        self.customer["point_batches"][0]["expiry_date"] = (
            date.today() - timedelta(days=1)
        )

        result = self.loyalty.redeem_points(
            self.email, 100, 20, True
        )

        self.assertEqual(
            result,
            (False, "Insufficient unexpired loyalty points")
        )

    def test_below_minimum(self):
        result = self.loyalty.redeem_points(
            self.email, 99, 20, True
        )
        self.assertEqual(
            result, (False, "Minimum redemption is 100 points")
        )

    def test_invalid_basket_type(self):
        result = self.loyalty.redeem_points(
            self.email, 100, "20", True
        )
        self.assertEqual(
            result, (False, "Invalid basket value")
        )

    def test_zero_basket_value(self):
        result = self.loyalty.redeem_points(
            self.email, 100, 0, True
        )
        self.assertEqual(
            result, (False, "Invalid basket value")
        )

    def test_discount_exceeds_basket(self):
        result = self.loyalty.redeem_points(
            self.email, 500, 4, True
        )
        self.assertEqual(
            result, (False, "Discount exceeds basket value")
        )

    def test_maximum_discount_exceeded(self):
        result = self.loyalty.redeem_points(
            self.email, 500, 8, True
        )
        self.assertEqual(
            result, (False, "Maximum redemption limit exceeded")
        )

    def test_unsuccessful_checkout(self):
        result = self.loyalty.redeem_points(
            self.email, 100, 20, False
        )
        self.assertEqual(
            result, (False, "Checkout has not been completed")
        )
        self.assertEqual(self.customer["loyalty_points"], 500)

    def test_successful_redemption(self):
        result = self.loyalty.redeem_points(
            self.email, 200, 20, True
        )

        self.assertEqual(result, (True, 2.0))
        self.assertEqual(self.customer["loyalty_points"], 300)
        self.assertEqual(
            self.customer["point_batches"][0]["points"], 300
        )

    def test_loop_break(self):
        self.customer["point_batches"] = [
            {
                "points": 200,
                "expiry_date": date.today() + timedelta(days=30),
                "transaction_id": "TXN-001"
            },
            {
                "points": 300,
                "expiry_date": date.today() + timedelta(days=60),
                "transaction_id": "TXN-002"
            }
        ]

        result = self.loyalty.redeem_points(
            self.email, 200, 20, True
        )

        self.assertEqual(result, (True, 2.0))
        self.assertEqual(self.customer["loyalty_points"], 300)
        self.assertEqual(len(self.customer["point_batches"]), 1)
        self.assertEqual(
            self.customer["point_batches"][0]["points"], 300
        )
        self.assertEqual(
            self.customer["point_batches"][0]["transaction_id"],
            "TXN-002"
        )


if __name__ == "__main__":
    unittest.main()