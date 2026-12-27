
import unittest

from source.accounts.customers import CustomerAccounts


class TestLoginBranches(unittest.TestCase):

    def setUp(self):
        self.accounts = CustomerAccounts()
        self.email = "test@example.com"
        self.password = "Password123!"
        self.wrong_password = "WrongPassword123!"

        result, message = self.accounts.register_customer(
            "Test Customer",
            self.email,
            "07123456789",
            self.password,
            self.password
        )
        self.assertTrue(result)

        self.customer = self.accounts.customers[self.email]

    def test_empty_email(self):
        result, message = self.accounts.login_customer(
            "", self.password
        )

        self.assertFalse(result)
        self.assertEqual(message, "Email and password are required")

    def test_empty_password(self):
        result, message = self.accounts.login_customer(
            self.email, ""
        )

        self.assertFalse(result)
        self.assertEqual(message, "Email and password are required")

    def test_unregistered_email(self):
        result, message = self.accounts.login_customer(
            "unknown@example.com", self.password
        )

        self.assertFalse(result)
        self.assertEqual(message, "Invalid email or password")

    def test_locked_account(self):
        for attempt in range(3):
            self.accounts.login_customer(
                self.email, self.wrong_password
            )

        result, message = self.accounts.login_customer(
            self.email, self.password
        )

        self.assertFalse(result)
        self.assertEqual(message, "Customer account is locked")

    def test_failed_attempts_below_threshold(self):
        result, message = self.accounts.login_customer(
            self.email, self.wrong_password
        )

        self.assertFalse(result)
        self.assertFalse(self.customer["locked"])
        self.assertEqual(self.customer["failed_attempts"], 1)
        self.assertEqual(
            message, "Incorrect password. 2 attempts remaining"
        )

    def test_failed_attempts_reach_threshold(self):
        for attempt in range(3):
            result, message = self.accounts.login_customer(
                self.email, self.wrong_password
            )

        self.assertFalse(result)
        self.assertTrue(self.customer["locked"])
        self.assertEqual(self.customer["failed_attempts"], 3)
        self.assertEqual(
            message, "Account locked after 3 failed attempts"
        )

    def test_correct_password(self):
        self.accounts.login_customer(
            self.email, self.wrong_password
        )

        result, message = self.accounts.login_customer(
            self.email, self.password
        )

        self.assertTrue(result)
        self.assertEqual(message, "Login successful")
        self.assertEqual(self.customer["failed_attempts"], 0)
        self.assertFalse(self.customer["locked"])


if __name__ == "__main__":
    unittest.main()
