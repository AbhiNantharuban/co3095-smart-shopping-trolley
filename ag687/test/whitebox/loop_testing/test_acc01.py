
import unittest

from source.accounts.customers import CustomerAccounts


class TestRegistrationLoops(unittest.TestCase):

    def setUp(self):
        self.accounts = CustomerAccounts()

    def register(self, password):
        return self.accounts.register_customer(
            "Test Customer", "test@example.com",
            "07123456789", password, password
        )

    def test_loop_skipped(self):
        result, message = self.register("")
        self.assertFalse(result)
        self.assertEqual(message, "Password must contain at least 8 characters")

    def test_uppercase_first_character(self):
        result, message = self.register("Abcdef1!")
        self.assertTrue(result)

    def test_uppercase_second_character(self):
        result, message = self.register("aBcdef1!")
        self.assertTrue(result)

    def test_uppercase_middle_character(self):
        result, message = self.register("abcDef1!")
        self.assertTrue(result)

    def test_uppercase_penultimate_character(self):
        result, message = self.register("abcdefA1!")
        self.assertTrue(result)

    def test_uppercase_last_character(self):
        result, message = self.register("abcdef1!A")
        self.assertTrue(result)

    def test_uppercase_not_found(self):
        result, message = self.register("abcdef1!")
        self.assertFalse(result)
        self.assertEqual(message, "Password must contain an uppercase letter")

    def test_lowercase_first_character(self):
        result, message = self.register("aBCDEF1!")
        self.assertTrue(result)

    def test_lowercase_last_character(self):
        result, message = self.register("ABCDEF1!a")
        self.assertTrue(result)

    def test_lowercase_not_found(self):
        result, message = self.register("ABCDEF1!")
        self.assertFalse(result)
        self.assertEqual(message, "Password must contain a lowercase letter")

    def test_number_first_character(self):
        result, message = self.register("1Abcdef!")
        self.assertTrue(result)

    def test_number_last_character(self):
        result, message = self.register("Abcdef!1")
        self.assertTrue(result)

    def test_number_not_found(self):
        result, message = self.register("Abcdefg!")
        self.assertFalse(result)
        self.assertEqual(message, "Password must contain a number")

    def test_special_first_character(self):
        result, message = self.register("!Abcdef1")
        self.assertTrue(result)

    def test_special_last_character(self):
        result, message = self.register("Abcdef1!")
        self.assertTrue(result)

    def test_special_not_found(self):
        result, message = self.register("Abcdef12")
        self.assertFalse(result)
        self.assertEqual(message, "Password must contain a special character")


if __name__ == "__main__":
    unittest.main()
