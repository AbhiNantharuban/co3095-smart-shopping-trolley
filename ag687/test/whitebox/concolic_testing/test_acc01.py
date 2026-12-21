
import unittest

from source.accounts.customers import CustomerAccounts


class TestRegistrationConcolic(unittest.TestCase):

    def setUp(self):
        self.accounts = CustomerAccounts()
        self.name = "Test Customer"
        self.email = "test@example.com"
        self.phone = "07123456789"
        self.password = "Password123!"
        self.confirm_password = "Password123!"

    def register(self):
        return self.accounts.register_customer(
            self.name, self.email, self.phone,
            self.password, self.confirm_password
        )

    def test_initial_concrete_input(self):
        result, message = self.register()
        self.assertTrue(result)

    def test_negate_name_condition(self):
        self.name = ""
        result, message = self.register()
        self.assertFalse(result)
        self.assertEqual(message, "Customer name is required")

    def test_negate_email_condition(self):
        self.email = "invalid-email"
        result, message = self.register()
        self.assertFalse(result)
        self.assertEqual(message, "Invalid email address")

    def test_negate_unique_email_condition(self):
        self.register()
        result, message = self.register()
        self.assertFalse(result)
        self.assertEqual(message, "Email address is already registered")

    def test_negate_phone_condition(self):
        self.phone = "12345"
        result, message = self.register()
        self.assertFalse(result)
        self.assertEqual(message, "Invalid phone number")

    def test_negate_length_condition(self):
        self.password = "Ab1!"
        self.confirm_password = self.password
        result, message = self.register()
        self.assertFalse(result)
        self.assertEqual(message, "Password must contain at least 8 characters")

    def test_negate_uppercase_condition(self):
        self.password = "password123!"
        self.confirm_password = self.password
        result, message = self.register()
        self.assertFalse(result)
        self.assertEqual(message, "Password must contain an uppercase letter")

    def test_negate_lowercase_condition(self):
        self.password = "PASSWORD123!"
        self.confirm_password = self.password
        result, message = self.register()
        self.assertFalse(result)
        self.assertEqual(message, "Password must contain a lowercase letter")

    def test_negate_number_condition(self):
        self.password = "Password!"
        self.confirm_password = self.password
        result, message = self.register()
        self.assertFalse(result)
        self.assertEqual(message, "Password must contain a number")

    def test_negate_special_condition(self):
        self.password = "Password123"
        self.confirm_password = self.password
        result, message = self.register()
        self.assertFalse(result)
        self.assertEqual(message, "Password must contain a special character")

    def test_negate_confirmation_condition(self):
        self.confirm_password = "Different123!"
        result, message = self.register()
        self.assertFalse(result)
        self.assertEqual(message, "Passwords do not match")


if __name__ == "__main__":
    unittest.main()
