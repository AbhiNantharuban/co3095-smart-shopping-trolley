
import unittest

from source.accounts.customers import CustomerAccounts


class TestRegistrationStatements(unittest.TestCase):

    def setUp(self):
        self.accounts = CustomerAccounts()

    def test_valid_registration(self):
        result, message = self.accounts.register_customer(
            "Test Customer", "test@example.com",
            "07123456789", "Password123!", "Password123!"
        )
        self.assertTrue(result)
        self.assertEqual(message, "Customer account created successfully")

    def test_empty_name(self):
        result, message = self.accounts.register_customer(
            "", "test@example.com",
            "07123456789", "Password123!", "Password123!"
        )
        self.assertFalse(result)
        self.assertEqual(message, "Customer name is required")

    def test_invalid_email(self):
        result, message = self.accounts.register_customer(
            "Test Customer", "invalid-email",
            "07123456789", "Password123!", "Password123!"
        )
        self.assertFalse(result)
        self.assertEqual(message, "Invalid email address")

    def test_duplicate_email(self):
        self.accounts.register_customer(
            "Test Customer", "test@example.com",
            "07123456789", "Password123!", "Password123!"
        )

        result, message = self.accounts.register_customer(
            "Another Customer", "test@example.com",
            "07987654321", "Password123!", "Password123!"
        )
        self.assertFalse(result)
        self.assertEqual(message, "Email address is already registered")

    def test_invalid_phone(self):
        result, message = self.accounts.register_customer(
            "Test Customer", "test@example.com",
            "12345", "Password123!", "Password123!"
        )
        self.assertFalse(result)
        self.assertEqual(message, "Invalid phone number")

    def test_short_password(self):
        result, message = self.accounts.register_customer(
            "Test Customer", "test@example.com",
            "07123456789", "Ab1!", "Ab1!"
        )
        self.assertFalse(result)
        self.assertEqual(message, "Password must contain at least 8 characters")

    def test_missing_uppercase(self):
        result, message = self.accounts.register_customer(
            "Test Customer", "test@example.com",
            "07123456789", "password123!", "password123!"
        )
        self.assertFalse(result)
        self.assertEqual(message, "Password must contain an uppercase letter")

    def test_missing_lowercase(self):
        result, message = self.accounts.register_customer(
            "Test Customer", "test@example.com",
            "07123456789", "PASSWORD123!", "PASSWORD123!"
        )
        self.assertFalse(result)
        self.assertEqual(message, "Password must contain a lowercase letter")

    def test_missing_number(self):
        result, message = self.accounts.register_customer(
            "Test Customer", "test@example.com",
            "07123456789", "Password!", "Password!"
        )
        self.assertFalse(result)
        self.assertEqual(message, "Password must contain a number")

    def test_missing_special_character(self):
        result, message = self.accounts.register_customer(
            "Test Customer", "test@example.com",
            "07123456789", "Password123", "Password123"
        )
        self.assertFalse(result)
        self.assertEqual(message, "Password must contain a special character")

    def test_password_mismatch(self):
        result, message = self.accounts.register_customer(
            "Test Customer", "test@example.com",
            "07123456789", "Password123!", "Different123!"
        )
        self.assertFalse(result)
        self.assertEqual(message, "Passwords do not match")


if __name__ == "__main__":
    unittest.main()