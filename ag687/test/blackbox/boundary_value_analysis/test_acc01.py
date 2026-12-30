
import unittest

from source.accounts.customers import CustomerAccounts


class TestRegistrationBoundary(unittest.TestCase):

    def setUp(self):
        self.accounts = CustomerAccounts()

    # Password length boundaries

    def test_password_length_seven(self):
        result, message = self.accounts.register_customer(
            "Test Customer", "test@example.com",
            "07123456789", "Abcd12!", "Abcd12!"
        )
        self.assertFalse(result)

    def test_password_length_eight(self):
        result, message = self.accounts.register_customer(
            "Test Customer", "test@example.com",
            "07123456789", "Abcde12!", "Abcde12!"
        )
        self.assertTrue(result)

    def test_password_length_nine(self):
        result, message = self.accounts.register_customer(
            "Test Customer", "test@example.com",
            "07123456789", "Abcdef12!", "Abcdef12!"
        )
        self.assertTrue(result)

    # Phone number length boundaries

    def test_phone_length_ten(self):
        result, message = self.accounts.register_customer(
            "Test Customer", "test@example.com",
            "0712345678", "Password123!", "Password123!"
        )
        self.assertFalse(result)

    def test_phone_length_eleven(self):
        result, message = self.accounts.register_customer(
            "Test Customer", "test@example.com",
            "07123456789", "Password123!", "Password123!"
        )
        self.assertTrue(result)

    def test_phone_length_twelve(self):
        result, message = self.accounts.register_customer(
            "Test Customer", "test@example.com",
            "071234567890", "Password123!", "Password123!"
        )
        self.assertFalse(result)


if __name__ == "__main__":
    unittest.main()
