
import unittest

from source.accounts.customers import CustomerAccounts
from source.accounts.loyalty import LoyaltyAccounts


class TestAwardPointsCategoryPartition(unittest.TestCase):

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

        self.transaction = {
            "transaction_id": "TXN-001",
            "shopper_id": self.email,
            "total": 25,
            "status": "completed"
        }

    def check_rejection(self, expected_message):
        balance = self.customer["loyalty_points"]
        spending = self.customer["total_spending"]
        purchases = self.customer["purchase_count"]

        result, message = self.loyalty.award_points(
            self.email, self.transaction
        )

        self.assertFalse(result)
        self.assertEqual(message, expected_message)
        self.assertEqual(self.customer["loyalty_points"], balance)
        self.assertEqual(self.customer["total_spending"], spending)
        self.assertEqual(self.customer["purchase_count"], purchases)

    def check_valid_transaction(self, tier, amount, expected_points):
        self.customer["membership_tier"] = tier
        self.transaction["total"] = amount

        result, points = self.loyalty.award_points(
            self.email, self.transaction
        )

        self.assertTrue(result)
        self.assertEqual(points, expected_points)
        self.assertEqual(
            self.customer["loyalty_points"], expected_points
        )
        self.assertEqual(self.customer["total_spending"], amount)
        self.assertEqual(self.customer["purchase_count"], 1)

    # Error frames

    def test_unknown_customer(self):
        result, message = self.loyalty.award_points(
            "unknown@example.com", self.transaction
        )

        self.assertFalse(result)
        self.assertEqual(message, "Customer account not found")
        self.assertEqual(self.customer["loyalty_points"], 0)

    def test_invalid_transaction_type(self):
        self.transaction = None
        self.check_rejection("Invalid transaction")

    def test_incomplete_transaction(self):
        self.transaction["status"] = "pending"
        self.check_rejection("Transaction has not been completed")

    def test_different_customer(self):
        self.transaction["shopper_id"] = "other@example.com"
        self.check_rejection("Transaction does not belong to customer")

    def test_empty_transaction_id(self):
        self.transaction["transaction_id"] = ""
        self.check_rejection("Invalid transaction ID")

    def test_whitespace_transaction_id(self):
        self.transaction["transaction_id"] = "   "
        self.check_rejection("Invalid transaction ID")

    def test_invalid_transaction_id_type(self):
        self.transaction["transaction_id"] = 123
        self.check_rejection("Invalid transaction ID")

    def test_duplicate_transaction_id(self):
        self.assertEqual(
            self.loyalty.award_points(self.email, self.transaction),
            (True, 25)
        )

        self.check_rejection("Points already awarded for transaction")

    def test_zero_amount(self):
        self.transaction["total"] = 0
        self.check_rejection("Invalid transaction amount")

    def test_negative_amount(self):
        self.transaction["total"] = -25
        self.check_rejection("Invalid transaction amount")

    def test_invalid_amount_type(self):
        self.transaction["total"] = "25"
        self.check_rejection("Invalid transaction amount")

    def test_infinite_amount(self):
        self.transaction["total"] = float("inf")
        self.check_rejection("Invalid transaction amount")

    def test_nan_amount(self):
        self.transaction["total"] = float("nan")
        self.check_rejection("Invalid transaction amount")

    def test_invalid_membership_tier(self):
        self.customer["membership_tier"] = "Unknown"
        self.check_rejection("Invalid membership tier")

    # Valid whole amount frames

    def test_whole_amount_bronze(self):
        self.check_valid_transaction("Bronze", 25, 25)

    def test_whole_amount_silver(self):
        self.check_valid_transaction("Silver", 25, 50)

    def test_whole_amount_gold(self):
        self.check_valid_transaction("Gold", 25, 75)

    def test_whole_amount_platinum(self):
        self.check_valid_transaction("Platinum", 25, 100)

    # Valid fractional amount frames

    def test_fractional_amount_bronze(self):
        self.check_valid_transaction("Bronze", 25.75, 25)

    def test_fractional_amount_silver(self):
        self.check_valid_transaction("Silver", 25.75, 51)

    def test_fractional_amount_gold(self):
        self.check_valid_transaction("Gold", 25.75, 77)

    def test_fractional_amount_platinum(self):
        self.check_valid_transaction("Platinum", 25.75, 103)


if __name__ == "__main__":
    unittest.main()
