# ACC-06 - Boundary Value Analysis
# Membership Tier Updates

import unittest

from source.accounts.customers import CustomerAccounts
from source.accounts.loyalty import LoyaltyAccounts


class TestMembershipBoundaries(unittest.TestCase):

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

    def check_membership(self, spending, purchases, expected,
                         current_tier="Bronze"):

        self.customer["total_spending"] = spending
        self.customer["purchase_count"] = purchases
        self.customer["membership_tier"] = current_tier

        result = self.loyalty.update_membership_tier(self.email)

        self.assertEqual(result, (True, expected))

        self.assertEqual(
            self.customer["membership_tier"], expected
        )

    # Minimum spending boundaries

    def test_spending_below_zero(self):
        self.customer["total_spending"] = -0.01

        result = self.loyalty.update_membership_tier(self.email)

        self.assertEqual(
            result,
            (False, "Invalid recorded spending")
        )

    def test_spending_at_zero(self):
        self.check_membership(0, 0, "Bronze")

    def test_spending_above_zero(self):
        self.check_membership(0.01, 0, "Bronze")

    # Minimum purchase count boundaries

    def test_purchases_below_zero(self):
        self.customer["purchase_count"] = -1

        result = self.loyalty.update_membership_tier(self.email)

        self.assertEqual(
            result,
            (False, "Invalid purchase count")
        )

    def test_purchases_at_zero(self):
        self.check_membership(100, 0, "Bronze")

    def test_purchases_above_zero(self):
        self.check_membership(100, 1, "Bronze")

    # Silver spending boundaries

    def test_silver_spending_below_threshold(self):
        self.check_membership(249.99, 5, "Bronze")

    def test_silver_spending_at_threshold(self):
        self.check_membership(250, 5, "Silver")

    def test_silver_spending_above_threshold(self):
        self.check_membership(250.01, 5, "Silver")

    # Silver purchase boundaries

    def test_silver_purchases_below_threshold(self):
        self.check_membership(250, 4, "Bronze")

    def test_silver_purchases_at_threshold(self):
        self.check_membership(250, 5, "Silver")

    def test_silver_purchases_above_threshold(self):
        self.check_membership(250, 6, "Silver")

    # Gold spending boundaries

    def test_gold_spending_below_threshold(self):
        self.check_membership(499.99, 10, "Silver")

    def test_gold_spending_at_threshold(self):
        self.check_membership(500, 10, "Gold")

    def test_gold_spending_above_threshold(self):
        self.check_membership(500.01, 10, "Gold")

    # Gold purchase boundaries

    def test_gold_purchases_below_threshold(self):
        self.check_membership(500, 9, "Silver")

    def test_gold_purchases_at_threshold(self):
        self.check_membership(500, 10, "Gold")

    def test_gold_purchases_above_threshold(self):
        self.check_membership(500, 11, "Gold")

    # Platinum spending boundaries

    def test_platinum_spending_below_threshold(self):
        self.check_membership(999.99, 20, "Gold")

    def test_platinum_spending_at_threshold(self):
        self.check_membership(1000, 20, "Platinum")

    def test_platinum_spending_above_threshold(self):
        self.check_membership(1000.01, 20, "Platinum")

    # Platinum purchase boundaries

    def test_platinum_purchases_below_threshold(self):
        self.check_membership(1000, 19, "Gold")

    def test_platinum_purchases_at_threshold(self):
        self.check_membership(1000, 20, "Platinum")

    def test_platinum_purchases_above_threshold(self):
        self.check_membership(1000, 21, "Platinum")

    # Simultaneous threshold boundaries

    def test_both_silver_thresholds_below(self):
        self.check_membership(249.99, 4, "Bronze")

    def test_both_gold_thresholds_below(self):
        self.check_membership(499.99, 9, "Silver")

    def test_both_platinum_thresholds_below(self):
        self.check_membership(999.99, 19, "Gold")

    def test_both_silver_thresholds_above(self):
        self.check_membership(250.01, 6, "Silver")

    def test_both_gold_thresholds_above(self):
        self.check_membership(500.01, 11, "Gold")

    def test_both_platinum_thresholds_above(self):
        self.check_membership(1000.01, 21, "Platinum")

    # Automatic upgrade boundaries

    def test_automatic_silver_upgrade(self):
        self.customer["total_spending"] = 200
        self.customer["purchase_count"] = 4

        transaction = {
            "transaction_id": "TXN-SILVER",
            "shopper_id": self.email,
            "total": 50,
            "status": "completed"
        }

        result = self.loyalty.award_points(
            self.email, transaction
        )

        self.assertEqual(result, (True, 50))
        self.assertEqual(self.customer["total_spending"], 250)
        self.assertEqual(self.customer["purchase_count"], 5)
        self.assertEqual(
            self.customer["membership_tier"], "Silver"
        )

    def test_automatic_gold_upgrade(self):
        self.customer["total_spending"] = 450
        self.customer["purchase_count"] = 9
        self.customer["membership_tier"] = "Silver"

        transaction = {
            "transaction_id": "TXN-GOLD",
            "shopper_id": self.email,
            "total": 50,
            "status": "completed"
        }

        result = self.loyalty.award_points(
            self.email, transaction
        )

        self.assertEqual(result, (True, 100))
        self.assertEqual(self.customer["total_spending"], 500)
        self.assertEqual(self.customer["purchase_count"], 10)
        self.assertEqual(
            self.customer["membership_tier"], "Gold"
        )

    def test_automatic_platinum_upgrade(self):
        self.customer["total_spending"] = 950
        self.customer["purchase_count"] = 19
        self.customer["membership_tier"] = "Gold"

        transaction = {
            "transaction_id": "TXN-PLATINUM",
            "shopper_id": self.email,
            "total": 50,
            "status": "completed"
        }

        result = self.loyalty.award_points(
            self.email, transaction
        )

        self.assertEqual(result, (True, 150))
        self.assertEqual(self.customer["total_spending"], 1000)
        self.assertEqual(self.customer["purchase_count"], 20)
        self.assertEqual(
            self.customer["membership_tier"], "Platinum"
        )


if __name__ == "__main__":
    unittest.main()