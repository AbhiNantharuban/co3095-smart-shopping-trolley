# ACC-05 - Branch testing
# Loyalty Points Redemption

import unittest
from datetime import date, timedelta

from source.accounts.customers import CustomerAccounts
from source.accounts.loyalty import LoyaltyAccounts


class TestRedemptionBranches(unittest.TestCase):

    def setUp(self):
        self.accounts = CustomerAccounts()
        self.email = "test@example.com"

        self.accounts.register_customer(
            "Test Customer", self.email,
            "07123456789", "Password123!", "Password123!"
        )

        self.loyalty = LoyaltyAccounts(self.accounts)
        self.customer = self.accounts.customers[self.email]

        self.customer["loyalty_points"] = 500
        self.customer["point_batches"] = [
            {
                "points": 500,
                "expiry_date": date.today() + timedelta(days=100),
                "transaction_id": "TXN-001"
            }
        ]

    def test_customer_not_found(self):
        self.assertEqual(
            self.loyalty.redeem_points(
                "unknown@example.com", 100, 20, True
            ),
            (False, "Customer account not found")
        )

    def test_invalid_points_type(self):
        self.assertEqual(
            self.loyalty.redeem_points(
                self.email, "100", 20, True
            ),
            (False, "Invalid number of points")
        )

    def test_negative_points(self):
        self.assertEqual(
            self.loyalty.redeem_points(
                self.email, -100, 20, True
            ),
            (False, "Invalid number of points")
        )

    def test_insufficient_balance(self):
        self.assertEqual(
            self.loyalty.redeem_points(
                self.email, 501, 20, True
            ),
            (False, "Insufficient loyalty points")
        )

    def test_expired_batch(self):
        self.customer["point_batches"][0]["expiry_date"] = (
            date.today() - timedelta(days=1)
        )

        self.assertEqual(
            self.loyalty.redeem_points(
                self.email, 100, 20, True
            ),
            (False, "Insufficient unexpired loyalty points")
        )

    def test_no_batches(self):
        self.customer["point_batches"] = []

        self.assertEqual(
            self.loyalty.redeem_points(
                self.email, 100, 20, True
            ),
            (False, "Insufficient unexpired loyalty points")
        )

    def test_below_minimum(self):
        self.assertEqual(
            self.loyalty.redeem_points(
                self.email, 99, 20, True
            ),
            (False, "Minimum redemption is 100 points")
        )

    def test_invalid_basket_type(self):
        self.assertEqual(
            self.loyalty.redeem_points(
                self.email, 100, "20", True
            ),
            (False, "Invalid basket value")
        )

    def test_non_finite_basket(self):
        self.assertEqual(
            self.loyalty.redeem_points(
                self.email, 100, float("inf"), True
            ),
            (False, "Invalid basket value")
        )

    def test_negative_basket(self):
        self.assertEqual(
            self.loyalty.redeem_points(
                self.email, 100, -20, True
            ),
            (False, "Invalid basket value")
        )

    def test_discount_exceeds_basket(self):
        self.assertEqual(
            self.loyalty.redeem_points(
                self.email, 500, 4, True
            ),
            (False, "Discount exceeds basket value")
        )

    def test_discount_exceeds_maximum(self):
        self.assertEqual(
            self.loyalty.redeem_points(
                self.email, 500, 8, True
            ),
            (False, "Maximum redemption limit exceeded")
        )

    def test_failed_checkout(self):
        self.assertEqual(
            self.loyalty.redeem_points(
                self.email, 100, 20, False
            ),
            (False, "Checkout has not been completed")
        )

        self.assertEqual(self.customer["loyalty_points"], 500)

    def test_partial_batch_deduction(self):
        self.assertEqual(
            self.loyalty.redeem_points(
                self.email, 200, 20, True
            ),
            (True, 2.0)
        )

        self.assertEqual(self.customer["loyalty_points"], 300)
        self.assertEqual(
            self.customer["point_batches"][0]["points"], 300
        )

    def test_complete_batch_deduction(self):
        self.assertEqual(
            self.loyalty.redeem_points(
                self.email, 500, 20, True
            ),
            (True, 5.0)
        )

        self.assertEqual(self.customer["loyalty_points"], 0)
        self.assertEqual(self.customer["point_batches"], [])

    def test_break_with_remaining_batches(self):
        self.customer["point_batches"] = [
            {
                "points": 200,
                "expiry_date": date.today() + timedelta(days=30),
                "transaction_id": "TXN-001"
            },
            {
                "points": 300,
                "expiry_date": date.today() + timedelta(days=60),
                "transaction_id": "TXN-002"
            }
        ]

        self.assertEqual(
            self.loyalty.redeem_points(
                self.email, 200, 20, True
            ),
            (True, 2.0)
        )

        self.assertEqual(self.customer["loyalty_points"], 300)
        self.assertEqual(len(self.customer["point_batches"]), 1)
        self.assertEqual(
            self.customer["point_batches"][0]["transaction_id"],
            "TXN-002"
        )

    def test_multiple_batches_deducted(self):
        self.customer["point_batches"] = [
            {
                "points": 200,
                "expiry_date": date.today() + timedelta(days=60),
                "transaction_id": "TXN-002"
            },
            {
                "points": 300,
                "expiry_date": date.today() + timedelta(days=30),
                "transaction_id": "TXN-001"
            }
        ]

        self.assertEqual(
            self.loyalty.redeem_points(
                self.email, 400, 20, True
            ),
            (True, 4.0)
        )

        self.assertEqual(self.customer["loyalty_points"], 100)
        self.assertEqual(len(self.customer["point_batches"]), 1)
        self.assertEqual(
            self.customer["point_batches"][0]["points"], 100
        )
        self.assertEqual(
            self.customer["point_batches"][0]["transaction_id"],
            "TXN-002"
        )


if __name__ == "__main__":
    unittest.main()