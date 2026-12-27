
import unittest

from source.accounts.customers import CustomerAccounts


class TestLoginConditions(unittest.TestCase):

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

    def test_both_credentials_empty(self):
        result, message = self.accounts.login_customer("", "")

        self.assertFalse(result)
        self.assertEqual(message, "Email and password are required")

    def test_only_email_empty(self):
        result, message = self.accounts.login_customer(
            "", self.password
        )

        self.assertFalse(result)
        self.assertEqual(message, "Email and password are required")

    def test_only_password_empty(self):
        result, message = self.accounts.login_customer(
            self.email, ""
        )

        self.assertFalse(result)
        self.assertEqual(message, "Email and password are required")

    def test_both_credentials_provided(self):
        result, message = self.accounts.login_customer(
            self.email, self.password
        )

        self.assertTrue(result)
        self.assertEqual(message, "Login successful")

    def test_email_not_registered(self):
        result, message = self.accounts.login_customer(
            "unknown@example.com", self.password
        )

        self.assertFalse(result)
        self.assertEqual(message, "Invalid email or password")

    def test_account_unlocked(self):
        self.assertFalse(self.customer["locked"])

        result, message = self.accounts.login_customer(
            self.email, self.password
        )

        self.assertTrue(result)

    def test_account_locked(self):
        for attempt in range(3):
            self.accounts.login_customer(
                self.email, self.wrong_password
            )

        result, message = self.accounts.login_customer(
            self.email, self.password
        )

        self.assertFalse(result)
        self.assertEqual(message, "Customer account is locked")

    def test_password_incorrect_below_threshold(self):
        result, message = self.accounts.login_customer(
            self.email, self.wrong_password
        )

        self.assertFalse(result)
        self.assertEqual(self.customer["failed_attempts"], 1)
        self.assertFalse(self.customer["locked"])
        self.assertEqual(
            message, "Incorrect password. 2 attempts remaining"
        )

    def test_password_incorrect_at_threshold(self):
        for attempt in range(3):
            result, message = self.accounts.login_customer(
                self.email, self.wrong_password
            )

        self.assertFalse(result)
        self.assertEqual(self.customer["failed_attempts"], 3)
        self.assertTrue(self.customer["locked"])
        self.assertEqual(
            message, "Account locked after 3 failed attempts"
        )

    def test_password_correct_counter_reset(self):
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
