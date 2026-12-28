# ACC-06 - Statement Testing
# Membership Tier Updates

import unittest

from source.accounts.customers import CustomerAccounts
from source.accounts.loyalty import LoyaltyAccounts


class TestMembershipStatements(unittest.TestCase):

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

    def set_membership(self, spending, purchases,
                       tier="Bronze"):

        self.customer["total_spending"] = spending
        self.customer["purchase_count"] = purchases
        self.customer["membership_tier"] = tier

    # Customer lookup rejection statement

    def test_unknown_customer_statement(self):
        result = self.loyalty.update_membership_tier(
            "unknown@example.com"
        )

        self.assertEqual(
            result,
            (False, "Customer account not found")
        )

    # Invalid membership rejection statement

    def test_invalid_membership_statement(self):
        self.set_membership(300, 6, "Diamond")

        result = self.loyalty.update_membership_tier(
            self.email
        )

        self.assertEqual(
            result,
            (False, "Invalid membership tier")
        )

    # Invalid spending type rejection statement

    def test_invalid_spending_type_statement(self):
        self.set_membership("300", 6)

        result = self.loyalty.update_membership_tier(
            self.email
        )

        self.assertEqual(
            result,
            (False, "Invalid recorded spending")
        )

    # Invalid spending value rejection statement

    def test_invalid_spending_value_statement(self):
        self.set_membership(-100, 6)

        result = self.loyalty.update_membership_tier(
            self.email
        )

        self.assertEqual(
            result,
            (False, "Invalid recorded spending")
        )

    # Invalid purchase type rejection statement

    def test_invalid_purchase_type_statement(self):
        self.set_membership(300, "6")

        result = self.loyalty.update_membership_tier(
            self.email
        )

        self.assertEqual(
            result,
            (False, "Invalid purchase count")
        )

    # Negative purchase count rejection statement

    def test_negative_purchase_statement(self):
        self.set_membership(300, -1)

        result = self.loyalty.update_membership_tier(
            self.email
        )

        self.assertEqual(
            result,
            (False, "Invalid purchase count")
        )


    # membership review loop

    def test_bronze_retention_statement(self):
        self.set_membership(100, 2)

        result = self.loyalty.update_membership_tier(
            self.email
        )

        self.assertEqual(result, (True, "Bronze"))

        self.assertEqual(
            self.customer["membership_tier"], "Bronze"
        )

    # membership assignment statement

    def test_silver_assignment_statement(self):
        self.set_membership(300, 6)

        result = self.loyalty.update_membership_tier(
            self.email
        )

        self.assertEqual(result, (True, "Silver"))

        self.assertEqual(
            self.customer["membership_tier"], "Silver"
        )

    def test_gold_assignment_statement(self):
        self.set_membership(750, 15)

        result = self.loyalty.update_membership_tier(
            self.email
        )

        self.assertEqual(result, (True, "Gold"))

        self.assertEqual(
            self.customer["membership_tier"], "Gold"
        )

    def test_platinum_assignment_statement(self):
        self.set_membership(1500, 25)

        result = self.loyalty.update_membership_tier(
            self.email
        )

        self.assertEqual(result, (True, "Platinum"))

        self.assertEqual(
            self.customer["membership_tier"], "Platinum"
        )

    # return without membership assignment

    def test_downgrade_prevention_statement(self):
        self.set_membership(100, 2, "Gold")

        result = self.loyalty.update_membership_tier(
            self.email
        )

        self.assertEqual(result, (True, "Gold"))

        self.assertEqual(
            self.customer["membership_tier"], "Gold"
        )

    # automatic membership review
    # from award_points()

    def test_automatic_membership_review_statement(self):
        self.set_membership(200, 4)

        transaction = {
            "transaction_id": "TXN-STATEMENT-1",
            "shopper_id": self.email,
            "total": 50,
            "status": "completed"
        }

        result = self.loyalty.award_points(
            self.email, transaction
        )

        self.assertEqual(result, (True, 50))

        self.assertEqual(
            self.customer["membership_tier"], "Silver"
        )

        self.assertEqual(
            self.customer["total_spending"], 250
        )

        self.assertEqual(
            self.customer["purchase_count"], 5
        )

    # points calculation using upgraded rate

    def test_upgraded_earning_rate_statement(self):
        self.set_membership(200, 4)

        first_transaction = {
            "transaction_id": "TXN-STATEMENT-2",
            "shopper_id": self.email,
            "total": 50,
            "status": "completed"
        }

        second_transaction = {
            "transaction_id": "TXN-STATEMENT-3",
            "shopper_id": self.email,
            "total": 50,
            "status": "completed"
        }

        first_result = self.loyalty.award_points(
            self.email, first_transaction
        )

        self.assertEqual(first_result, (True, 50))

        self.assertEqual(
            self.customer["membership_tier"], "Silver"
        )

        second_result = self.loyalty.award_points(
            self.email, second_transaction
        )

        self.assertEqual(second_result, (True, 100))

        self.assertEqual(
            self.customer["loyalty_points"], 150
        )

        self.assertEqual(
            self.customer["total_spending"], 300
        )

        self.assertEqual(
            self.customer["purchase_count"], 6
        )


if __name__ == "__main__":
    unittest.main()