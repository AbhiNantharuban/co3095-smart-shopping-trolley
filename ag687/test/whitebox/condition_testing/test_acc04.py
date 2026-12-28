
import unittest

from source.accounts.customers import CustomerAccounts
from source.accounts.loyalty import LoyaltyAccounts


class TestAwardPointsConditions(unittest.TestCase):

    def setUp(self):
        self.accounts = CustomerAccounts()
        self.email = "test@example.com"

        self.accounts.register_customer(
            "Test Customer", self.email,
            "07123456789", "Password123!", "Password123!"
        )

        self.loyalty = LoyaltyAccounts(self.accounts)

        self.transaction = {
            "transaction_id": "TXN-001",
            "shopper_id": self.email,
            "total": 25,
            "status": "completed"
        }

    def test_id_not_string(self):
        self.transaction["transaction_id"] = 123

        self.assertEqual(
            self.loyalty.award_points(self.email, self.transaction),
            (False, "Invalid transaction ID")
        )

    def test_id_empty_string(self):
        self.transaction["transaction_id"] = ""

        self.assertEqual(
            self.loyalty.award_points(self.email, self.transaction),
            (False, "Invalid transaction ID")
        )

    def test_id_whitespace(self):
        self.transaction["transaction_id"] = "   "

        self.assertEqual(
            self.loyalty.award_points(self.email, self.transaction),
            (False, "Invalid transaction ID")
        )

    def test_id_valid_string(self):
        self.assertEqual(
            self.loyalty.award_points(self.email, self.transaction),
            (True, 25)
        )

    def test_amount_not_finite(self):
        self.transaction["total"] = float("inf")

        self.assertEqual(
            self.loyalty.award_points(self.email, self.transaction),
            (False, "Invalid transaction amount")
        )

    def test_amount_nan(self):
        self.transaction["total"] = float("nan")

        self.assertEqual(
            self.loyalty.award_points(self.email, self.transaction),
            (False, "Invalid transaction amount")
        )

    def test_amount_finite_and_zero(self):
        self.transaction["total"] = 0

        self.assertEqual(
            self.loyalty.award_points(self.email, self.transaction),
            (False, "Invalid transaction amount")
        )

    def test_amount_finite_and_negative(self):
        self.transaction["total"] = -25

        self.assertEqual(
            self.loyalty.award_points(self.email, self.transaction),
            (False, "Invalid transaction amount")
        )

    def test_amount_finite_and_positive(self):
        self.transaction["total"] = 25.75

        self.assertEqual(
            self.loyalty.award_points(self.email, self.transaction),
            (True, 25)
        )

    def test_boolean_amount(self):
        self.transaction["total"] = True

        self.assertEqual(
            self.loyalty.award_points(self.email, self.transaction),
            (False, "Invalid transaction amount")
        )


if __name__ == "__main__":
    unittest.main()
