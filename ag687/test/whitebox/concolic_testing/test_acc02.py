
import unittest

from source.accounts.customers import CustomerAccounts


class TestLoginConcolic(unittest.TestCase):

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

    def test_initial_concrete_execution(self):
        result, message = self.accounts.login_customer(
            self.email, self.password
        )

        self.assertTrue(result)
        self.assertEqual(message, "Login successful")
        self.assertEqual(self.customer["failed_attempts"], 0)

    def test_negate_email_condition(self):
        result, message = self.accounts.login_customer(
            "", self.password
        )

        self.assertFalse(result)
        self.assertEqual(message, "Email and password are required")

    def test_negate_password_condition(self):
        result, message = self.accounts.login_customer(
            self.email, ""
        )

        self.assertFalse(result)
        self.assertEqual(message, "Email and password are required")

    def test_negate_registered_email_condition(self):
        result, message = self.accounts.login_customer(
            "unknown@example.com", self.password
        )

        self.assertFalse(result)
        self.assertEqual(message, "Invalid email or password")

    def test_negate_unlocked_condition(self):
        for attempt in range(3):
            self.accounts.login_customer(
                self.email, self.wrong_password
            )

        result, message = self.accounts.login_customer(
            self.email, self.password
        )

        self.assertFalse(result)
        self.assertEqual(message, "Customer account is locked")
        self.assertTrue(self.customer["locked"])

    def test_negate_password_match_condition(self):
        result, message = self.accounts.login_customer(
            self.email, self.wrong_password
        )

        self.assertFalse(result)
        self.assertEqual(
            message, "Incorrect password. 2 attempts remaining"
        )
        self.assertEqual(self.customer["failed_attempts"], 1)
        self.assertFalse(self.customer["locked"])

    def test_negate_attempt_threshold_condition(self):
        for attempt in range(2):
            self.accounts.login_customer(
                self.email, self.wrong_password
            )

        self.assertEqual(self.customer["failed_attempts"], 2)
        self.assertFalse(self.customer["locked"])

        result, message = self.accounts.login_customer(
            self.email, self.wrong_password
        )

        self.assertFalse(result)
        self.assertEqual(
            message, "Account locked after 3 failed attempts"
        )
        self.assertEqual(self.customer["failed_attempts"], 3)
        self.assertTrue(self.customer["locked"])

    def test_successful_login_after_failed_attempts(self):
        for attempt in range(2):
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
