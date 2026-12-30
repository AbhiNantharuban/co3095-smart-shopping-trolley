# ACC-06 - Equivalence Partitioning
# Membership Tier Updates

import unittest

from source.accounts.customers import CustomerAccounts
from source.accounts.loyalty import LoyaltyAccounts


class TestMembershipEquivalence(unittest.TestCase):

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

    # valid membership partitions

    def test_bronze_membership(self):
        self.set_membership(100, 2)

        result = self.loyalty.update_membership_tier(self.email)

        self.assertEqual(result, (True, "Bronze"))
        self.assertEqual(
            self.customer["membership_tier"], "Bronze"
        )

    def test_silver_membership(self):
        self.set_membership(300, 6)

        result = self.loyalty.update_membership_tier(self.email)

        self.assertEqual(result, (True, "Silver"))
        self.assertEqual(
            self.customer["membership_tier"], "Silver"
        )

    def test_gold_membership(self):
        self.set_membership(750, 15)

        result = self.loyalty.update_membership_tier(self.email)

        self.assertEqual(result, (True, "Gold"))
        self.assertEqual(
            self.customer["membership_tier"], "Gold"
        )

    def test_platinum_membership(self):
        self.set_membership(1500, 25)

        result = self.loyalty.update_membership_tier(self.email)

        self.assertEqual(result, (True, "Platinum"))
        self.assertEqual(
            self.customer["membership_tier"], "Platinum"
        )

    # spending and purchase partitions

    def test_sufficient_spending_only(self):
        self.set_membership(1500, 0)

        result = self.loyalty.update_membership_tier(self.email)

        self.assertEqual(result, (True, "Bronze"))

    def test_sufficient_purchases_only(self):
        self.set_membership(0, 25)

        result = self.loyalty.update_membership_tier(self.email)

        self.assertEqual(result, (True, "Bronze"))

    def test_gold_spending_silver_purchases(self):
        self.set_membership(750, 6)

        result = self.loyalty.update_membership_tier(self.email)

        self.assertEqual(result, (True, "Silver"))

    def test_silver_spending_gold_purchases(self):
        self.set_membership(300, 15)

        result = self.loyalty.update_membership_tier(self.email)

        self.assertEqual(result, (True, "Silver"))

    # invalid customer and membership partitions

    def test_unknown_customer(self):
        result = self.loyalty.update_membership_tier(
            "unknown@example.com"
        )

        self.assertEqual(
            result,
            (False, "Customer account not found")
        )

    def test_invalid_membership_tier(self):
        self.set_membership(300, 6, "Diamond")

        result = self.loyalty.update_membership_tier(self.email)

        self.assertEqual(
            result,
            (False, "Invalid membership tier")
        )

        self.assertEqual(
            self.customer["membership_tier"], "Diamond"
        )

    # invalid spending partitions

    def test_invalid_spending_type(self):
        self.set_membership("300", 6)

        result = self.loyalty.update_membership_tier(self.email)

        self.assertEqual(
            result,
            (False, "Invalid recorded spending")
        )

    def test_negative_spending(self):
        self.set_membership(-100, 6)

        result = self.loyalty.update_membership_tier(self.email)

        self.assertEqual(
            result,
            (False, "Invalid recorded spending")
        )

    def test_infinite_spending(self):
        self.set_membership(float("inf"), 6)

        result = self.loyalty.update_membership_tier(self.email)

        self.assertEqual(
            result,
            (False, "Invalid recorded spending")
        )

    def test_nan_spending(self):
        self.set_membership(float("nan"), 6)

        result = self.loyalty.update_membership_tier(self.email)

        self.assertEqual(
            result,
            (False, "Invalid recorded spending")
        )

    def test_boolean_spending(self):
        self.set_membership(True, 6)

        result = self.loyalty.update_membership_tier(self.email)

        self.assertEqual(
            result,
            (False, "Invalid recorded spending")
        )

    # invalid purchase count partitions

    def test_string_purchase_count(self):
        self.set_membership(300, "6")

        result = self.loyalty.update_membership_tier(self.email)

        self.assertEqual(
            result,
            (False, "Invalid purchase count")
        )

    def test_float_purchase_count(self):
        self.set_membership(300, 6.5)

        result = self.loyalty.update_membership_tier(self.email)

        self.assertEqual(
            result,
            (False, "Invalid purchase count")
        )

    def test_negative_purchase_count(self):
        self.set_membership(300, -5)

        result = self.loyalty.update_membership_tier(self.email)

        self.assertEqual(
            result,
            (False, "Invalid purchase count")
        )

    def test_boolean_purchase_count(self):
        self.set_membership(300, True)

        result = self.loyalty.update_membership_tier(self.email)

        self.assertEqual(
            result,
            (False, "Invalid purchase count")
        )

    # membership transition partitions

    def test_existing_membership_retained(self):
        self.set_membership(750, 15, "Gold")

        result = self.loyalty.update_membership_tier(self.email)

        self.assertEqual(result, (True, "Gold"))

    def test_membership_downgrade_prevented(self):
        self.set_membership(100, 2, "Gold")

        result = self.loyalty.update_membership_tier(self.email)

        self.assertEqual(result, (True, "Gold"))
        self.assertEqual(
            self.customer["membership_tier"], "Gold"
        )

    def test_existing_silver_upgraded_to_gold(self):
        self.set_membership(750, 15, "Silver")

        result = self.loyalty.update_membership_tier(self.email)

        self.assertEqual(result, (True, "Gold"))

    def test_direct_upgrade_to_platinum(self):
        self.set_membership(1500, 25, "Bronze")

        result = self.loyalty.update_membership_tier(self.email)

        self.assertEqual(result, (True, "Platinum"))

    def test_normalised_customer_email(self):
        self.set_membership(300, 6)

        result = self.loyalty.update_membership_tier(
            " TEST@EXAMPLE.COM "
        )

        self.assertEqual(result, (True, "Silver"))


if __name__ == "__main__":
    unittest.main()