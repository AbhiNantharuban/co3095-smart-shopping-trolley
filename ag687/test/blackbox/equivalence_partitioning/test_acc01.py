import unittest

from source.accounts.customers import CustomerAccounts


class TestRegistration(unittest.TestCase):

    def setUp(self):
        self.accounts = CustomerAccounts()

    def test_valid_registration(self):
        result, message = self.accounts.register_customer(
            "Test Customer", "test@example.com",
            "07123456789", "Password123!", "Password123!"
        )
        self.assertTrue(result)
        self.assertIn("test@example.com", self.accounts.customers)

    def test_empty_name(self):
        result, message = self.accounts.register_customer(
            "", "test@example.com",
            "07123456789", "Password123!", "Password123!"
        )
        self.assertFalse(result)
        self.assertEqual(len(self.accounts.customers), 0)

    def test_whitespace_name(self):
        result, message = self.accounts.register_customer(
            "   ", "test@example.com",
            "07123456789", "Password123!", "Password123!"
        )
        self.assertFalse(result)

    def test_invalid_email(self):
        result, message = self.accounts.register_customer(
            "Test Customer", "invalid-email",
            "07123456789", "Password123!", "Password123!"
        )
        self.assertFalse(result)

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
        self.assertEqual(len(self.accounts.customers), 1)

    def test_invalid_phone(self):
        result, message = self.accounts.register_customer(
            "Test Customer", "test@example.com",
            "12345", "Password123!", "Password123!"
        )
        self.assertFalse(result)

    def test_short_password(self):
        result, message = self.accounts.register_customer(
            "Test Customer", "test@example.com",
            "07123456789", "Ab1!", "Ab1!"
        )
        self.assertFalse(result)

    def test_invalid_password_complexity(self):
        result, message = self.accounts.register_customer(
            "Test Customer", "test@example.com",
            "07123456789", "password123", "password123"
        )
        self.assertFalse(result)

    def test_password_mismatch(self):
        result, message = self.accounts.register_customer(
            "Test Customer", "test@example.com",
            "07123456789", "Password123!", "Different123!"
        )
        self.assertFalse(result)

    def test_default_account_values(self):
        self.accounts.register_customer(
            "Test Customer", "test@example.com",
            "07123456789", "Password123!", "Password123!"
        )

        customer = self.accounts.customers["test@example.com"]

        self.assertEqual(customer["loyalty_points"], 0)
        self.assertEqual(customer["membership_tier"], "Bronze")


if __name__ == "__main__":
    unittest.main()
