
import unittest

from ag687.test.whitebox.statement_testing import test_acc03


class TestUpdateSymbolic(test_acc03.TestUpdateStatements):

    def test_confirmation_without_password(self):
        result, message = self.update(
            confirm_password="NewPassword123!"
        )

        self.assertFalse(result)
        self.assertEqual(
            message, "Both new password fields are required"
        )

    def test_same_email_with_password_change(self):
        result, message = self.update(
            new_password="NewPassword123!",
            confirm_password="NewPassword123!"
        )

        self.assertTrue(result)
        self.assertIn(self.email, self.accounts.customers)

        result, message = self.accounts.login_customer(
            self.email, "NewPassword123!"
        )
        self.assertTrue(result)

    def test_new_email_without_password_change(self):
        result, message = self.update(
            new_email="new@example.com"
        )

        self.assertTrue(result)
        self.assertNotIn(self.email, self.accounts.customers)
        self.assertIn("new@example.com", self.accounts.customers)

        result, message = self.accounts.login_customer(
            "new@example.com", self.password
        )
        self.assertTrue(result)


if __name__ == "__main__":
    unittest.main()
