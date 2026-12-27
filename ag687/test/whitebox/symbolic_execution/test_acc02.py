
import unittest

from source.accounts.customers import CustomerAccounts


class TestLoginSymbolic(unittest.TestCase):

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

    # P1: NOT C1
    def test_empty_email_path(self):
        result, message = self.accounts.login_customer(
            "", self.password
        )

        self.assertFalse(result)
        self.assertEqual(message, "Email and password are required")

    # P2: C1 AND NOT C2
    def test_empty_password_path(self):
        result, message = self.accounts.login_customer(
            self.email, ""
        )

        self.assertFalse(result)
        self.assertEqual(message, "Email and password are required")

    # P3: C1 AND C2 AND NOT C3
    def test_unknown_email_path(self):
        result, message = self.accounts.login_customer(
            "unknown@example.com", self.password
        )

        self.assertFalse(result)
        self.assertEqual(message, "Invalid email or password")

    # P4: C1 AND C2 AND C3 AND NOT C4
    def test_locked_account_path(self):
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

    # P5: C1-C4 AND NOT C5 AND NOT C6
    def test_incorrect_password_path(self):
        result, message = self.accounts.login_customer(
            self.email, self.wrong_password
        )

        self.assertFalse(result)
        self.assertEqual(
            message, "Incorrect password. 2 attempts remaining"
        )
        self.assertEqual(self.customer["failed_attempts"], 1)
        self.assertFalse(self.customer["locked"])

    # P6: C1-C4 AND NOT C5 AND C6
    def test_account_locking_path(self):
        for attempt in range(2):
            self.accounts.login_customer(
                self.email, self.wrong_password
            )

        result, message = self.accounts.login_customer(
            self.email, self.wrong_password
        )

        self.assertFalse(result)
        self.assertEqual(
            message, "Account locked after 3 failed attempts"
        )
        self.assertEqual(self.customer["failed_attempts"], 3)
        self.assertTrue(self.customer["locked"])

    # P7: C1-C5
    def test_successful_login_path(self):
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
