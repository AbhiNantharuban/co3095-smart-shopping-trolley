
import unittest

from source.accounts.customers import CustomerAccounts
from source.accounts.loyalty import LoyaltyAccounts


class TestAwardPointsConcolic(unittest.TestCase):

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

    # Initial concrete execution
    def test_initial_concrete_execution(self):
        self.assertEqual(
            self.loyalty.award_points(self.email, self.transaction),
            (True, 25)
        )

        self.assertEqual(self.customer["loyalty_points"], 25)

    def test_negate_existing_customer(self):
        self.email = "unknown@example.com"
        self.check_error("Customer account not found")

    def test_negate_transaction_type(self):
        self.transaction = None
        self.check_error("Invalid transaction")

    def test_negate_completed_status(self):
        self.transaction["status"] = "pending"
        self.check_error("Transaction has not been completed")

    def test_negate_transaction_owner(self):
        self.transaction["shopper_id"] = "other@example.com"
        self.check_error("Transaction does not belong to customer")

    def test_negate_id_type(self):
        self.transaction["transaction_id"] = 123
        self.check_error("Invalid transaction ID")

    def test_negate_non_empty_id(self):
        self.transaction["transaction_id"] = ""
        self.check_error("Invalid transaction ID")

    def test_negate_unique_transaction(self):
        self.loyalty.award_points(self.email, self.transaction)

        self.check_error("Points already awarded for transaction")

    def test_negate_numeric_amount(self):
        self.transaction["total"] = "25"
        self.check_error("Invalid transaction amount")

    def test_negate_finite_amount(self):
        self.transaction["total"] = float("inf")
        self.check_error("Invalid transaction amount")

    def test_negate_positive_amount(self):
        self.transaction["total"] = 0
        self.check_error("Invalid transaction amount")

    def test_negate_valid_tier(self):
        self.customer["membership_tier"] = "Invalid"
        self.check_error("Invalid membership tier")

    def test_negate_missing_batch(self):
        self.customer["point_batches"] = []

        self.assertEqual(
            self.loyalty.award_points(self.email, self.transaction),
            (True, 25)
        )

        self.assertEqual(len(self.customer["point_batches"]), 1)

    def test_negate_positive_points(self):
        self.transaction["total"] = 0.50

        self.assertEqual(
            self.loyalty.award_points(self.email, self.transaction),
            (True, 0)
        )

        self.assertEqual(len(self.customer["point_batches"]), 0)

    def test_existing_batch_zero_points(self):
        self.customer["point_batches"] = []
        self.transaction["total"] = 0.50

        self.assertEqual(
            self.loyalty.award_points(self.email, self.transaction),
            (True, 0)
        )

        self.assertEqual(len(self.customer["point_batches"]), 0)


if __name__ == "__main__":
    unittest.main()
