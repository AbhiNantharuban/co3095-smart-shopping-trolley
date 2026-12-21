import re
import hashlib
import secrets
import hmac

class CustomerAccounts:

    def __init__(self):
        self.customers = {}

    def register_customer(self, name, email, phone, password,
                          confirm_password):

        name = name.strip()
        email = email.strip().lower()
        phone = phone.strip()

        # Validation for the customer accounts

        if not name:
            return False, "Customer name is required"

        if not re.fullmatch(r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}", email):
            return False, "Invalid email address"

        if email in self.customers:
            return False, "Email address is already registered"

        if not re.fullmatch(r"07[0-9]{9}", phone):
            return False, "Invalid phone number"

        # Validation for the password reqs
        if len(password) < 8:
            return False, "Password must contain at least 8 characters"

        if not any(char.isupper() for char in password):
            return False, "Password must contain an uppercase letter"

        if not any(char.islower() for char in password):
            return False, "Password must contain a lowercase letter"

        if not any(char.isdigit() for char in password):
            return False, "Password must contain a number"

        if not any(char in "!@#$%^&*()-_+=?" for char in password):
            return False, "Password must contain a special character"

        if password != confirm_password:
            return False, "Passwords do not match"

        # Saving the password in a secure way
        salt = secrets.token_hex(16)

        password_hash = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode(),
            bytes.fromhex(salt),
            600000
        ).hex()

        # Creating customer account
        self.customers[email] = {
            "name": name,
            "email": email,
            "phone": phone,
            "password_hash": password_hash,
            "salt": salt,
            "failed_attempts": 0,
            "locked": False,
            "loyalty_points": 0,
            "membership_tier": "Bronze",
            "total_spending": 0,
            "purchase_count": 0
        }

        return True, "Customer account created successfully"


    def login_customer(self, email, password):

        email = email.strip().lower()

        if not email or not password:
            return False, "Email and password are required"

        if email not in self.customers:
            return False, "Invalid email or password"

        customer = self.customers[email]

        if customer["locked"]:
            return False, "Customer account is locked"

        # Hash the entered pass
        password_hash = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode(),
            bytes.fromhex(customer["salt"]),
            600000
        ).hex()

        if not hmac.compare_digest(
                password_hash, customer["password_hash"]):

            customer["failed_attempts"] += 1

            if customer["failed_attempts"] >= 3:
                customer["locked"] = True
                return False, "Account locked after 3 failed attempts"

            remaining = 3 - customer["failed_attempts"]

            return False, f"Incorrect password. {remaining} attempts remaining"

        # Reset failed attempts after user has logged in successfully
        customer["failed_attempts"] = 0

        return True, "Login successful"
