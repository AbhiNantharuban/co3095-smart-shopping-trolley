# ACC-06 - Branch Testing
# Membership Tier Updates

import unittest

from source.accounts.customers import CustomerAccounts
from source.accounts.loyalty import LoyaltyAccounts


class TestMembershipBranches(unittest.TestCase):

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

    def check_membership(self, spending, purchases,
                         expected, tier="Bronze"):

        self.set_membership(spending, purchases, tier)

        result = self.loyalty.update_membership_tier(
            self.email
        )

        self.assertEqual(result, (True, expected))

        self.assertEqual(
            self.customer["membership_tier"], expected
        )

    # B1 - customer existence

    def test_customer_not_found_branch(self):
        result = self.loyalty.update_membership_tier(
            "unknown@example.com"
        )

        self.assertEqual(
            result,
            (False, "Customer account not found")
        )

    def test_customer_exists_branch(self):
        self.check_membership(100, 2, "Bronze")

    # B2 - membership validity

    def test_invalid_membership_branch(self):
        self.set_membership(300, 6, "Diamond")

        result = self.loyalty.update_membership_tier(
            self.email
        )

        self.assertEqual(
            result,
            (False, "Invalid membership tier")
        )

    # B3 - spending type validation

    def test_invalid_spending_type_branch(self):
        self.set_membership("300", 6)

        result = self.loyalty.update_membership_tier(
            self.email
        )

        self.assertEqual(
            result,
            (False, "Invalid recorded spending")
        )

    # B4 - spending value validation

    def test_non_finite_spending_branch(self):
        self.set_membership(float("inf"), 6)

        result = self.loyalty.update_membership_tier(
            self.email
        )

        self.assertEqual(
            result,
            (False, "Invalid recorded spending")
        )

    def test_negative_spending_branch(self):
        self.set_membership(-100, 6)

        result = self.loyalty.update_membership_tier(
            self.email
        )

        self.assertEqual(
            result,
            (False, "Invalid recorded spending")
        )

    def test_valid_spending_branch(self):
        self.check_membership(300.50, 6, "Silver")

    # B5 - purchase count type validation

    def test_invalid_purchase_type_branch(self):
        self.set_membership(300, "6")

        result = self.loyalty.update_membership_tier(
            self.email
        )

        self.assertEqual(
            result,
            (False, "Invalid purchase count")
        )

    # B6 - purchase count value validation

    def test_negative_purchase_count_branch(self):
        self.set_membership(300, -1)

        result = self.loyalty.update_membership_tier(
            self.email
        )

        self.assertEqual(
            result,
            (False, "Invalid purchase count")
        )

    # B7 and B8 - membership eligibility loop

    def test_only_bronze_eligible_branch(self):
        self.check_membership(100, 2, "Bronze")

    def test_silver_eligible_branch(self):
        self.check_membership(300, 6, "Silver")

    def test_gold_eligible_branch(self):
        self.check_membership(750, 15, "Gold")

    def test_platinum_eligible_branch(self):
        self.check_membership(1500, 25, "Platinum")


    def test_spending_requirement_not_met_branch(self):
        self.check_membership(100, 25, "Bronze")


    def test_purchase_requirement_not_met_branch(self):
        self.check_membership(1500, 2, "Bronze")


    def test_both_requirements_not_met_branch(self):
        self.check_membership(100, 2, "Bronze")


    def test_both_requirements_met_branch(self):
        self.check_membership(250, 5, "Silver")

    # B9 - Membership upgrade decision

    def test_membership_upgrade_branch(self):
        self.check_membership(
            750, 15, "Gold", "Silver"
        )

    def test_equal_membership_branch(self):
        self.check_membership(
            750, 15, "Gold", "Gold"
        )

    def test_lower_eligibility_branch(self):
        self.check_membership(
            100, 2, "Platinum", "Platinum"
        )

    # Automatic membership review following
    # accepted and rejected transactions

    def test_successful_transaction_upgrade_branch(self):
        self.set_membership(200, 4)

        transaction = {
            "transaction_id": "TXN-BRANCH-1",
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

    def test_unsuccessful_transaction_no_upgrade_branch(self):
        self.set_membership(200, 4)

        transaction = {
            "transaction_id": "TXN-BRANCH-2",
            "shopper_id": self.email,
            "total": 50,
            "status": "pending"
        }

        result = self.loyalty.award_points(
            self.email, transaction
        )

        self.assertEqual(
            result,
            (False, "Transaction has not been completed")
        )

        self.assertEqual(
            self.customer["membership_tier"], "Bronze"
        )

        self.assertEqual(
            self.customer["total_spending"], 200
        )

        self.assertEqual(
            self.customer["purchase_count"], 4
        )

        self.assertEqual(
            self.customer["loyalty_points"], 0
        )

    def test_duplicate_transaction_no_upgrade_branch(self):
        self.set_membership(200, 3)

        transaction = {
            "transaction_id": "TXN-BRANCH-3",
            "shopper_id": self.email,
            "total": 50,
            "status": "completed"
        }

        first_result = self.loyalty.award_points(
            self.email, transaction
        )

        self.assertEqual(first_result, (True, 50))

        self.assertEqual(
            self.customer["membership_tier"], "Bronze"
        )

        second_result = self.loyalty.award_points(
            self.email, transaction
        )

        self.assertEqual(
            second_result,
            (False, "Points already awarded for transaction")
        )

        self.assertEqual(
            self.customer["membership_tier"], "Bronze"
        )

        self.assertEqual(
            self.customer["total_spending"], 250
        )

        self.assertEqual(
            self.customer["purchase_count"], 4
        )

        self.assertEqual(
            self.customer["loyalty_points"], 50
        )


if __name__ == "__main__":
    unittest.main()