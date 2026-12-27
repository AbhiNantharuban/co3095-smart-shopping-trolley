
import unittest

from source.accounts.customers import CustomerAccounts


class TestUpdateBoundary(unittest.TestCase):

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

    def test_password_length_seven(self):
        result, message = self.accounts.update_customer(
            self.email, self.password,
            "Test Customer", self.email, "07123456789",
            "Abcd12!", "Abcd12!"
        )

        self.assertFalse(result)
        self.assertEqual(
            message, "Password must contain at least 8 characters"
        )

    def test_password_length_eight(self):
        result, message = self.accounts.update_customer(
            self.email, self.password,
            "Test Customer", self.email, "07123456789",
            "Abcde12!", "Abcde12!"
        )

        self.assertTrue(result)

    def test_password_length_nine(self):
        result, message = self.accounts.update_customer(
            self.email, self.password,
            "Test Customer", self.email, "07123456789",
            "Abcdef12!", "Abcdef12!"
        )

        self.assertTrue(result)

    def test_phone_length_ten(self):
        result, message = self.accounts.update_customer(
            self.email, self.password,
            "Test Customer", self.email, "0712345678"
        )

        self.assertFalse(result)
        self.assertEqual(message, "Invalid phone number")

    def test_phone_length_eleven(self):
        result, message = self.accounts.update_customer(
            self.email, self.password,
            "Test Customer", self.email, "07123456789"
        )

        self.assertTrue(result)

    def test_phone_length_twelve(self):
        result, message = self.accounts.update_customer(
            self.email, self.password,
            "Test Customer", self.email, "071234567890"
        )

        self.assertFalse(result)
        self.assertEqual(message, "Invalid phone number")

    def test_name_length_zero(self):
        result, message = self.accounts.update_customer(
            self.email, self.password,
            "", self.email, "07123456789"
        )

        self.assertFalse(result)

    def test_name_length_one(self):
        result, message = self.accounts.update_customer(
            self.email, self.password,
            "A", self.email, "07123456789"
        )

        self.assertTrue(result)

    def test_name_length_two(self):
        result, message = self.accounts.update_customer(
            self.email, self.password,
            "Ab", self.email, "07123456789"
        )

        self.assertTrue(result)


if __name__ == "__main__":
    unittest.main()
