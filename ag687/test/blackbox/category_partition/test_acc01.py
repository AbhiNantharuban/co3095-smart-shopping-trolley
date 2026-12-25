
import unittest

from source.accounts.customers import CustomerAccounts


class TestRegistrationCategoryPartition(unittest.TestCase):

    def setUp(self):
        self.accounts = CustomerAccounts()

    # Test Case 1 empty name
    def test_empty_name(self):
        result, message = self.accounts.register_customer(
            "", "test@example.com",
            "07123456789", "Password123!", "Password123!"
        )
        self.assertFalse(result)
        self.assertEqual(message, "Customer name is required")

    # Test Case 2 whitespace
    def test_whitespace_name(self):
        result, message = self.accounts.register_customer(
            "   ", "test@example.com",
            "07123456789", "Password123!", "Password123!"
        )
        self.assertFalse(result)
        self.assertEqual(message, "Customer name is required")

    # Test Case 3 email invalid
    def test_invalid_email(self):
        result, message = self.accounts.register_customer(
            "Test Customer", "invalid-email",
            "07123456789", "Password123!", "Password123!"
        )
        self.assertFalse(result)
        self.assertEqual(message, "Invalid email address")

    # Test Case 4 empty email
    def test_empty_email(self):
        result, message = self.accounts.register_customer(
            "Test Customer", "",
            "07123456789", "Password123!", "Password123!"
        )
        self.assertFalse(result)
        self.assertEqual(message, "Invalid email address")

    # Test Case 5 duplicate email
    def test_duplicate_email(self):
        result, message = self.accounts.register_customer(
            "Test Customer", "test@example.com",
            "07123456789", "Password123!", "Password123!"
        )
        self.assertTrue(result)

        result, message = self.accounts.register_customer(
            "Another Customer", "test@example.com",
            "07987654321", "Password123!", "Password123!"
        )
        self.assertFalse(result)
        self.assertEqual(message, "Email address is already registered")
        self.assertEqual(len(self.accounts.customers), 1)

    # Test Case 6 invalid phone number
    def test_invalid_phone(self):
        result, message = self.accounts.register_customer(
            "Test Customer", "test@example.com",
            "12345", "Password123!", "Password123!"
        )
        self.assertFalse(result)
        self.assertEqual(message, "Invalid phone number")

    # Test Case 7 empty phone number
    def test_empty_phone(self):
        result, message = self.accounts.register_customer(
            "Test Customer", "test@example.com",
            "", "Password123!", "Password123!"
        )
        self.assertFalse(result)
        self.assertEqual(message, "Invalid phone number")

    # Test Case 8 password too short
    def test_short_password(self):
        result, message = self.accounts.register_customer(
            "Test Customer", "test@example.com",
            "07123456789", "Ab1!", "Ab1!"
        )
        self.assertFalse(result)
        self.assertEqual(message, "Password must contain at least 8 characters")

    # Test Case 9 missing uppercase letter
    def test_missing_uppercase(self):
        result, message = self.accounts.register_customer(
            "Test Customer", "test@example.com",
            "07123456789", "password123!", "password123!"
        )
        self.assertFalse(result)
        self.assertEqual(message, "Password must contain an uppercase letter")

    # Test Case 10 missing lowercase letter
    def test_missing_lowercase(self):
        result, message = self.accounts.register_customer(
            "Test Customer", "test@example.com",
            "07123456789", "PASSWORD123!", "PASSWORD123!"
        )
        self.assertFalse(result)
        self.assertEqual(message, "Password must contain a lowercase letter")

    # Test Case 11 missing number
    def test_missing_number(self):
        result, message = self.accounts.register_customer(
            "Test Customer", "test@example.com",
            "07123456789", "Password!", "Password!"
        )
        self.assertFalse(result)
        self.assertEqual(message, "Password must contain a number")

    # Test Case 12 missing special character
    def test_missing_special_character(self):
        result, message = self.accounts.register_customer(
            "Test Customer", "test@example.com",
            "07123456789", "Password123", "Password123"
        )
        self.assertFalse(result)
        self.assertEqual(message, "Password must contain a special character")

    # Test Case 13 non-matching passwords
    def test_password_mismatch(self):
        result, message = self.accounts.register_customer(
            "Test Customer", "test@example.com",
            "07123456789", "Password123!", "Different123!"
        )
        self.assertFalse(result)
        self.assertEqual(message, "Passwords do not match")

    # Test Case 14 all valid inputs
    def test_valid_registration(self):
        result, message = self.accounts.register_customer(
            "Test Customer", "test@example.com",
            "07123456789", "Password123!", "Password123!"
        )
        self.assertTrue(result)
        self.assertEqual(message, "Customer account created successfully")
        self.assertIn("test@example.com", self.accounts.customers)


if __name__ == "__main__":
    unittest.main()
