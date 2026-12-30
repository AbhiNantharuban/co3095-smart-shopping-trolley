
import unittest

from source.accounts.customers import CustomerAccounts


class TestUpdateEquivalence(unittest.TestCase):

    def setUp(self):
        self.accounts = CustomerAccounts()
        self.email = "test@example.com"
        self.password = "Password123!"

        result, message = self.accounts.register_customer(
            "Test Customer",
            self.email,
            "07123456789",
            self.password,
            self.password
        )
        self.assertTrue(result)

    def test_valid_information_update(self):
        result, message = self.accounts.update_customer(
            self.email, self.password,
            "Updated Customer", self.email, "07987654321"
        )

        self.assertTrue(result)
        self.assertEqual(
            message, "Customer information updated successfully"
        )
        self.assertEqual(
            self.accounts.customers[self.email]["name"],
            "Updated Customer"
        )
        self.assertEqual(
            self.accounts.customers[self.email]["phone"],
            "07987654321"
        )

    def test_unknown_account(self):
        result, message = self.accounts.update_customer(
            "unknown@example.com", self.password,
            "Updated Customer", self.email, "07123456789"
        )

        self.assertFalse(result)
        self.assertEqual(message, "Customer account not found")

    def test_incorrect_current_password(self):
        result, message = self.accounts.update_customer(
            self.email, "WrongPassword123!",
            "Updated Customer", self.email, "07123456789"
        )

        self.assertFalse(result)
        self.assertEqual(
            self.accounts.customers[self.email]["name"],
            "Test Customer"
        )

    def test_locked_account(self):
        for attempt in range(3):
            self.accounts.login_customer(
                self.email, "WrongPassword123!"
            )

        result, message = self.accounts.update_customer(
            self.email, self.password,
            "Updated Customer", self.email, "07123456789"
        )

        self.assertFalse(result)
        self.assertEqual(message, "Customer account is locked")

    def test_empty_name(self):
        result, message = self.accounts.update_customer(
            self.email, self.password,
            "", self.email, "07123456789"
        )

        self.assertFalse(result)
        self.assertEqual(message, "Customer name is required")

    def test_invalid_email(self):
        result, message = self.accounts.update_customer(
            self.email, self.password,
            "Updated Customer", "invalid-email", "07123456789"
        )

        self.assertFalse(result)
        self.assertEqual(message, "Invalid email address")

    def test_duplicate_email(self):
        result, message = self.accounts.register_customer(
            "Another Customer",
            "other@example.com",
            "07987654321",
            self.password,
            self.password
        )
        self.assertTrue(result)

        result, message = self.accounts.update_customer(
            self.email, self.password,
            "Updated Customer", "other@example.com", "07123456789"
        )

        self.assertFalse(result)
        self.assertEqual(message, "Email address is already registered")

    def test_invalid_phone(self):
        result, message = self.accounts.update_customer(
            self.email, self.password,
            "Updated Customer", self.email, "12345"
        )

        self.assertFalse(result)
        self.assertEqual(message, "Invalid phone number")

    def test_valid_email_change(self):
        result, message = self.accounts.update_customer(
            self.email, self.password,
            "Updated Customer", "new@example.com", "07123456789"
        )

        self.assertTrue(result)
        self.assertNotIn(self.email, self.accounts.customers)
        self.assertIn("new@example.com", self.accounts.customers)

        result, message = self.accounts.login_customer(
            "new@example.com", self.password
        )
        self.assertTrue(result)

    def test_valid_password_change(self):
        new_password = "NewPassword123!"

        result, message = self.accounts.update_customer(
            self.email, self.password,
            "Test Customer", self.email, "07123456789",
            new_password, new_password
        )

        self.assertTrue(result)

        result, message = self.accounts.login_customer(
            self.email, self.password
        )
        self.assertFalse(result)

        result, message = self.accounts.login_customer(
            self.email, new_password
        )
        self.assertTrue(result)

    def test_short_password(self):
        result, message = self.accounts.update_customer(
            self.email, self.password,
            "Test Customer", self.email, "07123456789",
            "Ab1!", "Ab1!"
        )

        self.assertFalse(result)
        self.assertEqual(
            message, "Password must contain at least 8 characters"
        )

    def test_password_mismatch(self):
        result, message = self.accounts.update_customer(
            self.email, self.password,
            "Test Customer", self.email, "07123456789",
            "NewPassword123!", "Different123!"
        )

        self.assertFalse(result)
        self.assertEqual(message, "Passwords do not match")

    def test_missing_password_confirmation(self):
        result, message = self.accounts.update_customer(
            self.email, self.password,
            "Test Customer", self.email, "07123456789",
            "NewPassword123!", None
        )

        self.assertFalse(result)
        self.assertEqual(
            message, "Both new password fields are required"
        )


if __name__ == "__main__":
    unittest.main()
