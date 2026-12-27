
import unittest

from source.accounts.customers import CustomerAccounts


class TestUpdateConcolic(unittest.TestCase):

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

    def update(self, **changes):
        details = {
            "email": self.email,
            "current_password": self.password,
            "new_name": "Updated Customer",
            "new_email": self.email,
            "new_phone": "07987654321",
            "new_password": self.new_password,
            "confirm_password": self.new_password
        }

        details.update(changes)
        return self.accounts.update_customer(**details)

    def test_initial_concrete_execution(self):
        result, message = self.update()

        self.assertTrue(result)
        self.assertEqual(
            message, "Customer information updated successfully"
        )

    def test_negate_existing_account(self):
        result, message = self.update(
            email="unknown@example.com"
        )
        self.assertFalse(result)
        self.assertEqual(message, "Customer account not found")

    def test_negate_unlocked_account(self):
        for attempt in range(3):
            self.accounts.login_customer(
                self.email, "WrongPassword"
            )

        result, message = self.update()
        self.assertFalse(result)
        self.assertEqual(message, "Customer account is locked")

    def test_negate_authentication(self):
        result, message = self.update(
            current_password="WrongPassword"
        )
        self.assertFalse(result)
        self.assertEqual(
            message, "Incorrect password. 2 attempts remaining"
        )

    def test_negate_valid_name(self):
        result, message = self.update(new_name="")
        self.assertFalse(result)
        self.assertEqual(message, "Customer name is required")

    def test_negate_valid_email(self):
        result, message = self.update(new_email="invalid")
        self.assertFalse(result)
        self.assertEqual(message, "Invalid email address")

    def test_negate_unique_email(self):
        result, message = self.accounts.register_customer(
            "Other Customer", "other@example.com",
            "07123456789", self.password, self.password
        )
        self.assertTrue(result)

        result, message = self.update(
            new_email="other@example.com"
        )

        self.assertFalse(result)
        self.assertEqual(
            message, "Email address is already registered"
        )

    def test_negate_valid_phone(self):
        result, message = self.update(new_phone="123")
        self.assertFalse(result)
        self.assertEqual(message, "Invalid phone number")

    def test_negate_confirmation_provided(self):
        result, message = self.update(confirm_password=None)
        self.assertFalse(result)
        self.assertEqual(
            message, "Both new password fields are required"
        )

    def test_negate_password_provided(self):
        result, message = self.update(new_password=None)
        self.assertFalse(result)
        self.assertEqual(
            message, "Both new password fields are required"
        )

    def test_negate_password_length(self):
        result, message = self.update(
            new_password="Abcd12!",
            confirm_password="Abcd12!"
        )
        self.assertFalse(result)
        self.assertEqual(
            message, "Password must contain at least 8 characters"
        )

    def test_negate_uppercase_condition(self):
        result, message = self.update(
            new_password="newpassword123!",
            confirm_password="newpassword123!"
        )
        self.assertFalse(result)
        self.assertEqual(
            message, "Password must contain an uppercase letter"
        )

    def test_negate_lowercase_condition(self):
        result, message = self.update(
            new_password="NEWPASSWORD123!",
            confirm_password="NEWPASSWORD123!"
        )
        self.assertFalse(result)
        self.assertEqual(
            message, "Password must contain a lowercase letter"
        )

    def test_negate_number_condition(self):
        result, message = self.update(
            new_password="NewPassword!",
            confirm_password="NewPassword!"
        )
        self.assertFalse(result)
        self.assertEqual(
            message, "Password must contain a number"
        )

    def test_negate_special_character_condition(self):
        result, message = self.update(
            new_password="NewPassword123",
            confirm_password="NewPassword123"
        )
        self.assertFalse(result)
        self.assertEqual(
            message, "Password must contain a special character"
        )

    def test_negate_matching_passwords(self):
        result, message = self.update(
            confirm_password="Different123!"
        )
        self.assertFalse(result)
        self.assertEqual(message, "Passwords do not match")

    def test_no_password_change(self):
        result, message = self.update(
            new_password=None,
            confirm_password=None
        )
        self.assertTrue(result)

        result, message = self.accounts.login_customer(
            self.email, self.password
        )
        self.assertTrue(result)

    def test_alternative_email_change(self):
        result, message = self.update(
            new_email="new@example.com"
        )
        self.assertTrue(result)
        self.assertNotIn(self.email, self.accounts.customers)
        self.assertIn("new@example.com", self.accounts.customers)

        result, message = self.accounts.login_customer(
            "new@example.com", self.new_password
        )
        self.assertTrue(result)

    def test_email_change_without_password_change(self):
        result, message = self.update(
            new_email="new@example.com",
            new_password=None,
            confirm_password=None
        )
        self.assertTrue(result)
        self.assertNotIn(self.email, self.accounts.customers)

        result, message = self.accounts.login_customer(
            "new@example.com", self.password
        )
        self.assertTrue(result)


if __name__ == "__main__":
    unittest.main()
