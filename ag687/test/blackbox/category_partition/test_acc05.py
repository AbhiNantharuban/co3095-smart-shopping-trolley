import unittest
from copy import deepcopy
from datetime import date, timedelta

from source.accounts.customers import CustomerAccounts
from source.accounts.loyalty import LoyaltyAccounts


class TestRedemptionCategoryPartition(unittest.TestCase):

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

        self.customer["point_batches"] = [{
            "points": 500,
            "expiry_date": date.today() + timedelta(days=365),
            "transaction_id": "TXN-001"
        }]

    def check_invalid_redemption(
            self, expected_message, points=200,
            basket=20.00, checkout=True, email=None):

        original_customer = deepcopy(self.customer)

        if email is None:
            email = self.email

        result, message = self.loyalty.redeem_points(
            email, points, basket, checkout
        )

        self.assertFalse(result)
        self.assertEqual(message, expected_message)
        self.assertEqual(self.customer, original_customer)

    def create_mixed_batches(self):
        self.customer["point_batches"] = [
            {
                "points": 100,
                "expiry_date": date.today() - timedelta(days=1),
                "transaction_id": "TXN-001"
            },
            {
                "points": 400,
                "expiry_date": date.today() + timedelta(days=30),
                "transaction_id": "TXN-002"
            }
        ]

    # Invalid test frames

    def test_frame_01_unknown_customer(self):
        self.check_invalid_redemption(
            "Customer account not found",
            email="unknown@example.com"
        )

    def test_frame_02_invalid_points_type(self):
        self.check_invalid_redemption(
            "Invalid number of points",
            points="200"
        )

    def test_frame_03_boolean_points(self):
        self.check_invalid_redemption(
            "Invalid number of points",
            points=True
        )

    def test_frame_04_zero_points(self):
        self.check_invalid_redemption(
            "Invalid number of points",
            points=0
        )

    def test_frame_05_negative_points(self):
        self.check_invalid_redemption(
            "Invalid number of points",
            points=-100
        )

    def test_frame_06_below_minimum(self):
        self.check_invalid_redemption(
            "Minimum redemption is 100 points",
            points=99
        )

    def test_frame_07_insufficient_balance(self):
        self.check_invalid_redemption(
            "Insufficient loyalty points",
            points=501
        )

    def test_frame_08_all_points_expired(self):
        self.customer["point_batches"][0]["expiry_date"] = (
            date.today() - timedelta(days=1)
        )

        self.check_invalid_redemption(
            "Insufficient unexpired loyalty points"
        )

    def test_frame_09_insufficient_unexpired_points(self):
        self.create_mixed_batches()

        self.check_invalid_redemption(
            "Insufficient unexpired loyalty points",
            points=450
        )

    def test_frame_10_invalid_basket_type(self):
        self.check_invalid_redemption(
            "Invalid basket value",
            basket="20.00"
        )

    def test_frame_11_zero_basket(self):
        self.check_invalid_redemption(
            "Invalid basket value",
            basket=0
        )

    def test_frame_12_negative_basket(self):
        self.check_invalid_redemption(
            "Invalid basket value",
            basket=-20
        )

    def test_frame_13_infinite_basket(self):
        self.check_invalid_redemption(
            "Invalid basket value",
            basket=float("inf")
        )

    def test_frame_14_nan_basket(self):
        self.check_invalid_redemption(
            "Invalid basket value",
            basket=float("nan")
        )

    def test_frame_15_above_maximum_discount(self):
        self.check_invalid_redemption(
            "Maximum redemption limit exceeded",
            points=300,
            basket=5.00
        )

    def test_frame_16_above_basket_value(self):
        self.check_invalid_redemption(
            "Discount exceeds basket value",
            points=300,
            basket=2.00
        )

    def test_frame_17_unsuccessful_checkout(self):
        self.check_invalid_redemption(
            "Checkout has not been completed",
            checkout=False
        )

    # Valid test frames

    def test_frame_18_below_maximum_discount(self):
        result = self.loyalty.redeem_points(
            self.email, 200, 20.00, True
        )

        self.assertEqual(result, (True, 2.00))
        self.assertEqual(self.customer["loyalty_points"], 300)

        self.assertEqual(
            self.customer["point_batches"][0]["points"], 300
        )

    def test_frame_19_equal_maximum_discount(self):
        result = self.loyalty.redeem_points(
            self.email, 250, 5.00, True
        )

        self.assertEqual(result, (True, 2.50))
        self.assertEqual(self.customer["loyalty_points"], 250)

        self.assertEqual(
            self.customer["point_batches"][0]["points"], 250
        )

    def test_frame_20_mixed_batches_below_maximum(self):
        self.create_mixed_batches()

        result = self.loyalty.redeem_points(
            self.email, 200, 20.00, True
        )

        self.assertEqual(result, (True, 2.00))
        self.assertEqual(self.customer["loyalty_points"], 300)

        self.assertEqual(
            self.customer["point_batches"][0]["points"], 100
        )

        self.assertEqual(
            self.customer["point_batches"][1]["points"], 200
        )

    def test_frame_21_mixed_batches_equal_maximum(self):
        self.create_mixed_batches()

        result = self.loyalty.redeem_points(
            self.email, 250, 5.00, True
        )

        self.assertEqual(result, (True, 2.50))
        self.assertEqual(self.customer["loyalty_points"], 250)

        self.assertEqual(
            self.customer["point_batches"][0]["points"], 100
        )

        self.assertEqual(
            self.customer["point_batches"][1]["points"], 150
        )


if __name__ == "__main__":
    unittest.main()