# ACC-06 - Loop Testing
# Membership Tier Updates

import unittest
from unittest.mock import patch

from source.accounts.customers import CustomerAccounts
from source.accounts.loyalty import LoyaltyAccounts


class TestMembershipLoops(unittest.TestCase):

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

    # Invalid details should stop the function before the loop

    def test_zero_iterations_unknown_customer(self):
        result = self.loyalty.update_membership_tier(
            "unknown@example.com"
        )

        self.assertEqual(
            result,
            (False, "Customer account not found")
        )

    def test_zero_iterations_invalid_spending(self):
        self.set_membership(-100, 5)

        result = self.loyalty.update_membership_tier(self.email)

        self.assertEqual(
            result,
            (False, "Invalid recorded spending")
        )

        self.assertEqual(
            self.customer["membership_tier"], "Bronze"
        )

    # Temporarily reduce the number of tiers to test shorter loops

    def test_single_iteration(self):
        requirements = {
            "Bronze": (0, 0)
        }

        with patch.object(
            LoyaltyAccounts, "TIER_REQUIREMENTS", requirements
        ):
            self.check_membership(100, 2, "Bronze")

    def test_two_iterations(self):
        requirements = {
            "Bronze": (0, 0),
            "Silver": (250, 5)
        }

        with patch.object(
            LoyaltyAccounts, "TIER_REQUIREMENTS", requirements
        ):
            self.check_membership(300, 6, "Silver")

    def test_three_iterations(self):
        requirements = {
            "Bronze": (0, 0),
            "Silver": (250, 5),
            "Gold": (500, 10)
        }

        with patch.object(
            LoyaltyAccounts, "TIER_REQUIREMENTS", requirements
        ):
            self.check_membership(750, 15, "Gold")

    # Check all four tiers using the normal configuration

    def test_four_iterations_bronze(self):
        self.check_membership(100, 2, "Bronze")

    def test_four_iterations_silver(self):
        self.check_membership(300, 6, "Silver")

    def test_four_iterations_gold(self):
        self.check_membership(750, 15, "Gold")

    def test_four_iterations_platinum(self):
        self.check_membership(1500, 25, "Platinum")

    def test_highest_tier_selected(self):
        self.check_membership(
            1500, 25, "Platinum", "Bronze"
        )

    def test_no_downgrade_after_loop(self):
        self.check_membership(
            100, 2, "Platinum", "Platinum"
        )

    # Both spending and purchase requirements must be met

    def test_loop_spending_requirement_only(self):
        self.check_membership(1500, 2, "Bronze")

    def test_loop_purchase_requirement_only(self):
        self.check_membership(100, 25, "Bronze")

    # Check membership upgrades over 21 completed purchases

    def test_membership_progression_over_21_purchases(self):

        total_points = 0

        for purchase_number in range(1, 22):

            transaction = {
                "transaction_id": f"TXN-LOOP-{purchase_number}",
                "shopper_id": self.email,
                "total": 50,
                "status": "completed"
            }

            # The new earning rate applies to the next purchase
            if purchase_number <= 5:
                expected_points = 50
            elif purchase_number <= 10:
                expected_points = 100
            elif purchase_number <= 20:
                expected_points = 150
            else:
                expected_points = 200

            result = self.loyalty.award_points(
                self.email, transaction
            )

            self.assertEqual(result, (True, expected_points))

            total_points += expected_points

            if purchase_number < 5:
                expected_tier = "Bronze"
            elif purchase_number < 10:
                expected_tier = "Silver"
            elif purchase_number < 20:
                expected_tier = "Gold"
            else:
                expected_tier = "Platinum"

            self.assertEqual(
                self.customer["membership_tier"],
                expected_tier
            )

            self.assertEqual(
                self.customer["purchase_count"],
                purchase_number
            )

            self.assertEqual(
                self.customer["total_spending"],
                purchase_number * 50
            )

            self.assertEqual(
                self.customer["loyalty_points"],
                total_points
            )

        # Check the final customer details

        self.assertEqual(
            self.customer["membership_tier"], "Platinum"
        )

        self.assertEqual(
            self.customer["loyalty_points"], 2450
        )

        self.assertEqual(
            self.customer["total_spending"], 1050
        )

        self.assertEqual(
            self.customer["purchase_count"], 21
        )


if __name__ == "__main__":
    unittest.main()