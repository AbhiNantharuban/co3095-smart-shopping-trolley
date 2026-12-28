# ACC-06 - Symbolic Execution
# Membership Tier Updates

import unittest

from source.accounts.customers import CustomerAccounts
from source.accounts.loyalty import LoyaltyAccounts


class TestMembershipSymbolic(unittest.TestCase):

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

    # paths where validation fails

    def test_unknown_customer(self):
        result = self.loyalty.update_membership_tier(
            "unknown@example.com"
        )

        self.assertEqual(
            result,
            (False, "Customer account not found")
        )

    def test_invalid_tier(self):
        self.set_membership(300, 6, "Diamond")

        self.check_rejection("Invalid membership tier")

    def test_invalid_spending_type(self):
        self.set_membership("300", 6)

        self.check_rejection("Invalid recorded spending")

    def test_non_finite_spending(self):
        self.set_membership(float("inf"), 6)

        self.check_rejection("Invalid recorded spending")

    def test_nan_spending(self):
        self.set_membership(float("nan"), 6)

        self.check_rejection("Invalid recorded spending")

    def test_negative_spending(self):
        self.set_membership(-100, 6)

        self.check_rejection("Invalid recorded spending")

    def test_invalid_purchase_type(self):
        self.set_membership(300, "6")

        self.check_rejection("Invalid purchase count")

    def test_negative_purchase_count(self):
        self.set_membership(300, -1)

        self.check_rejection("Invalid purchase count")

    # Bronze paths

    def test_bronze_low_spending_and_purchases(self):
        self.check_membership(100, 2, "Bronze")

    def test_bronze_spending_requirement_not_met(self):
        self.check_membership(249.99, 5, "Bronze")

    def test_bronze_purchase_requirement_not_met(self):
        self.check_membership(250, 4, "Bronze")

    # Silver paths

    def test_silver_requirements_met(self):
        self.check_membership(250, 5, "Silver")

    def test_silver_gold_spending_not_met(self):
        self.check_membership(499.99, 10, "Silver")

    def test_silver_gold_purchases_not_met(self):
        self.check_membership(500, 9, "Silver")

    # Gold paths

    def test_gold_requirements_met(self):
        self.check_membership(500, 10, "Gold")

    def test_gold_platinum_spending_not_met(self):
        self.check_membership(999.99, 20, "Gold")

    def test_gold_platinum_purchases_not_met(self):
        self.check_membership(1000, 19, "Gold")

    # Platinum path

    def test_platinum_requirements_met(self):
        self.check_membership(1000, 20, "Platinum")

    # check final membership comparison

    def test_highest_tier_above_current_tier(self):
        self.check_membership(
            750, 15, "Gold", "Silver"
        )

    def test_highest_tier_equals_current_tier(self):
        self.check_membership(
            750, 15, "Gold", "Gold"
        )

    def test_highest_tier_below_current_tier(self):
        self.check_membership(
            100, 2, "Platinum", "Platinum"
        )

    # customer can qualify for several tiers at once

    def test_direct_upgrade_to_platinum(self):
        self.check_membership(
            1500, 25, "Platinum", "Bronze"
        )

    # lowest valid spending and purchase values

    def test_zero_spending_and_purchases(self):
        self.check_membership(0, 0, "Bronze")


if __name__ == "__main__":
    unittest.main()