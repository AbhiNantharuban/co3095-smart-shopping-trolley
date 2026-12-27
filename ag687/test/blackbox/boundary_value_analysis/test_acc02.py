
import unittest

from source.accounts.customers import CustomerAccounts


class TestLoginBoundary(unittest.TestCase):

    def setUp(self):
        self.accounts = CustomerAccounts()
        self.email = "test@example.com"
        self.password = "Password123!"
        self.wrong_password = "WrongPassword123!"

        self.accounts.register_customer(
            "Test Customer",
            self.email,
            "07123456789",
            self.password,
            self.password
        )

        self.customer = self.accounts.customers[self.email]

    def test_zero_failed_attempts(self):
        self.assertEqual(self.customer["failed_attempts"], 0)
        self.assertFalse(self.customer["locked"])

    def test_one_failed_attempt(self):
        result, message = self.accounts.login_customer(
            self.email, self.wrong_password
        )

        self.assertFalse(result)
        self.assertEqual(self.customer["failed_attempts"], 1)
        self.assertFalse(self.customer["locked"])

    def test_two_failed_attempts(self):
        for attempt in range(2):
            result, message = self.accounts.login_customer(
                self.email, self.wrong_password
            )
            self.assertFalse(result)

        self.assertEqual(self.customer["failed_attempts"], 2)
        self.assertFalse(self.customer["locked"])

    def test_three_failed_attempts(self):
        for attempt in range(3):
            result, message = self.accounts.login_customer(
                self.email, self.wrong_password
            )
            self.assertFalse(result)

        self.assertEqual(self.customer["failed_attempts"], 3)
        self.assertTrue(self.customer["locked"])
        self.assertEqual(message, "Account locked after 3 failed attempts")

    def test_four_failed_attempts(self):
        for attempt in range(4):
            result, message = self.accounts.login_customer(
                self.email, self.wrong_password
            )
            self.assertFalse(result)

        self.assertEqual(self.customer["failed_attempts"], 3)
        self.assertTrue(self.customer["locked"])
        self.assertEqual(message, "Customer account is locked")

    def test_successful_login_before_locking(self):
        for attempt in range(2):
            self.accounts.login_customer(
                self.email, self.wrong_password
            )

        result, message = self.accounts.login_customer(
            self.email, self.password
        )

        self.assertTrue(result)
        self.assertEqual(self.customer["failed_attempts"], 0)
        self.assertFalse(self.customer["locked"])


if __name__ == "__main__":
    unittest.main()
