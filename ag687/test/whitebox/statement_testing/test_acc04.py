
import unittest
from datetime import date, timedelta

from source.accounts.customers import CustomerAccounts
from source.accounts.loyalty import LoyaltyAccounts


class TestAwardPointsStatements(unittest.TestCase):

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
        result = self.loyalty.award_points(
            self.email, self.transaction
        )
        self.assertEqual(result, (False, message))

    def test_unknown_customer(self):
        result = self.loyalty.award_points(
            "unknown@example.com", self.transaction
        )
        self.assertEqual(
            result, (False, "Customer account not found")
        )

    def test_invalid_transaction(self):
        self.transaction = None
        self.check_error("Invalid transaction")

    def test_incomplete_transaction(self):
        self.transaction["status"] = "pending"
        self.check_error("Transaction has not been completed")

    def test_wrong_customer(self):
        self.transaction["shopper_id"] = "other@example.com"
        self.check_error("Transaction does not belong to customer")

    def test_invalid_transaction_id(self):
        self.transaction["transaction_id"] = ""
        self.check_error("Invalid transaction ID")

    def test_duplicate_transaction(self):
        self.loyalty.award_points(self.email, self.transaction)
        self.check_error("Points already awarded for transaction")

    def test_invalid_amount_type(self):
        self.transaction["total"] = "25"
        self.check_error("Invalid transaction amount")

    def test_invalid_amount(self):
        self.transaction["total"] = -1
        self.check_error("Invalid transaction amount")

    def test_invalid_tier(self):
        self.customer["membership_tier"] = "Invalid"
        self.check_error("Invalid membership tier")

    def test_successful_award(self):
        result = self.loyalty.award_points(
            self.email, self.transaction
        )

        self.assertEqual(result, (True, 25))
        self.assertEqual(self.customer["loyalty_points"], 25)
        self.assertEqual(self.customer["total_spending"], 25)
        self.assertEqual(self.customer["purchase_count"], 1)

        batch = self.customer["point_batches"][0]

        self.assertEqual(batch["points"], 25)
        self.assertEqual(batch["transaction_id"], "TXN-001")
        self.assertEqual(
            batch["expiry_date"],
            date.today() + timedelta(days=365)
        )


if __name__ == "__main__":
    unittest.main()
