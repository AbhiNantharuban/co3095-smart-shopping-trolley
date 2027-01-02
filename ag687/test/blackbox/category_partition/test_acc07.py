# ACC-07 - Category Partitioning
# Loyalty Balance and Points Expiry

import unittest
from copy import deepcopy
from datetime import date, timedelta

from source.accounts.customers import CustomerAccounts
from source.accounts.loyalty import LoyaltyAccounts


class TestBalanceCategoryPartition(unittest.TestCase):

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
        self.today = date.today()

    def set_batches(self, records):
        self.customer["point_batches"] = []

        for points, days in records:
            self.customer["point_batches"].append({
                "points": points,
                "expiry_date": self.today + timedelta(days=days)
            })

        self.customer["loyalty_points"] = sum(
            points for points, days in records
        )

    def check_balance(self, available, expired, expiring):
        before = deepcopy(self.customer)

        success, result = self.loyalty.get_loyalty_balance(
            self.email
        )

        self.assertTrue(success)
        self.assertEqual(result["available_points"], available)
        self.assertEqual(result["expired_points"], expired)
        self.assertEqual(result["expiring_points"], expiring)

        if expiring > 0:
            self.assertEqual(
                result["warning"],
                f"{expiring} loyalty points are due "
                "to expire within 30 days"
            )
        else:
            self.assertIsNone(result["warning"])

        self.assertEqual(self.customer, before)

    def check_rejection(self, message):
        before = deepcopy(self.customer)

        result = self.loyalty.get_loyalty_balance(self.email)

        self.assertEqual(result, (False, message))
        self.assertEqual(self.customer, before)


    def test_frame_01_unknown_customer(self):
        result = self.loyalty.get_loyalty_balance(
            "unknown@example.com"
        )

        self.assertEqual(
            result,
            (False, "Customer account not found")
        )

    def test_frame_02_invalid_email_type(self):
        result = self.loyalty.get_loyalty_balance(123)

        self.assertEqual(
            result,
            (False, "Invalid customer email")
        )

    def test_frame_03_no_records(self):
        self.customer.pop("point_batches", None)

        self.check_balance(0, 0, 0)

    def test_frame_04_empty_records(self):
        self.set_batches([])

        self.check_balance(0, 0, 0)

    def test_frame_05_invalid_collection(self):
        self.customer["point_batches"] = "invalid"

        self.check_rejection("Invalid loyalty points records")

    def test_frame_06_invalid_individual_record(self):
        self.customer["point_batches"] = [100]

        self.check_rejection("Invalid loyalty points record")

    def test_frame_07_negative_points(self):
        self.set_batches([(-100, 60)])

        self.check_rejection("Invalid recorded points")

    def test_frame_08_decimal_points(self):
        self.set_batches([(100.5, 60)])

        self.check_rejection("Invalid recorded points")

    def test_frame_09_string_points(self):
        self.customer["point_batches"] = [{
            "points": "100",
            "expiry_date": self.today
        }]

        self.check_rejection("Invalid recorded points")

    def test_frame_10_boolean_points(self):
        self.set_batches([(True, 60)])

        self.check_rejection("Invalid recorded points")

    def test_frame_11_missing_points(self):
        self.customer["point_batches"] = [{
            "expiry_date": self.today
        }]

        self.check_rejection("Invalid recorded points")

    def test_frame_12_invalid_expiry_date(self):
        self.customer["point_batches"] = [{
            "points": 100,
            "expiry_date": "invalid"
        }]

        self.check_rejection("Invalid expiry date")

    def test_frame_13_missing_expiry_date(self):
        self.customer["point_batches"] = [{
            "points": 100
        }]

        self.check_rejection("Invalid expiry date")

    # multiple record frames

    def test_frame_26_mixed_expiry_dates(self):
        self.set_batches([
            (100, -5),
            (200, 15),
            (300, 90)
        ])

        self.check_balance(500, 100, 200)

    def test_frame_27_all_expired(self):
        self.set_batches([
            (100, -5),
            (200, -10),
            (300, 0)
        ])

        self.check_balance(0, 600, 0)

    def test_frame_28_all_approaching_expiry(self):
        self.set_batches([
            (100, 1),
            (200, 15),
            (300, 30)
        ])

        self.check_balance(600, 0, 600)

    def test_frame_29_all_outside_warning_period(self):
        self.set_batches([
            (100, 31),
            (200, 60),
            (300, 90)
        ])

        self.check_balance(600, 0, 0)


# frames 14-25 use one points record with different expiry dates.


single_record_frames = [
    (14, "zero_expired", 0, -5, (0, 0, 0)),
    (15, "zero_today", 0, 0, (0, 0, 0)),
    (16, "zero_tomorrow", 0, 1, (0, 0, 0)),
    (17, "zero_within_warning", 0, 15, (0, 0, 0)),
    (18, "zero_at_threshold", 0, 30, (0, 0, 0)),
    (19, "zero_outside_warning", 0, 31, (0, 0, 0)),

    (20, "positive_expired", 100, -5, (0, 100, 0)),
    (21, "positive_today", 100, 0, (0, 100, 0)),
    (22, "positive_tomorrow", 100, 1, (100, 0, 100)),
    (23, "positive_within_warning", 100, 15, (100, 0, 100)),
    (24, "positive_at_threshold", 100, 30, (100, 0, 100)),
    (25, "positive_outside_warning", 100, 31, (100, 0, 0))
]


def create_frame_test(points, days, expected):

    def test(self):
        self.set_batches([(points, days)])
        self.check_balance(*expected)

    return test


# separate test for each remaining TSL frame

for frame, name, points, days, expected in single_record_frames:

    test_name = f"test_frame_{frame:02d}_{name}"

    setattr(
        TestBalanceCategoryPartition,
        test_name,
        create_frame_test(points, days, expected)
    )


if __name__ == "__main__":
    unittest.main()