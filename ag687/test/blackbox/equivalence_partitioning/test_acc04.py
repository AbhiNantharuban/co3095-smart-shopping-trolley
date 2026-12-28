
import unittest

from source.accounts.customers import CustomerAccounts
from source.accounts.loyalty import LoyaltyAccounts


class TestAwardPointsEquivalence(unittest.TestCase):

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
            "total": 25.00,
            "status": "completed"
        }

    def test_valid_bronze_transaction(self):
        result, points = self.loyalty.award_points(
            self.email, self.transaction
        )

        self.assertTrue(result)
        self.assertEqual(points, 25)
        self.assertEqual(self.customer["loyalty_points"], 25)

    def test_valid_silver_transaction(self):
        self.customer["membership_tier"] = "Silver"

        result, points = self.loyalty.award_points(
            self.email, self.transaction
        )

        self.assertTrue(result)
        self.assertEqual(points, 50)

    def test_valid_gold_transaction(self):
        self.customer["membership_tier"] = "Gold"

        result, points = self.loyalty.award_points(
            self.email, self.transaction
        )

        self.assertTrue(result)
        self.assertEqual(points, 75)

    def test_valid_platinum_transaction(self):
        self.customer["membership_tier"] = "Platinum"

        result, points = self.loyalty.award_points(
            self.email, self.transaction
        )

        self.assertTrue(result)
        self.assertEqual(points, 100)

    def test_unknown_customer(self):
        result, message = self.loyalty.award_points(
            "unknown@example.com", self.transaction
        )

        self.assertFalse(result)
        self.assertEqual(message, "Customer account not found")

    def test_invalid_transaction(self):
        result, message = self.loyalty.award_points(
            self.email, None
        )

        self.assertFalse(result)
        self.assertEqual(message, "Invalid transaction")

    def test_incomplete_transaction(self):
        self.transaction["status"] = "pending"

        result, message = self.loyalty.award_points(
            self.email, self.transaction
        )

        self.assertFalse(result)
        self.assertEqual(
            message, "Transaction has not been completed"
        )
        self.assertEqual(self.customer["loyalty_points"], 0)

    def test_transaction_belongs_to_another_customer(self):
        self.transaction["shopper_id"] = "other@example.com"

        result, message = self.loyalty.award_points(
            self.email, self.transaction
        )

        self.assertFalse(result)
        self.assertEqual(
            message, "Transaction does not belong to customer"
        )

    def test_invalid_transaction_id(self):
        self.transaction["transaction_id"] = ""

        result, message = self.loyalty.award_points(
            self.email, self.transaction
        )

        self.assertFalse(result)
        self.assertEqual(message, "Invalid transaction ID")

    def test_duplicate_transaction(self):
        self.loyalty.award_points(
            self.email, self.transaction
        )

        result, message = self.loyalty.award_points(
            self.email, self.transaction
        )

        self.assertFalse(result)
        self.assertEqual(
            message, "Points already awarded for transaction"
        )
        self.assertEqual(self.customer["loyalty_points"], 25)
        self.assertEqual(self.customer["purchase_count"], 1)
        self.assertEqual(self.customer["total_spending"], 25.0)

    def test_invalid_amount_type(self):
        self.transaction["total"] = "25"

        result, message = self.loyalty.award_points(
            self.email, self.transaction
        )

        self.assertFalse(result)
        self.assertEqual(message, "Invalid transaction amount")

    def test_negative_amount(self):
        self.transaction["total"] = -25

        result, message = self.loyalty.award_points(
            self.email, self.transaction
        )

        self.assertFalse(result)
        self.assertEqual(message, "Invalid transaction amount")

    def test_invalid_membership_tier(self):
        self.customer["membership_tier"] = "Unknown"

        result, message = self.loyalty.award_points(
            self.email, self.transaction
        )

        self.assertFalse(result)
        self.assertEqual(message, "Invalid membership tier")
        self.assertEqual(self.customer["loyalty_points"], 0)

    def test_customer_records_updated(self):
        result, points = self.loyalty.award_points(
            self.email, self.transaction
        )

        self.assertTrue(result)
        self.assertEqual(points, 25)
        self.assertEqual(self.customer["loyalty_points"], 25)
        self.assertEqual(self.customer["total_spending"], 25.0)
        self.assertEqual(self.customer["purchase_count"], 1)


if __name__ == "__main__":
    unittest.main()
