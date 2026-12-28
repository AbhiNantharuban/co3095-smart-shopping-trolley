# ACC-06 - Condition Testing
# Membership Tier Updates

import unittest

from source.accounts.customers import CustomerAccounts
from source.accounts.loyalty import LoyaltyAccounts


class TestMembershipConditions(unittest.TestCase):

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

    def check_rejection(self, spending, purchases,
                        message):

        self.set_membership(spending, purchases)

        result = self.loyalty.update_membership_tier(
            self.email
        )

        self.assertEqual(result, (False, message))

        self.assertEqual(
            self.customer["membership_tier"], "Bronze"
        )

    # spending validation - OR condition

    # A = False, B = False
    def test_spending_finite_and_positive(self):
        self.check_membership(300, 6, "Silver")

    # A = False, B = True
    def test_spending_finite_but_negative(self):
        self.check_rejection(
            -100, 6,
            "Invalid recorded spending"
        )

    # A = True, B not evaluated
    def test_spending_positive_infinity(self):
        self.check_rejection(
            float("inf"), 6,
            "Invalid recorded spending"
        )

    # A = True, B not evaluated
    def test_spending_negative_infinity(self):
        self.check_rejection(
            float("-inf"), 6,
            "Invalid recorded spending"
        )

    # A = True, B not evaluated
    def test_spending_nan(self):
        self.check_rejection(
            float("nan"), 6,
            "Invalid recorded spending"
        )

    # minimum valid spending
    def test_spending_zero(self):
        self.check_membership(0, 0, "Bronze")

    # silver eligibility - AND condition

    # A = True, B = True
    def test_silver_both_conditions_true(self):
        self.check_membership(300, 6, "Silver")

    # A = True, B = False
    def test_silver_spending_true_purchases_false(self):
        self.check_membership(300, 2, "Bronze")

    # A = False, B not evaluated
    def test_silver_spending_false_purchases_sufficient(self):
        self.check_membership(100, 6, "Bronze")

    # A = False, B not evaluated
    def test_silver_both_inputs_below_requirements(self):
        self.check_membership(100, 2, "Bronze")

    # gold eligibility - AND condition

    def test_gold_both_conditions_true(self):
        self.check_membership(750, 15, "Gold")

    def test_gold_spending_true_purchases_false(self):
        self.check_membership(750, 6, "Silver")

    def test_gold_spending_false_purchases_sufficient(self):
        self.check_membership(300, 15, "Silver")

    def test_gold_both_inputs_below_requirements(self):
        self.check_membership(300, 6, "Silver")

    # platinum eligibility - AND condition

    def test_platinum_both_conditions_true(self):
        self.check_membership(1500, 25, "Platinum")

    def test_platinum_spending_true_purchases_false(self):
        self.check_membership(1500, 15, "Gold")

    def test_platinum_spending_false_purchases_sufficient(self):
        self.check_membership(750, 25, "Gold")

    def test_platinum_both_inputs_below_requirements(self):
        self.check_membership(750, 15, "Gold")

    # exact data type conditions

    def test_boolean_spending_rejected(self):
        self.check_rejection(
            True, 6,
            "Invalid recorded spending"
        )

    def test_boolean_purchase_count_rejected(self):
        self.check_rejection(
            300, True,
            "Invalid purchase count"
        )

    def test_float_purchase_count_rejected(self):
        self.check_rejection(
            300, 6.5,
            "Invalid purchase count"
        )

    # membership upgrade comparison

    # highest eligible tier > current tier
    def test_upgrade_condition_true(self):
        self.check_membership(
            750, 15, "Gold", "Silver"
        )

    # highest eligible tier == current tier
    def test_upgrade_condition_equal(self):
        self.check_membership(
            750, 15, "Gold", "Gold"
        )

    # highest eligible tier < current tier
    def test_upgrade_condition_lower(self):
        self.check_membership(
            100, 2, "Platinum", "Platinum"
        )


if __name__ == "__main__":
    unittest.main()