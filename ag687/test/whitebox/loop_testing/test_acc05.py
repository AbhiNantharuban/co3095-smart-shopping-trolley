# ACC-05 - Loop testing
# Loyalty Points Redemption

import unittest
from datetime import date, timedelta

from source.accounts.customers import CustomerAccounts
from source.accounts.loyalty import LoyaltyAccounts


class TestRedemptionLoops(unittest.TestCase):

    def setUp(self):
        self.accounts = CustomerAccounts()
        self.email = "test@example.com"

        self.accounts.register_customer(
            "Test Customer", self.email,
            "07123456789", "Password123!", "Password123!"
        )

        self.loyalty = LoyaltyAccounts(self.accounts)
        self.customer = self.accounts.customers[self.email]

    def create_batch(self, points, days, transaction_id):
        return {
            "points": points,
            "expiry_date": date.today() + timedelta(days=days),
            "transaction_id": transaction_id
        }

    def set_batches(self, batches):
        self.customer["point_batches"] = batches
        self.customer["loyalty_points"] = sum(
            batch["points"] for batch in batches
        )

    def test_zero_batches(self):
        self.set_batches([])
        self.customer["loyalty_points"] = 500

        result = self.loyalty.redeem_points(
            self.email, 100, 20, True
        )

        self.assertEqual(
            result, (False, "Insufficient unexpired loyalty points")
        )
        self.assertEqual(self.customer["loyalty_points"], 500)

    def test_one_valid_batch(self):
        self.set_batches([
            self.create_batch(500, 100, "TXN-001")
        ])

        result = self.loyalty.redeem_points(
            self.email, 100, 20, True
        )

        self.assertEqual(result, (True, 1.0))
        self.assertEqual(self.customer["loyalty_points"], 400)
        self.assertEqual(
            self.customer["point_batches"][0]["points"], 400
        )

    def test_one_expired_batch(self):
        self.set_batches([
            self.create_batch(500, -1, "TXN-001")
        ])

        result = self.loyalty.redeem_points(
            self.email, 100, 20, True
        )

        self.assertEqual(
            result, (False, "Insufficient unexpired loyalty points")
        )
        self.assertEqual(self.customer["loyalty_points"], 500)

    def test_two_valid_batches(self):
        self.set_batches([
            self.create_batch(100, 10, "TXN-001"),
            self.create_batch(200, 20, "TXN-002")
        ])

        result = self.loyalty.redeem_points(
            self.email, 150, 20, True
        )

        self.assertEqual(result, (True, 1.5))
        self.assertEqual(self.customer["loyalty_points"], 150)
        self.assertEqual(len(self.customer["point_batches"]), 1)
        self.assertEqual(
            self.customer["point_batches"][0]["points"], 150
        )

    def test_mixed_expiry_batches(self):
        self.set_batches([
            self.create_batch(100, -1, "TXN-001"),
            self.create_batch(200, 10, "TXN-002"),
            self.create_batch(200, 20, "TXN-003")
        ])

        result = self.loyalty.redeem_points(
            self.email, 250, 20, True
        )

        self.assertEqual(result, (True, 2.5))
        self.assertEqual(self.customer["loyalty_points"], 250)
        self.assertEqual(len(self.customer["point_batches"]), 2)

        self.assertEqual(
            self.customer["point_batches"][0]["points"], 100
        )
        self.assertEqual(
            self.customer["point_batches"][1]["points"], 150
        )

    def test_loop_early_break(self):
        self.set_batches([
            self.create_batch(200, 10, "TXN-001"),
            self.create_batch(300, 20, "TXN-002")
        ])

        result = self.loyalty.redeem_points(
            self.email, 200, 20, True
        )

        self.assertEqual(result, (True, 2.0))
        self.assertEqual(self.customer["loyalty_points"], 300)
        self.assertEqual(len(self.customer["point_batches"]), 1)

        self.assertEqual(
            self.customer["point_batches"][0]["transaction_id"],
            "TXN-002"
        )

    def test_multiple_batches(self):
        self.set_batches([
            self.create_batch(100, 10, "TXN-001"),
            self.create_batch(100, 20, "TXN-002"),
            self.create_batch(100, 30, "TXN-003"),
            self.create_batch(100, 40, "TXN-004"),
            self.create_batch(100, 50, "TXN-005")
        ])

        result = self.loyalty.redeem_points(
            self.email, 450, 20, True
        )

        self.assertEqual(result, (True, 4.5))
        self.assertEqual(self.customer["loyalty_points"], 50)
        self.assertEqual(len(self.customer["point_batches"]), 1)
        self.assertEqual(
            self.customer["point_batches"][0]["points"], 50
        )

    def test_all_batches_consumed(self):
        self.set_batches([
            self.create_batch(100, 10, "TXN-001"),
            self.create_batch(100, 20, "TXN-002")
        ])

        result = self.loyalty.redeem_points(
            self.email, 200, 20, True
        )

        self.assertEqual(result, (True, 2.0))
        self.assertEqual(self.customer["loyalty_points"], 0)
        self.assertEqual(self.customer["point_batches"], [])

    def test_batches_in_reverse_expiry_order(self):
        self.set_batches([
            self.create_batch(300, 100, "TXN-001"),
            self.create_batch(200, 10, "TXN-002")
        ])

        result = self.loyalty.redeem_points(
            self.email, 200, 20, True
        )

        self.assertEqual(result, (True, 2.0))
        self.assertEqual(self.customer["loyalty_points"], 300)
        self.assertEqual(len(self.customer["point_batches"]), 1)

        self.assertEqual(
            self.customer["point_batches"][0]["transaction_id"],
            "TXN-001"
        )


if __name__ == "__main__":
    unittest.main()