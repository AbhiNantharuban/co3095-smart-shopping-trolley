
import unittest

from source.accounts.customers import CustomerAccounts
from source.accounts.loyalty import LoyaltyAccounts


class TestAwardPointsBranches(unittest.TestCase):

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

    def test_unknown_account(self):
        result, message = self.loyalty.award_points(
            "unknown@example.com", self.transaction
        )
        self.assertFalse(result)

    def test_invalid_transaction(self):
        result, message = self.loyalty.award_points(
            self.email, None
        )
        self.assertFalse(result)

    def test_incomplete_transaction(self):
        self.transaction["status"] = "failed"
        result, message = self.loyalty.award_points(
            self.email, self.transaction
        )
        self.assertFalse(result)

    def test_incorrect_owner(self):
        self.transaction["shopper_id"] = "other@example.com"
        result, message = self.loyalty.award_points(
            self.email, self.transaction
        )
        self.assertFalse(result)

    def test_invalid_id(self):
        self.transaction["transaction_id"] = ""
        result, message = self.loyalty.award_points(
            self.email, self.transaction
        )
        self.assertFalse(result)

    def test_duplicate_id(self):
        self.loyalty.award_points(self.email, self.transaction)

        result, message = self.loyalty.award_points(
            self.email, self.transaction
        )

        self.assertFalse(result)
        self.assertEqual(self.customer["loyalty_points"], 25)

    def test_invalid_amount_type(self):
        self.transaction["total"] = "25"
        result, message = self.loyalty.award_points(
            self.email, self.transaction
        )
        self.assertFalse(result)

    def test_invalid_amount_value(self):
        self.transaction["total"] = 0
        result, message = self.loyalty.award_points(
            self.email, self.transaction
        )
        self.assertFalse(result)

    def test_invalid_tier(self):
        self.customer["membership_tier"] = "Invalid"
        result, message = self.loyalty.award_points(
            self.email, self.transaction
        )
        self.assertFalse(result)

    def test_new_points_batch(self):
        self.assertNotIn("point_batches", self.customer)

        result = self.loyalty.award_points(
            self.email, self.transaction
        )

        self.assertEqual(result, (True, 25))
        self.assertEqual(len(self.customer["point_batches"]), 1)

    def test_existing_points_batch(self):
        self.assertEqual(
            self.loyalty.award_points(self.email, self.transaction),
            (True, 25)
        )

        self.transaction["transaction_id"] = "TXN-002"
        self.transaction["total"] = 10

        result = self.loyalty.award_points(
            self.email, self.transaction
        )

        self.assertEqual(result, (True, 10))
        self.assertEqual(self.customer["loyalty_points"], 35)
        self.assertEqual(self.customer["total_spending"], 35)
        self.assertEqual(self.customer["purchase_count"], 2)
        self.assertEqual(len(self.customer["point_batches"]), 2)

    def test_zero_points_awarded(self):
        self.transaction["total"] = 0.50

        result = self.loyalty.award_points(
            self.email, self.transaction
        )

        self.assertEqual(result, (True, 0))
        self.assertEqual(self.customer["loyalty_points"], 0)
        self.assertEqual(len(self.customer["point_batches"]), 0)
        self.assertEqual(self.customer["purchase_count"], 1)

class TestSharedTransactionProtection(unittest.TestCase):

    def test_duplicate_across_loyalty_instances(self):
        accounts = CustomerAccounts()
        email = "test@example.com"

        result, message = accounts.register_customer(
            "Test Customer", email, "07123456789",
            "Password123!", "Password123!"
        )
        self.assertTrue(result)

        first_loyalty = LoyaltyAccounts(accounts)
        second_loyalty = LoyaltyAccounts(accounts)

        transaction = {
            "transaction_id": "TXN-001",
            "shopper_id": email,
            "total": 25,
            "status": "completed"
        }

        self.assertEqual(
            first_loyalty.award_points(email, transaction),
            (True, 25)
        )

        self.assertEqual(
            second_loyalty.award_points(email, transaction),
            (False, "Points already awarded for transaction")
        )

        customer = accounts.customers[email]

        self.assertEqual(customer["loyalty_points"], 25)
        self.assertEqual(customer["purchase_count"], 1)
        self.assertEqual(customer["total_spending"], 25)

    def test_invalid_accounts_object(self):
        with self.assertRaises(TypeError):
            LoyaltyAccounts(b"invalid")

    def test_existing_transaction_store(self):
        accounts = CustomerAccounts()

        first_loyalty = LoyaltyAccounts(accounts)
        second_loyalty = LoyaltyAccounts(accounts)

        self.assertIs(
            first_loyalty.awarded_transactions,
            second_loyalty.awarded_transactions
            )


if __name__ == "__main__":
    unittest.main()
