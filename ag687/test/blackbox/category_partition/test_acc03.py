
import unittest

from source.accounts.customers import CustomerAccounts


class TestUpdateCategoryPartition(unittest.TestCase):

    def setUp(self):
        self.accounts = CustomerAccounts()
        self.email = "test@example.com"
        self.password = "Password123!"
        self.name = "Updated Customer"
        self.phone = "07987654321"
        self.new_password = "NewPassword123!"

        result, message = self.accounts.register_customer(
            "Test Customer",
            self.email,
            "07123456789",
            self.password,
            self.password
        )
        self.assertTrue(result)

    # Test Case 1
    def test_unknown_account(self):
        result, message = self.accounts.update_customer(
            "unknown@example.com", self.password,
            self.name, self.email, self.phone
        )

        self.assertFalse(result)
        self.assertEqual(message, "Customer account not found")

    # Test Case 2
    def test_locked_account(self):
        for attempt in range(3):
            self.accounts.login_customer(
                self.email, "WrongPassword123!"
            )

        result, message = self.accounts.update_customer(
            self.email, self.password,
            self.name, self.email, self.phone
        )

        self.assertFalse(result)
        self.assertEqual(message, "Customer account is locked")

    # Test Case 3
    def test_incorrect_current_password(self):
        result, message = self.accounts.update_customer(
            self.email, "WrongPassword123!",
            self.name, self.email, self.phone
        )

        self.assertFalse(result)
        self.assertEqual(
            message, "Incorrect password. 2 attempts remaining"
        )

    # Test Case 4
    def test_empty_current_password(self):
        result, message = self.accounts.update_customer(
            self.email, "",
            self.name, self.email, self.phone
        )

        self.assertFalse(result)
        self.assertEqual(message, "Email and password are required")

    # Test Case 5
    def test_empty_name(self):
        result, message = self.accounts.update_customer(
            self.email, self.password,
            "", self.email, self.phone
        )

        self.assertFalse(result)
        self.assertEqual(message, "Customer name is required")

    # Test Case 6
    def test_whitespace_name(self):
        result, message = self.accounts.update_customer(
            self.email, self.password,
            "   ", self.email, self.phone
        )

        self.assertFalse(result)
        self.assertEqual(message, "Customer name is required")

    # Test Case 7
    def test_invalid_email(self):
        result, message = self.accounts.update_customer(
            self.email, self.password,
            self.name, "invalid-email", self.phone
        )

        self.assertFalse(result)
        self.assertEqual(message, "Invalid email address")

    # Test Case 8
    def test_duplicate_email(self):
        result, message = self.accounts.register_customer(
            "Another Customer",
            "other@example.com",
            "07123456789",
            self.password,
            self.password
        )
        self.assertTrue(result)

        result, message = self.accounts.update_customer(
            self.email, self.password,
            self.name, "other@example.com", self.phone
        )

        self.assertFalse(result)
        self.assertEqual(message, "Email address is already registered")

    # Test Case 9
    def test_invalid_phone(self):
        result, message = self.accounts.update_customer(
            self.email, self.password,
            self.name, self.email, "12345"
        )

        self.assertFalse(result)
        self.assertEqual(message, "Invalid phone number")

    # Test Case 10
    def test_missing_confirmation(self):
        result, message = self.accounts.update_customer(
            self.email, self.password,
            self.name, self.email, self.phone,
            self.new_password, None
        )

        self.assertFalse(result)
        self.assertEqual(
            message, "Both new password fields are required"
        )

    # Test Case 11
    def test_missing_new_password(self):
        result, message = self.accounts.update_customer(
            self.email, self.password,
            self.name, self.email, self.phone,
            None, self.new_password
        )

        self.assertFalse(result)
        self.assertEqual(
            message, "Both new password fields are required"
        )

    # Test Case 12
    def test_short_password(self):
        result, message = self.accounts.update_customer(
            self.email, self.password,
            self.name, self.email, self.phone,
            "Ab1!", "Ab1!"
        )

        self.assertFalse(result)
        self.assertEqual(
            message, "Password must contain at least 8 characters"
        )

    # Test Case 13
    def test_missing_uppercase(self):
        result, message = self.accounts.update_customer(
            self.email, self.password,
            self.name, self.email, self.phone,
            "password123!", "password123!"
        )

        self.assertFalse(result)
        self.assertEqual(
            message, "Password must contain an uppercase letter"
        )

    # Test Case 14
    def test_missing_lowercase(self):
        result, message = self.accounts.update_customer(
            self.email, self.password,
            self.name, self.email, self.phone,
            "PASSWORD123!", "PASSWORD123!"
        )

        self.assertFalse(result)
        self.assertEqual(
            message, "Password must contain a lowercase letter"
        )

    # Test Case 15
    def test_missing_number(self):
        result, message = self.accounts.update_customer(
            self.email, self.password,
            self.name, self.email, self.phone,
            "Password!", "Password!"
        )

        self.assertFalse(result)
        self.assertEqual(
            message, "Password must contain a number"
        )

    # Test Case 16
    def test_missing_special_character(self):
        result, message = self.accounts.update_customer(
            self.email, self.password,
            self.name, self.email, self.phone,
            "Password123", "Password123"
        )

        self.assertFalse(result)
        self.assertEqual(
            message, "Password must contain a special character"
        )

    # Test Case 17
    def test_password_mismatch(self):
        result, message = self.accounts.update_customer(
            self.email, self.password,
            self.name, self.email, self.phone,
            self.new_password, "Different123!"
        )

        self.assertFalse(result)
        self.assertEqual(message, "Passwords do not match")

    # Test Case 18
    def test_same_email_no_password_change(self):
        result, message = self.accounts.update_customer(
            self.email, self.password,
            self.name, self.email, self.phone
        )

        self.assertTrue(result)
        self.assertEqual(
            self.accounts.customers[self.email]["name"],
            self.name
        )
        self.assertEqual(
            self.accounts.customers[self.email]["phone"],
            self.phone
        )

        result, message = self.accounts.login_customer(
            self.email, self.password
        )
        self.assertTrue(result)

    # Test Case 19
    def test_same_email_with_password_change(self):
        result, message = self.accounts.update_customer(
            self.email, self.password,
            self.name, self.email, self.phone,
            self.new_password, self.new_password
        )

        self.assertTrue(result)

        result, message = self.accounts.login_customer(
            self.email, self.password
        )
        self.assertFalse(result)

        result, message = self.accounts.login_customer(
            self.email, self.new_password
        )
        self.assertTrue(result)

    # Test Case 20
    def test_new_email_no_password_change(self):
        new_email = "new@example.com"

        result, message = self.accounts.update_customer(
            self.email, self.password,
            self.name, new_email, self.phone
        )

        self.assertTrue(result)
        self.assertNotIn(self.email, self.accounts.customers)
        self.assertIn(new_email, self.accounts.customers)

        result, message = self.accounts.login_customer(
            new_email, self.password
        )
        self.assertTrue(result)

    # Test Case 21
    def test_new_email_with_password_change(self):
        new_email = "new@example.com"

        result, message = self.accounts.update_customer(
            self.email, self.password,
            self.name, new_email, self.phone,
            self.new_password, self.new_password
        )

        self.assertTrue(result)
        self.assertNotIn(self.email, self.accounts.customers)
        self.assertIn(new_email, self.accounts.customers)

        result, message = self.accounts.login_customer(
            new_email, self.password
        )
        self.assertFalse(result)

        result, message = self.accounts.login_customer(
            new_email, self.new_password
        )
        self.assertTrue(result)


if __name__ == "__main__":
    unittest.main()
