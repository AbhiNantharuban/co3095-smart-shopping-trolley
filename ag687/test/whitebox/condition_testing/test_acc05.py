# ACC-05 - Condition testing
# Loyalty Points Redemption

import unittest
from datetime import date, timedelta

from source.accounts.customers import CustomerAccounts
from source.accounts.loyalty import LoyaltyAccounts


class TestRedemptionConditions(unittest.TestCase):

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

    def test_basket_not_finite(self):
        result = self.loyalty.redeem_points(
            self.email, 100, float("inf"), True
        )

        self.assertEqual(result, (False, "Invalid basket value"))

    def test_basket_nan(self):
        result = self.loyalty.redeem_points(
            self.email, 100, float("nan"), True
        )

        self.assertEqual(result, (False, "Invalid basket value"))

    def test_basket_finite_but_zero(self):
        result = self.loyalty.redeem_points(
            self.email, 100, 0, True
        )

        self.assertEqual(result, (False, "Invalid basket value"))

    def test_basket_finite_but_negative(self):
        result = self.loyalty.redeem_points(
            self.email, 100, -20, True
        )

        self.assertEqual(result, (False, "Invalid basket value"))

    def test_basket_finite_and_positive(self):
        result = self.loyalty.redeem_points(
            self.email, 100, 20, True
        )

        self.assertEqual(result, (True, 1.0))
        self.assertEqual(self.customer["loyalty_points"], 400)

    def test_boolean_requested_points(self):
        result = self.loyalty.redeem_points(
            self.email, True, 20, True
        )

        self.assertEqual(result, (False, "Invalid number of points"))

    def test_boolean_basket_value(self):
        result = self.loyalty.redeem_points(
            self.email, 100, True, True
        )

        self.assertEqual(result, (False, "Invalid basket value"))

    def test_checkout_false(self):
        result = self.loyalty.redeem_points(
            self.email, 100, 20, False
        )

        self.assertEqual(
            result, (False, "Checkout has not been completed")
        )

        self.assertEqual(self.customer["loyalty_points"], 500)

    def test_checkout_truthy_integer(self):
        result = self.loyalty.redeem_points(
            self.email, 100, 20, 1
        )

        self.assertEqual(
            result, (False, "Checkout has not been completed")
        )

        self.assertEqual(self.customer["loyalty_points"], 500)

    def test_checkout_true(self):
        result = self.loyalty.redeem_points(
            self.email, 100, 20, True
        )

        self.assertEqual(result, (True, 1.0))
        self.assertEqual(self.customer["loyalty_points"], 400)


if __name__ == "__main__":
    unittest.main()