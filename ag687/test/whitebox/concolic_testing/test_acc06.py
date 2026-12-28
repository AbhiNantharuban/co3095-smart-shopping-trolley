# ACC-06 - Concolic Testing
# Membership Tier Updates

import unittest

from source.accounts.customers import CustomerAccounts
from source.accounts.loyalty import LoyaltyAccounts


class TestMembershipConcolic(unittest.TestCase):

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

        self.set_membership(300, 6)

    def set_membership(self, spending, purchases, tier="Bronze"):
        self.customer["total_spending"] = spending
        self.customer["purchase_count"] = purchases
        self.customer["membership_tier"] = tier

    def check_membership(self, spending, purchases,
                         expected, tier="Bronze"):

        self.set_membership(spending, purchases, tier)

        result = self.loyalty.update_membership_tier(self.email)

        self.assertEqual(result, (True, expected))

        self.assertEqual(
            self.customer["membership_tier"], expected
        )

        self.assertEqual(
            self.customer["total_spending"], spending
        )

        self.assertEqual(
            self.customer["purchase_count"], purchases
        )

    def check_rejection(self, message):
        original_tier = self.customer["membership_tier"]

        result = self.loyalty.update_membership_tier(self.email)

        self.assertEqual(result, (False, message))

        self.assertEqual(
            self.customer["membership_tier"], original_tier
        )

    # start with a successful Silver upgrade

    def test_initial_concrete_execution(self):
        self.check_membership(300, 6, "Silver")

    # change one validation condition at a time

    def test_negate_customer_exists(self):
        result = self.loyalty.update_membership_tier(
            "unknown@example.com"
        )

        self.assertEqual(
            result,
            (False, "Customer account not found")
        )

    def test_negate_valid_membership(self):
        self.customer["membership_tier"] = "Diamond"

        self.check_rejection("Invalid membership tier")

    def test_negate_spending_type(self):
        self.customer["total_spending"] = "300"

        self.check_rejection("Invalid recorded spending")

    def test_negate_finite_spending(self):
        self.customer["total_spending"] = float("inf")

        self.check_rejection("Invalid recorded spending")

    def test_negate_non_negative_spending(self):
        self.customer["total_spending"] = -100

        self.check_rejection("Invalid recorded spending")

    def test_negate_purchase_type(self):
        self.customer["purchase_count"] = "6"

        self.check_rejection("Invalid purchase count")

    def test_negate_non_negative_purchases(self):
        self.customer["purchase_count"] = -1

        self.check_rejection("Invalid purchase count")

    # change silver eligibility conditions

    def test_negate_silver_spending(self):
        self.check_membership(249.99, 6, "Bronze")

    def test_negate_silver_purchases(self):
        self.check_membership(300, 4, "Bronze")

    def test_silver_exact_requirements(self):
        self.check_membership(250, 5, "Silver")

    # explore gold eligibility

    def test_gold_spending_only(self):
        self.check_membership(500, 6, "Silver")

    def test_gold_purchases_only(self):
        self.check_membership(300, 10, "Silver")

    def test_gold_both_requirements(self):
        self.check_membership(500, 10, "Gold")

    # start from gold and explore platinum eligibility

    def test_platinum_spending_only(self):
        self.check_membership(1000, 10, "Gold")

    def test_platinum_purchases_only(self):
        self.check_membership(500, 20, "Gold")

    def test_platinum_both_requirements(self):
        self.check_membership(1000, 20, "Platinum")

    # check the final upgrade condition

    def test_upgrade_condition_true(self):
        self.check_membership(
            500, 10, "Gold", "Silver"
        )

    def test_upgrade_condition_equal(self):
        self.check_membership(
            300, 6, "Silver", "Silver"
        )

    def test_upgrade_condition_false(self):
        self.check_membership(
            300, 6, "Gold", "Gold"
        )

    def test_platinum_membership_retained(self):
        self.check_membership(
            0, 0, "Platinum", "Platinum"
        )

    # other valid paths through the membership loop

    def test_only_bronze_eligible(self):
        self.check_membership(0, 0, "Bronze")

    def test_all_tiers_eligible(self):
        self.check_membership(1500, 25, "Platinum")

    # check that a second review keeps the same membership

    def test_repeated_membership_review(self):
        first_result = self.loyalty.update_membership_tier(
            self.email
        )

        self.assertEqual(first_result, (True, "Silver"))

        second_result = self.loyalty.update_membership_tier(
            self.email
        )

        self.assertEqual(second_result, (True, "Silver"))

        self.assertEqual(
            self.customer["membership_tier"], "Silver"
        )

        self.assertEqual(
            self.customer["total_spending"], 300
        )

        self.assertEqual(
            self.customer["purchase_count"], 6
        )


if __name__ == "__main__":
    unittest.main()