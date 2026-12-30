# ACC-06 - Category Partition Testing
# Membership Tier Updates
# Based on the 71 generated TSL test frames

import unittest

from source.accounts.customers import CustomerAccounts
from source.accounts.loyalty import LoyaltyAccounts


class TestMembershipCategoryPartition(unittest.TestCase):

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

    def check_membership(self, current_tier, spending,
                         purchases, expected):

        self.customer["membership_tier"] = current_tier
        self.customer["total_spending"] = spending
        self.customer["purchase_count"] = purchases

        result = self.loyalty.update_membership_tier(
            self.email
        )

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

    # Frame 1 - Unknown customer

    def test_frame_01_unknown_customer(self):
        result = self.loyalty.update_membership_tier(
            "unknown@example.com"
        )

        self.assertEqual(
            result,
            (False, "Customer account not found")
        )

    # Frame 2 - Invalid membership tier

    def test_frame_02_invalid_tier(self):
        self.customer["membership_tier"] = "Diamond"

        result = self.loyalty.update_membership_tier(
            self.email
        )

        self.assertEqual(
            result,
            (False, "Invalid membership tier")
        )

        self.assertEqual(
            self.customer["membership_tier"], "Diamond"
        )

    # Frame 3 - Invalid spending type

    def test_frame_03_invalid_spending_type(self):
        self.customer["total_spending"] = "300"

        result = self.loyalty.update_membership_tier(
            self.email
        )

        self.assertEqual(
            result,
            (False, "Invalid recorded spending")
        )

        self.assertEqual(
            self.customer["membership_tier"], "Bronze"
        )

    # Frame 4 - Negative spending

    def test_frame_04_negative_spending(self):
        self.customer["total_spending"] = -100

        result = self.loyalty.update_membership_tier(
            self.email
        )

        self.assertEqual(
            result,
            (False, "Invalid recorded spending")
        )

        self.assertEqual(
            self.customer["membership_tier"], "Bronze"
        )

    # Frame 5 - Non-finite spending

    def test_frame_05_non_finite_spending(self):
        self.customer["total_spending"] = float("inf")

        result = self.loyalty.update_membership_tier(
            self.email
        )

        self.assertEqual(
            result,
            (False, "Invalid recorded spending")
        )

        self.assertEqual(
            self.customer["membership_tier"], "Bronze"
        )

    # Frame 6 - Invalid purchase count type

    def test_frame_06_invalid_purchase_type(self):
        self.customer["purchase_count"] = "6"

        result = self.loyalty.update_membership_tier(
            self.email
        )

        self.assertEqual(
            result,
            (False, "Invalid purchase count")
        )

        self.assertEqual(
            self.customer["membership_tier"], "Bronze"
        )

    # Frame 7 - Negative purchase count

    def test_frame_07_negative_purchase_count(self):
        self.customer["purchase_count"] = -1

        result = self.loyalty.update_membership_tier(
            self.email
        )

        self.assertEqual(
            result,
            (False, "Invalid purchase count")
        )

        self.assertEqual(
            self.customer["membership_tier"], "Bronze"
        )


# Representative values for valid TSL choices

spending_values = [100, 300, 750, 1500]
purchase_values = [2, 6, 15, 25]

# Expected results are specified independently of
# the implementation under test.
#
# Rows represent spending ranges.
# Columns represent purchase count ranges.

expected_memberships = {
    "Bronze": [
        ["Bronze", "Bronze", "Bronze", "Bronze"],
        ["Bronze", "Silver", "Silver", "Silver"],
        ["Bronze", "Silver", "Gold", "Gold"],
        ["Bronze", "Silver", "Gold", "Platinum"]
    ],

    "Silver": [
        ["Silver", "Silver", "Silver", "Silver"],
        ["Silver", "Silver", "Silver", "Silver"],
        ["Silver", "Silver", "Gold", "Gold"],
        ["Silver", "Silver", "Gold", "Platinum"]
    ],

    "Gold": [
        ["Gold", "Gold", "Gold", "Gold"],
        ["Gold", "Gold", "Gold", "Gold"],
        ["Gold", "Gold", "Gold", "Gold"],
        ["Gold", "Gold", "Gold", "Platinum"]
    ],

    "Platinum": [
        ["Platinum", "Platinum", "Platinum", "Platinum"],
        ["Platinum", "Platinum", "Platinum", "Platinum"],
        ["Platinum", "Platinum", "Platinum", "Platinum"],
        ["Platinum", "Platinum", "Platinum", "Platinum"]
    ]
}


# Create an individual test for each valid TSL frame

def create_frame_test(current_tier, spending,
                      purchases, expected):

    def test(self):
        self.check_membership(
            current_tier,
            spending,
            purchases,
            expected
        )

    return test


# Frames 8-71 follow the TSLGenerator output order

frame_number = 8

for current_tier in ["Bronze", "Silver", "Gold", "Platinum"]:

    for spending_index, spending in enumerate(spending_values):

        for purchase_index, purchases in enumerate(purchase_values):

            expected = expected_memberships[current_tier][
                spending_index
            ][purchase_index]

            test_name = (
                f"test_frame_{frame_number:02d}_"
                f"{current_tier.lower()}_"
                f"spending_{spending}_"
                f"purchases_{purchases}"
            )

            setattr(
                TestMembershipCategoryPartition,
                test_name,
                create_frame_test(
                    current_tier,
                    spending,
                    purchases,
                    expected
                )
            )

            frame_number += 1


if __name__ == "__main__":
    unittest.main()