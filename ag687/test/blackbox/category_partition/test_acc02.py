
import unittest

from source.accounts.customers import CustomerAccounts


class TestLoginCategoryPartition(unittest.TestCase):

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

    def failed_attempts(self, attempts):
        for attempt in range(attempts):
            self.accounts.login_customer(
                self.email, self.wrong_password
            )

    # Test Case 1
    def test_unregistered_email(self):
        result, message = self.accounts.login_customer(
            "unknown@example.com", self.password
        )
        self.assertFalse(result)
        self.assertEqual(message, "Invalid email or password")

    # Test Case 2
    def test_empty_email(self):
        result, message = self.accounts.login_customer(
            "", self.password
        )
        self.assertFalse(result)
        self.assertEqual(message, "Email and password are required")

    # Test Case 3
    def test_empty_password(self):
        result, message = self.accounts.login_customer(
            self.email, ""
        )
        self.assertFalse(result)
        self.assertEqual(message, "Email and password are required")

    # Test Case 4
    def test_locked_account(self):
        self.failed_attempts(3)

        result, message = self.accounts.login_customer(
            self.email, self.password
        )
        self.assertFalse(result)
        self.assertEqual(message, "Customer account is locked")
        self.assertTrue(self.customer["locked"])

    # Test Case 5
    def test_correct_password_zero_attempts(self):
        result, message = self.accounts.login_customer(
            self.email, self.password
        )
        self.assertTrue(result)
        self.assertEqual(self.customer["failed_attempts"], 0)
        self.assertFalse(self.customer["locked"])

    # Test Case 6
    def test_correct_password_one_attempt(self):
        self.failed_attempts(1)

        result, message = self.accounts.login_customer(
            self.email, self.password
        )
        self.assertTrue(result)
        self.assertEqual(self.customer["failed_attempts"], 0)
        self.assertFalse(self.customer["locked"])

    # Test Case 7
    def test_correct_password_two_attempts(self):
        self.failed_attempts(2)

        result, message = self.accounts.login_customer(
            self.email, self.password
        )
        self.assertTrue(result)
        self.assertEqual(self.customer["failed_attempts"], 0)
        self.assertFalse(self.customer["locked"])

    # Test Case 8
    def test_incorrect_password_zero_attempts(self):
        result, message = self.accounts.login_customer(
            self.email, self.wrong_password
        )
        self.assertFalse(result)
        self.assertEqual(self.customer["failed_attempts"], 1)
        self.assertFalse(self.customer["locked"])

    # Test Case 9
    def test_incorrect_password_one_attempt(self):
        self.failed_attempts(1)

        result, message = self.accounts.login_customer(
            self.email, self.wrong_password
        )
        self.assertFalse(result)
        self.assertEqual(self.customer["failed_attempts"], 2)
        self.assertFalse(self.customer["locked"])

    # Test Case 10
    def test_incorrect_password_two_attempts(self):
        self.failed_attempts(2)

        result, message = self.accounts.login_customer(
            self.email, self.wrong_password
        )
        self.assertFalse(result)
        self.assertEqual(self.customer["failed_attempts"], 3)
        self.assertTrue(self.customer["locked"])
        self.assertEqual(message, "Account locked after 3 failed attempts")


if __name__ == "__main__":
    unittest.main()
