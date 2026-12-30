# ACC-05 - Symbolic execution testing
# Loyalty Points Redemption

import unittest
from datetime import date, timedelta

from source.accounts.customers import CustomerAccounts
from source.accounts.loyalty import LoyaltyAccounts


class TestRedemptionSymbolic(unittest.TestCase):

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

        self.set_batches([
            (500, 30)
        ])

    def set_batches(self, batches):
        self.customer["point_batches"] = [
            {
                "points": points,
                "expiry_date": date.today() + timedelta(days=days),
                "transaction_id": f"TXN-{index}"
            }
            for index, (points, days) in enumerate(batches)
        ]

        self.customer["loyalty_points"] = sum(
            points for points, days in batches
        )

    def check_rejection(self, points, basket, checkout, message):
        original_balance = self.customer["loyalty_points"]

        original_batches = [
            batch.copy()
            for batch in self.customer["point_batches"]
        ]

        result = self.loyalty.redeem_points(
            self.email, points, basket, checkout
        )

        self.assertEqual(result, (False, message))

        self.assertEqual(
            self.customer["loyalty_points"],
            original_balance
        )

        self.assertEqual(
            self.customer["point_batches"],
            original_batches
        )

    def test_unknown_customer(self):
        result = self.loyalty.redeem_points(
            "unknown@example.com", 100, 20, True
        )

        self.assertEqual(
            result,
            (False, "Customer account not found")
        )

    def test_invalid_points_type(self):
        self.check_rejection(
            "100", 20, True,
            "Invalid number of points"
        )

    def test_boolean_points(self):
        self.check_rejection(
            True, 20, True,
            "Invalid number of points"
        )

    def test_zero_points(self):
        self.check_rejection(
            0, 20, True,
            "Invalid number of points"
        )

    def test_negative_points(self):
        self.check_rejection(
            -100, 20, True,
            "Invalid number of points"
        )

    def test_insufficient_balance(self):
        self.check_rejection(
            501, 20, True,
            "Insufficient loyalty points"
        )

    def test_expired_points(self):
        self.set_batches([(500, -1)])

        self.check_rejection(
            100, 20, True,
            "Insufficient unexpired loyalty points"
        )

    def test_insufficient_unexpired_points(self):
        self.set_batches([
            (400, -1),
            (100, 30)
        ])

        self.check_rejection(
            200, 20, True,
            "Insufficient unexpired loyalty points"
        )

    def test_below_minimum(self):
        self.check_rejection(
            99, 20, True,
            "Minimum redemption is 100 points"
        )

    def test_invalid_basket_type(self):
        self.check_rejection(
            100, "20", True,
            "Invalid basket value"
        )

    def test_infinite_basket(self):
        self.check_rejection(
            100, float("inf"), True,
            "Invalid basket value"
        )

    def test_nan_basket(self):
        self.check_rejection(
            100, float("nan"), True,
            "Invalid basket value"
        )

    def test_zero_basket(self):
        self.check_rejection(
            100, 0, True,
            "Invalid basket value"
        )

    def test_negative_basket(self):
        self.check_rejection(
            100, -20, True,
            "Invalid basket value"
        )

    def test_discount_exceeds_basket(self):
        self.check_rejection(
            200, 1, True,
            "Discount exceeds basket value"
        )

    def test_discount_exceeds_maximum(self):
        self.check_rejection(
            200, 3, True,
            "Maximum redemption limit exceeded"
        )

    def test_checkout_unsuccessful(self):
        self.check_rejection(
            100, 20, False,
            "Checkout has not been completed"
        )

    def test_single_batch_redemption(self):
        result = self.loyalty.redeem_points(
            self.email, 200, 20, True
        )

        self.assertEqual(result, (True, 2.0))
        self.assertEqual(self.customer["loyalty_points"], 300)
        self.assertEqual(
            self.customer["point_batches"][0]["points"], 300
        )

    def test_multiple_batch_redemption(self):
        self.set_batches([
            (200, 10),
            (300, 30)
        ])

        result = self.loyalty.redeem_points(
            self.email, 400, 20, True
        )

        self.assertEqual(result, (True, 4.0))
        self.assertEqual(self.customer["loyalty_points"], 100)
        self.assertEqual(
            len(self.customer["point_batches"]), 1
        )
        self.assertEqual(
            self.customer["point_batches"][0]["points"], 100
        )

    def test_mixed_expiry_batches(self):
        self.set_batches([
            (100, -1),
            (400, 30)
        ])

        result = self.loyalty.redeem_points(
            self.email, 200, 20, True
        )

        self.assertEqual(result, (True, 2.0))
        self.assertEqual(self.customer["loyalty_points"], 300)
        self.assertEqual(
            self.customer["point_batches"][0]["points"], 100
        )
        self.assertEqual(
            self.customer["point_batches"][1]["points"], 200
        )

    def test_early_loop_termination(self):
        self.set_batches([
            (200, 10),
            (300, 30)
        ])

        result = self.loyalty.redeem_points(
            self.email, 200, 20, True
        )

        self.assertEqual(result, (True, 2.0))
        self.assertEqual(self.customer["loyalty_points"], 300)
        self.assertEqual(
            len(self.customer["point_batches"]), 1
        )
        self.assertEqual(
            self.customer["point_batches"][0]["points"], 300
        )

    def test_all_points_consumed(self):
        result = self.loyalty.redeem_points(
            self.email, 500, 20, True
        )

        self.assertEqual(result, (True, 5.0))
        self.assertEqual(self.customer["loyalty_points"], 0)
        self.assertEqual(self.customer["point_batches"], [])


if __name__ == "__main__":
    unittest.main()