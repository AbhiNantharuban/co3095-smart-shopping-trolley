
import unittest

from source.accounts.customers import CustomerAccounts


class TestUpdateLoops(unittest.TestCase):

    def setUp(self):
        self.accounts = CustomerAccounts()
        self.email = "test@example.com"
        self.password = "Password123!"

        result, message = self.accounts.register_customer(
            "Test Customer", self.email, "07123456789",
            self.password, self.password
        )
        self.assertTrue(result)

    def update_password(self, password):
        return self.accounts.update_customer(
            self.email, self.password,
            "Test Customer", self.email, "07123456789",
            password, password
        )

    def test_uppercase_first_character(self):
        result, message = self.update_password("Abcdef1!")
        self.assertTrue(result)

    def test_uppercase_second_character(self):
        result, message = self.update_password("aBcdef1!")
        self.assertTrue(result)

    def test_uppercase_last_character(self):
        result, message = self.update_password("abcdef1!A")
        self.assertTrue(result)

    def test_no_uppercase_character(self):
        result, message = self.update_password("abcdef1!")
        self.assertFalse(result)
        self.assertEqual(
            message, "Password must contain an uppercase letter"
        )

    def test_lowercase_first_character(self):
        result, message = self.update_password("aBCDEF1!")
        self.assertTrue(result)

    def test_lowercase_second_character(self):
        result, message = self.update_password("AbCDEF1!")
        self.assertTrue(result)

    def test_lowercase_last_character(self):
        result, message = self.update_password("ABCDEF1!a")
        self.assertTrue(result)

    def test_no_lowercase_character(self):
        result, message = self.update_password("ABCDEF1!")
        self.assertFalse(result)
        self.assertEqual(
            message, "Password must contain a lowercase letter"
        )

    def test_number_first_character(self):
        result, message = self.update_password("1Abcdef!")
        self.assertTrue(result)

    def test_number_second_character(self):
        result, message = self.update_password("A1bcdef!")
        self.assertTrue(result)

    def test_number_last_character(self):
        result, message = self.update_password("Abcdef!1")
        self.assertTrue(result)

    def test_no_number_character(self):
        result, message = self.update_password("Abcdefg!")
        self.assertFalse(result)
        self.assertEqual(message, "Password must contain a number")

    def test_special_first_character(self):
        result, message = self.update_password("!Abcdef1")
        self.assertTrue(result)

    def test_special_second_character(self):
        result, message = self.update_password("A!bcdef1")
        self.assertTrue(result)

    def test_special_last_character(self):
        result, message = self.update_password("Abcdef1!")
        self.assertTrue(result)

    def test_no_special_character(self):
        result, message = self.update_password("Abcdef12")
        self.assertFalse(result)
        self.assertEqual(
            message, "Password must contain a special character"
        )

    def test_loops_skipped_short_password(self):
        result, message = self.update_password("")

        self.assertFalse(result)
        self.assertEqual(
            message, "Password must contain at least 8 characters"
        )


if __name__ == "__main__":
    unittest.main()
