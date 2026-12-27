
import unittest

from source.accounts.customers import CustomerAccounts


class TestLoginEquivalence(unittest.TestCase):

    def setUp(self):
        self.accounts = CustomerAccounts()
        self.email = "test@example.com"
        self.password = "Password123!"

        self.accounts.register_customer(
            "Test Customer",
            self.email,
            "07123456789",
            self.password,
            self.password
        )

    def test_valid_login(self):
        result, message = self.accounts.login_customer(
            self.email, self.password
        )
        self.assertTrue(result)
        self.assertEqual(message, "Login successful")

    def test_incorrect_password(self):
        result, message = self.accounts.login_customer(
            self.email, "WrongPassword123!"
        )
        self.assertFalse(result)
        self.assertEqual(
            self.accounts.customers[self.email]["failed_attempts"], 1
        )

    def test_unregistered_email(self):
        result, message = self.accounts.login_customer(
            "unknown@example.com", self.password
        )
        self.assertFalse(result)
        self.assertEqual(message, "Invalid email or password")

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

    def test_locked_account(self):
        for attempt in range(3):
            self.accounts.login_customer(
                self.email, "WrongPassword123!"
            )

        result, message = self.accounts.login_customer(
            self.email, self.password
        )
        self.assertFalse(result)
        self.assertTrue(
            self.accounts.customers[self.email]["locked"]
        )
        self.assertEqual(message, "Customer account is locked")

    def test_failed_attempt_counter_reset(self):
        self.accounts.login_customer(
            self.email, "WrongPassword123!"
        )

        result, message = self.accounts.login_customer(
            self.email, self.password
        )

        self.assertTrue(result)
        self.assertEqual(
            self.accounts.customers[self.email]["failed_attempts"], 0
        )


if __name__ == "__main__":
    unittest.main()
