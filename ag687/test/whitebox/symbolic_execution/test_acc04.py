
import unittest

from source.accounts.customers import CustomerAccounts
from source.accounts.loyalty import LoyaltyAccounts


class TestAwardPointsSymbolic(unittest.TestCase):

    def setUp(self):
        self.accounts = CustomerAccounts()
        self.email = "test@example.com"

        self.accounts.register_customer(
            "Test Customer", self.email,
            "07123456789", "Password123!", "Password123!"
        )

        self.loyalty = LoyaltyAccounts(self.accounts)
        self.customer = self.accounts.customers[self.email]

        self.transaction = {
            "transaction_id": "TXN-001",
            "shopper_id": self.email,
            "total": 25,
            "status": "completed"
        }

    def check_error(self, message):
        self.assertEqual(
            self.loyalty.award_points(
                self.email, self.transaction
            ),
            (False, message)
        )

    def test_unknown_customer(self):
        self.email = "unknown@example.com"
        self.check_error("Customer account not found")

    def test_invalid_transaction(self):
        self.transaction = None
        self.check_error("Invalid transaction")

    def test_incomplete_transaction(self):
        self.transaction["status"] = "pending"
        self.check_error("Transaction has not been completed")

    def test_wrong_transaction_owner(self):
        self.transaction["shopper_id"] = "other@example.com"
        self.check_error("Transaction does not belong to customer")

    def test_non_string_transaction_id(self):
        self.transaction["transaction_id"] = 123
        self.check_error("Invalid transaction ID")

    def test_empty_transaction_id(self):
        self.transaction["transaction_id"] = ""
        self.check_error("Invalid transaction ID")

    def test_duplicate_transaction(self):
        self.assertEqual(
            self.loyalty.award_points(self.email, self.transaction),
            (True, 25)
        )

        self.check_error("Points already awarded for transaction")

        self.assertEqual(self.customer["loyalty_points"], 25)

    def test_invalid_amount_type(self):
        self.transaction["total"] = "25"
        self.check_error("Invalid transaction amount")

    def test_non_finite_amount(self):
        self.transaction["total"] = float("inf")
        self.check_error("Invalid transaction amount")

    def test_non_positive_amount(self):
        self.transaction["total"] = 0
        self.check_error("Invalid transaction amount")

    def test_invalid_membership_tier(self):
        self.customer["membership_tier"] = "Invalid"
        self.check_error("Invalid membership tier")

    def test_successful_points_award(self):
        self.assertEqual(
            self.loyalty.award_points(self.email, self.transaction),
            (True, 25)
        )

        self.assertEqual(self.customer["loyalty_points"], 25)
        self.assertEqual(len(self.customer["point_batches"]), 1)

    def test_zero_points_award(self):
        self.transaction["total"] = 0.50

        self.assertEqual(
            self.loyalty.award_points(self.email, self.transaction),
            (True, 0)
        )

        self.assertEqual(len(self.customer["point_batches"]), 0)

    def test_existing_points_batch(self):
        self.loyalty.award_points(self.email, self.transaction)

        self.transaction["transaction_id"] = "TXN-002"

        self.assertEqual(
            self.loyalty.award_points(self.email, self.transaction),
            (True, 25)
        )

        self.assertEqual(len(self.customer["point_batches"]), 2)
        self.assertEqual(self.customer["loyalty_points"], 50)

    def test_existing_batch_zero_points(self):
        self.loyalty.award_points(self.email, self.transaction)

        self.transaction["transaction_id"] = "TXN-002"
        self.transaction["total"] = 0.50

        self.assertEqual(
            self.loyalty.award_points(self.email, self.transaction),
            (True, 0)
        )

        self.assertEqual(len(self.customer["point_batches"]), 1)
        self.assertEqual(self.customer["loyalty_points"], 25)


if __name__ == "__main__":
    unittest.main()
