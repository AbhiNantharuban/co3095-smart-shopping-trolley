
import unittest

from source.accounts.customers import CustomerAccounts
from source.accounts.loyalty import LoyaltyAccounts


class TestAwardPointsBoundary(unittest.TestCase):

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

    def award(self, amount):
        transaction = {
            "transaction_id": "TXN-001",
            "shopper_id": self.email,
            "total": amount,
            "status": "completed"
        }

        return self.loyalty.award_points(
            self.email, transaction
        )

    def test_amount_below_zero(self):
        result, message = self.award(-0.01)
        self.assertFalse(result)
        self.assertEqual(message, "Invalid transaction amount")

    def test_amount_zero(self):
        result, message = self.award(0)
        self.assertFalse(result)
        self.assertEqual(message, "Invalid transaction amount")

    def test_amount_above_zero(self):
        self.assertEqual(self.award(0.01), (True, 0))
        self.assertEqual(self.customer["loyalty_points"], 0)

    def test_amount_below_one_pound(self):
        self.assertEqual(self.award(0.99), (True, 0))

    def test_amount_one_pound(self):
        self.assertEqual(self.award(1.00), (True, 1))

    def test_amount_above_one_pound(self):
        self.assertEqual(self.award(1.01), (True, 1))

    def test_amount_below_two_pounds(self):
        self.assertEqual(self.award(1.99), (True, 1))

    def test_amount_two_pounds(self):
        self.assertEqual(self.award(2.00), (True, 2))

    def test_amount_above_two_pounds(self):
        self.assertEqual(self.award(2.01), (True, 2))

    def test_silver_below_first_point(self):
        self.customer["membership_tier"] = "Silver"
        self.assertEqual(self.award(0.49), (True, 0))

    def test_silver_first_point(self):
        self.customer["membership_tier"] = "Silver"
        self.assertEqual(self.award(0.50), (True, 1))

    def test_silver_above_first_point(self):
        self.customer["membership_tier"] = "Silver"
        self.assertEqual(self.award(0.51), (True, 1))

    def test_platinum_below_first_point(self):
        self.customer["membership_tier"] = "Platinum"
        self.assertEqual(self.award(0.24), (True, 0))

    def test_platinum_first_point(self):
        self.customer["membership_tier"] = "Platinum"
        self.assertEqual(self.award(0.25), (True, 1))

    def test_platinum_above_first_point(self):
        self.customer["membership_tier"] = "Platinum"
        self.assertEqual(self.award(0.26), (True, 1))


if __name__ == "__main__":
    unittest.main()
