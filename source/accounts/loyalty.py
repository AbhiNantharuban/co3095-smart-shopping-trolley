# loyalty.py
# ACC-04 - Loyalty Points Calculation
# Ahmed Gaffar (ag687)


from datetime import date, timedelta
from decimal import Decimal, ROUND_DOWN
from math import isfinite

from source.accounts.customers import CustomerAccounts


class LoyaltyAccounts:

    EARNING_RATES = {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4
    }

    def __init__(self, accounts: CustomerAccounts):

        if not isinstance(accounts, CustomerAccounts):
            raise TypeError("A CustomerAccounts object is required")

        self.accounts = accounts

        if not hasattr(accounts, "awarded_transactions"):
            accounts.awarded_transactions = set()

        self.awarded_transactions = accounts.awarded_transactions

    # Loyalty points calculation
    def award_points(self, email: str, transaction: dict):

        email = email.strip().lower()

        if email not in self.accounts.customers:
            return False, "Customer account not found"

        if not isinstance(transaction, dict):
            return False, "Invalid transaction"

        if transaction.get("status") != "completed":
            return False, "Transaction has not been completed"

        if transaction.get("shopper_id") != email:
            return False, "Transaction does not belong to customer"

        transaction_id = transaction.get("transaction_id")

        if not isinstance(transaction_id, str) or not transaction_id.strip():
            return False, "Invalid transaction ID"

        if transaction_id in self.awarded_transactions:
            return False, "Points already awarded for transaction"

        amount = transaction.get("total")

        if type(amount) not in (int, float):
            return False, "Invalid transaction amount"

        if not isfinite(amount) or amount <= 0:
            return False, "Invalid transaction amount"

        customer = self.accounts.customers[email]

        tier = customer["membership_tier"]

        if tier not in self.EARNING_RATES:
            return False, "Invalid membership tier"

        rate = self.EARNING_RATES[tier]

        eligible_amount = Decimal(str(amount))

        points = int(
            (eligible_amount * rate).to_integral_value(
                rounding=ROUND_DOWN
            )
        )

        # Record points and their expiry date
        if "point_batches" not in customer:
            customer["point_batches"] = []

        if points > 0:
            customer["point_batches"].append({
                "points": points,
                "expiry_date": date.today() + timedelta(days=365),
                "transaction_id": transaction_id
            })

        # Update loyalty info
        customer["loyalty_points"] += points

        customer["total_spending"] = float(
            Decimal(str(customer["total_spending"]))
            + eligible_amount
        )

        customer["purchase_count"] += 1

        self.awarded_transactions.add(transaction_id)

        return True, points
