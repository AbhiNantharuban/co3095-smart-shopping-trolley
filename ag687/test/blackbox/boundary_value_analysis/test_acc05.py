import unittest
from datetime import date, timedelta

from source.accounts.customers import CustomerAccounts
from source.accounts.loyalty import LoyaltyAccounts


class TestRedemptionBoundary(unittest.TestCase):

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

    def redeem(self, points, basket=20.00):
        return self.loyalty.redeem_points(
            self.email, points, basket, True
        )

    #  the minimum redemption boundary

    def test_minimum_minus_one(self):
        self.assertFalse(self.redeem(99)[0])

    def test_minimum_exact(self):
        self.assertEqual(self.redeem(100), (True, 1.00))

    def test_minimum_plus_one(self):
        self.assertEqual(self.redeem(101), (True, 1.01))

    #  available balance boundary

    def test_balance_minus_one(self):
        self.assertEqual(self.redeem(499), (True, 4.99))

    def test_balance_exact(self):
        self.assertEqual(self.redeem(500), (True, 5.00))

    def test_balance_plus_one(self):
        self.assertFalse(self.redeem(501)[0])

    # maximum redemption of 50% of basket value

    def test_maximum_minus_one(self):
        self.assertEqual(self.redeem(249, 5.00), (True, 2.49))

    def test_maximum_exact(self):
        self.assertEqual(self.redeem(250, 5.00), (True, 2.50))

    def test_maximum_plus_one(self):
        self.assertFalse(self.redeem(251, 5.00)[0])

    # expiry date boundary

    def test_expiry_yesterday(self):
        self.customer["point_batches"][0]["expiry_date"] = (
            date.today() - timedelta(days=1)
        )
        self.assertFalse(self.redeem(100)[0])

    def test_expiry_today(self):
        self.customer["point_batches"][0]["expiry_date"] = date.today()
        self.assertFalse(self.redeem(100)[0])

    def test_expiry_tomorrow(self):
        self.customer["point_batches"][0]["expiry_date"] = (
            date.today() + timedelta(days=1)
        )
        self.assertEqual(self.redeem(100), (True, 1.00))

    # basket value boundary for 100 points

    def test_basket_below_required_value(self):
        self.assertFalse(self.redeem(100, 1.99)[0])

    def test_basket_exact_required_value(self):
        self.assertEqual(self.redeem(100, 2.00), (True, 1.00))

    def test_basket_above_required_value(self):
        self.assertEqual(self.redeem(100, 2.01), (True, 1.00))


if __name__ == "__main__":
    unittest.main()