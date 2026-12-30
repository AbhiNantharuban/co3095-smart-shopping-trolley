
import unittest

from source.accounts.customers import CustomerAccounts


class TestUpdateStatements(unittest.TestCase):

    def setUp(self):
        self.accounts = CustomerAccounts()
        self.email = "test@example.com"
        self.password = "Password123!"

        result, message = self.accounts.register_customer(
            "Test Customer", self.email, "07123456789",
            self.password, self.password
        )
        self.assertTrue(result)

    def update(self, **changes):
        details = {
            "email": self.email,
            "current_password": self.password,
            "new_name": "Updated Customer",
            "new_email": self.email,
            "new_phone": "07987654321"
        }
        details.update(changes)
        return self.accounts.update_customer(**details)

    def test_unknown_account(self):
        result, message = self.update(
            email="unknown@example.com"
        )
        self.assertFalse(result)
        self.assertEqual(message, "Customer account not found")

    def test_locked_account(self):
        for attempt in range(3):
            self.accounts.login_customer(self.email, "WrongPassword")

        result, message = self.update()
        self.assertFalse(result)
        self.assertEqual(message, "Customer account is locked")

    def test_authentication_failure(self):
        result, message = self.update(
            current_password="WrongPassword"
        )
        self.assertFalse(result)
        self.assertEqual(
            message, "Incorrect password. 2 attempts remaining"
        )

    def test_empty_name(self):
        result, message = self.update(new_name="")
        self.assertFalse(result)
        self.assertEqual(message, "Customer name is required")

    def test_invalid_email(self):
        result, message = self.update(new_email="invalid")
        self.assertFalse(result)
        self.assertEqual(message, "Invalid email address")

    def test_duplicate_email(self):
        result, message = self.accounts.register_customer(
            "Other Customer", "other@example.com",
            "07123456789", self.password, self.password
        )
        self.assertTrue(result)

        result, message = self.update(
            new_email="other@example.com"
        )
        self.assertFalse(result)
        self.assertEqual(message, "Email address is already registered")

    def test_invalid_phone(self):
        result, message = self.update(new_phone="123")
        self.assertFalse(result)
        self.assertEqual(message, "Invalid phone number")

    def test_missing_confirmation(self):
        result, message = self.update(
            new_password="NewPassword123!"
        )
        self.assertFalse(result)
        self.assertEqual(
            message, "Both new password fields are required"
        )

    def test_short_password(self):
        result, message = self.update(
            new_password="Ab1!", confirm_password="Ab1!"
        )
        self.assertFalse(result)
        self.assertEqual(
            message, "Password must contain at least 8 characters"
        )

    def test_missing_uppercase(self):
        result, message = self.update(
            new_password="password123!",
            confirm_password="password123!"
        )
        self.assertFalse(result)
        self.assertEqual(
            message, "Password must contain an uppercase letter"
        )

    def test_missing_lowercase(self):
        result, message = self.update(
            new_password="PASSWORD123!",
            confirm_password="PASSWORD123!"
        )
        self.assertFalse(result)
        self.assertEqual(
            message, "Password must contain a lowercase letter"
        )

    def test_missing_number(self):
        result, message = self.update(
            new_password="Password!",
            confirm_password="Password!"
        )
        self.assertFalse(result)
        self.assertEqual(message, "Password must contain a number")

    def test_missing_special_character(self):
        result, message = self.update(
            new_password="Password123",
            confirm_password="Password123"
        )
        self.assertFalse(result)
        self.assertEqual(
            message, "Password must contain a special character"
        )

    def test_password_mismatch(self):
        result, message = self.update(
            new_password="NewPassword123!",
            confirm_password="Different123!"
        )
        self.assertFalse(result)
        self.assertEqual(message, "Passwords do not match")

    def test_successful_update(self):
        result, message = self.update()
        self.assertTrue(result)
        self.assertEqual(
            message, "Customer information updated successfully"
        )

    def test_email_and_password_update(self):
        result, message = self.update(
            new_email="new@example.com",
            new_password="NewPassword123!",
            confirm_password="NewPassword123!"
        )
        self.assertTrue(result)
        self.assertNotIn(self.email, self.accounts.customers)
        self.assertIn("new@example.com", self.accounts.customers)

        result, message = self.accounts.login_customer(
            "new@example.com", "NewPassword123!"
        )
        self.assertTrue(result)


if __name__ == "__main__":
    unittest.main()
