# ACC-05 - Concolic testing
# Loyalty Points Redemption

import unittest
from datetime import date, timedelta

from source.accounts.customers import CustomerAccounts
from source.accounts.loyalty import LoyaltyAccounts


class TestRedemptionConcolic(unittest.TestCase):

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

        self.set_batches([(500, 30)])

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

    def test_initial_concrete_execution(self):
        result = self.loyalty.redeem_points(
            self.email, 200, 20, True
        )

        self.assertEqual(result, (True, 2.0))
        self.assertEqual(self.customer["loyalty_points"], 300)
        self.assertEqual(
            self.customer["point_batches"][0]["points"], 300
        )

    # Negate customer existence

    def test_negate_customer_exists(self):
        result = self.loyalty.redeem_points(
            "unknown@example.com", 200, 20, True
        )

        self.assertEqual(
            result,
            (False, "Customer account not found")
        )

        self.assertEqual(self.customer["loyalty_points"], 500)

    # Negate valid points data type

    def test_negate_points_type(self):
        self.check_rejection(
            "200", 20, True,
            "Invalid number of points"
        )

    # Negate positive points condition

    def test_negate_positive_points(self):
        self.check_rejection(
            0, 20, True,
            "Invalid number of points"
        )

    # Negate sufficient total balance

    def test_negate_sufficient_balance(self):
        self.check_rejection(
            501, 20, True,
            "Insufficient loyalty points"
        )

    # Negate sufficient unexpired points

    def test_negate_unexpired_points(self):
        self.set_batches([
            (400, -1),
            (100, 30)
        ])

        self.check_rejection(
            200, 20, True,
            "Insufficient unexpired loyalty points"
        )

    # Negate minimum redemption condition

    def test_negate_minimum_redemption(self):
        self.check_rejection(
            99, 20, True,
            "Minimum redemption is 100 points"
        )

    # Negate valid basket data type

    def test_negate_basket_type(self):
        self.check_rejection(
            200, "20", True,
            "Invalid basket value"
        )

    # Negate finite basket condition

    def test_negate_finite_basket(self):
        self.check_rejection(
            200, float("inf"), True,
            "Invalid basket value"
        )

    # Negate positive basket condition

    def test_negate_positive_basket(self):
        self.check_rejection(
            200, 0, True,
            "Invalid basket value"
        )

    # Negate discount within basket value

    def test_negate_discount_within_basket(self):
        self.check_rejection(
            200, 1, True,
            "Discount exceeds basket value"
        )

    # Negate maximum redemption condition

    def test_negate_maximum_redemption(self):
        self.check_rejection(
            200, 3, True,
            "Maximum redemption limit exceeded"
        )

    # Negate successful checkout

    def test_negate_successful_checkout(self):
        self.check_rejection(
            200, 20, False,
            "Checkout has not been completed"
        )

    # Alternative expiry paths

    def test_negate_batch_unexpired(self):
        self.set_batches([(500, -1)])

        self.check_rejection(
            200, 20, True,
            "Insufficient unexpired loyalty points"
        )

    def test_expiry_date_equals_today(self):
        self.set_batches([(500, 0)])

        self.check_rejection(
            200, 20, True,
            "Insufficient unexpired loyalty points"
        )

    def test_mixed_expiry_path(self):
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


    def test_zero_batch_iterations(self):
        self.customer["point_batches"] = []

        self.check_rejection(
            200, 20, True,
            "Insufficient unexpired loyalty points"
        )

    def test_multiple_batch_iterations(self):
        self.set_batches([
            (100, 10),
            (400, 30)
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

    def test_loop_early_termination(self):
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

    def test_all_batches_consumed(self):
        self.set_batches([
            (200, 10),
            (300, 30)
        ])

        result = self.loyalty.redeem_points(
            self.email, 500, 20, True
        )

        self.assertEqual(result, (True, 5.0))
        self.assertEqual(self.customer["loyalty_points"], 0)
        self.assertEqual(self.customer["point_batches"], [])

    def test_earliest_expiry_first(self):
        self.set_batches([
            (300, 30),
            (200, 10)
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
            self.customer["point_batches"][0]["transaction_id"],
            "TXN-0"
        )

        self.assertEqual(
            self.customer["point_batches"][0]["points"], 300
        )

    # Alternative successful boundary paths

    def test_exact_minimum_redemption(self):
        result = self.loyalty.redeem_points(
            self.email, 100, 20, True
        )

        self.assertEqual(result, (True, 1.0))
        self.assertEqual(self.customer["loyalty_points"], 400)

    def test_exact_maximum_redemption(self):
        result = self.loyalty.redeem_points(
            self.email, 200, 4, True
        )

        self.assertEqual(result, (True, 2.0))
        self.assertEqual(self.customer["loyalty_points"], 300)


if __name__ == "__main__":
    unittest.main()