import unittest
from datetime import date, timedelta

from source.accounts.customers import CustomerAccounts
from source.accounts.loyalty import LoyaltyAccounts


class TestRedemptionEquivalence(unittest.TestCase):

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
        self.customer["point_batches"] = [{
            "points": 500,
            "expiry_date": date.today() + timedelta(days=365),
            "transaction_id": "TXN-001"
        }]

    def test_valid_redemption(self):
        result = self.loyalty.redeem_points(
            self.email, 200, 20.00, True
        )
        self.assertEqual(result, (True, 2.00))
        self.assertEqual(self.customer["loyalty_points"], 300)

    def test_unknown_customer(self):
        result, message = self.loyalty.redeem_points(
            "unknown@example.com", 200, 20.00, True
        )
        self.assertFalse(result)

    def test_invalid_points_type(self):
        result, message = self.loyalty.redeem_points(
            self.email, "200", 20.00, True
        )
        self.assertFalse(result)

    def test_zero_points(self):
        result, message = self.loyalty.redeem_points(
            self.email, 0, 20.00, True
        )
        self.assertFalse(result)

    def test_negative_points(self):
        result, message = self.loyalty.redeem_points(
            self.email, -100, 20.00, True
        )
        self.assertFalse(result)

    def test_insufficient_balance(self):
        result, message = self.loyalty.redeem_points(
            self.email, 600, 20.00, True
        )
        self.assertFalse(result)
        self.assertEqual(self.customer["loyalty_points"], 500)

    def test_expired_points(self):
        self.customer["point_batches"][0]["expiry_date"] = (
            date.today() - timedelta(days=1)
        )

        result, message = self.loyalty.redeem_points(
            self.email, 200, 20.00, True
        )
        self.assertFalse(result)
        self.assertEqual(self.customer["loyalty_points"], 500)

    def test_below_minimum(self):
        result, message = self.loyalty.redeem_points(
            self.email, 50, 20.00, True
        )
        self.assertFalse(result)

    def test_invalid_basket_type(self):
        result, message = self.loyalty.redeem_points(
            self.email, 200, "20", True
        )
        self.assertFalse(result)

    def test_zero_basket(self):
        result, message = self.loyalty.redeem_points(
            self.email, 200, 0, True
        )
        self.assertFalse(result)

    def test_negative_basket(self):
        result, message = self.loyalty.redeem_points(
            self.email, 200, -20, True
        )
        self.assertFalse(result)

    def test_discount_exceeds_basket(self):
        result, message = self.loyalty.redeem_points(
            self.email, 300, 2.00, True
        )
        self.assertFalse(result)

    def test_maximum_redemption_exceeded(self):
        result, message = self.loyalty.redeem_points(
            self.email, 300, 5.00, True
        )
        self.assertFalse(result)

    def test_unsuccessful_checkout(self):
        result, message = self.loyalty.redeem_points(
            self.email, 200, 20.00, False
        )
        self.assertFalse(result)
        self.assertEqual(self.customer["loyalty_points"], 500)

    def test_full_balance_redemption(self):
        result = self.loyalty.redeem_points(
            self.email, 500, 20.00, True
        )
        self.assertEqual(result, (True, 5.00))
        self.assertEqual(self.customer["loyalty_points"], 0)
        self.assertEqual(self.customer["point_batches"], [])


if __name__ == "__main__":
    unittest.main()