
import unittest

from source.accounts.customers import CustomerAccounts


class TestUpdateConditions(unittest.TestCase):

    def setUp(self):
        self.accounts = CustomerAccounts()
        self.email = "test@example.com"
        self.password = "Password123!"
        self.new_password = "NewPassword123!"

        result, message = self.accounts.register_customer(
            "Test Customer", self.email, "07123456789",
            self.password, self.password
        )
        self.assertTrue(result)

        result, message = self.accounts.register_customer(
            "Other Customer", "other@example.com",
            "07987654321", self.password, self.password
        )
        self.assertTrue(result)

    def update(self, email=None, password=None, confirmation=None):
        if email is None:
            email = self.email

        return self.accounts.update_customer(
            self.email, self.password,
            "Updated Customer", email, "07123456789",
            password, confirmation
        )

    def test_email_unchanged(self):
        result, message = self.update(email=self.email)
        self.assertTrue(result)

    def test_email_changed_unique(self):
        result, message = self.update(
            email="new@example.com"
        )
        self.assertTrue(result)

    def test_email_changed_duplicate(self):
        result, message = self.update(
            email="other@example.com"
        )
        self.assertFalse(result)
        self.assertEqual(message, "Email address is already registered")

    def test_neither_password_field_provided(self):
        result, message = self.update()
        self.assertTrue(result)

    def test_only_new_password_provided(self):
        result, message = self.update(
            password=self.new_password
        )
        self.assertFalse(result)
        self.assertEqual(
            message, "Both new password fields are required"
        )

    def test_only_confirmation_provided(self):
        result, message = self.update(
            confirmation=self.new_password
        )
        self.assertFalse(result)
        self.assertEqual(
            message, "Both new password fields are required"
        )

    def test_both_password_fields_provided(self):
        result, message = self.update(
            password=self.new_password,
            confirmation=self.new_password
        )
        self.assertTrue(result)

    def test_password_fields_do_not_match(self):
        result, message = self.update(
            password=self.new_password,
            confirmation="Different123!"
        )
        self.assertFalse(result)
        self.assertEqual(message, "Passwords do not match")


if __name__ == "__main__":
    unittest.main()
