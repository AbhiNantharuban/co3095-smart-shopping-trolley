# loyalty.py
# ACC-04 - Loyalty Points Calculation
# ACC-05 - Loyalty Points Redemption
# ACC-06 - Membership Tier Updates
# ACC-07 - Loyalty Balance and Points Expiry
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

    POINT_VALUE = Decimal("0.01")
    MINIMUM_REDEMPTION = 100
    MAXIMUM_REDEMPTION = Decimal("0.50")
    EXPIRY_WARNING_DAYS = 30

    TIER_REQUIREMENTS = {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20)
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

        # Review their membership after every completed purchase
        self.update_membership_tier(email)

        return True, points


    # ACC-05 - Loyalty points redemption
    def redeem_points(self, email: str, requested_points: int,
                      basket_value: float, checkout_successful: bool):

        email = email.strip().lower()

        if email not in self.accounts.customers:
            return False, "Customer account not found"

        customer = self.accounts.customers[email]

        if type(requested_points) is not int:
            return False, "Invalid number of points"

        if requested_points <= 0:
            return False, "Invalid number of points"

        if requested_points > customer["loyalty_points"]:
            return False, "Insufficient loyalty points"

        batches = customer.get("point_batches", [])

        # unexpired points can be redeemed only
        valid_batches = []

        for batch in batches:
            if batch["expiry_date"] > date.today():
                valid_batches.append(batch)

        available_points = sum(
            batch["points"] for batch in valid_batches
        )

        if requested_points > available_points:
            return False, "Insufficient unexpired loyalty points"

        if requested_points < self.MINIMUM_REDEMPTION:
            return False, "Minimum redemption is 100 points"

        if type(basket_value) not in (int, float):
            return False, "Invalid basket value"

        if not isfinite(basket_value) or basket_value <= 0:
            return False, "Invalid basket value"

        basket = Decimal(str(basket_value))

        discount = requested_points * self.POINT_VALUE

        if discount > basket:
            return False, "Discount exceeds basket value"

        maximum_discount = basket * self.MAXIMUM_REDEMPTION

        if discount > maximum_discount:
            return False, "Maximum redemption limit exceeded"

        if checkout_successful is not True:
            return False, "Checkout has not been completed"

        # points earliest expiry date should be redeemed first
        valid_batches.sort(
            key=lambda batch: batch["expiry_date"]
        )

        remaining_points = requested_points

        for batch in valid_batches:

            if remaining_points == 0:
                break

            deducted = min(
                batch["points"], remaining_points
            )

            batch["points"] -= deducted
            remaining_points -= deducted

        customer["loyalty_points"] -= requested_points

        customer["point_batches"] = [
            batch for batch in batches
            if batch["points"] > 0
        ]

        return True, float(discount)


    # ACC-06 - Membership tier updates
    def update_membership_tier(self, email: str):

        email = email.strip().lower()

        if email not in self.accounts.customers:
            return False, "Customer account not found"

        customer = self.accounts.customers[email]

        current_tier = customer.get("membership_tier")

        if current_tier not in self.TIER_REQUIREMENTS:
            return False, "Invalid membership tier"

        spending = customer.get("total_spending")
        purchases = customer.get("purchase_count")

        if type(spending) not in (int, float):
            return False, "Invalid recorded spending"

        if not isfinite(spending) or spending < 0:
            return False, "Invalid recorded spending"

        if type(purchases) is not int:
            return False, "Invalid purchase count"

        if purchases < 0:
            return False, "Invalid purchase count"

        highest_tier = "Bronze"

        # Identify the highest membership tier they are approved for
        for tier, requirements in self.TIER_REQUIREMENTS.items():

            minimum_spending, minimum_purchases = requirements

            if (spending >= minimum_spending
                    and purchases >= minimum_purchases):

                highest_tier = tier

        # Prevent downgrades
        if (self.EARNING_RATES[highest_tier]
                > self.EARNING_RATES[current_tier]):

            customer["membership_tier"] = highest_tier

        return True, customer["membership_tier"]

    # ACC-07 - Loyalty balance and points expiry
    def get_loyalty_balance(self, email: str):

        if not isinstance(email, str):
            return False, "Invalid customer email"

        email = email.strip().lower()

        if email not in self.accounts.customers:
            return False, "Customer account not found"

        customer = self.accounts.customers[email]

        batches = customer.get("point_batches", [])

        if not isinstance(batches, list):
            return False, "Invalid loyalty points records"

        today = date.today()

        warning_date = today + timedelta(
            days=self.EXPIRY_WARNING_DAYS
        )

        available_points = 0
        expired_points = 0
        expiring_points = 0

        for batch in batches:

            if not isinstance(batch, dict):
                return False, "Invalid loyalty points record"

            points = batch.get("points")
            expiry_date = batch.get("expiry_date")

            if type(points) is not int:
                return False, "Invalid recorded points"

            if points < 0:
                return False, "Invalid recorded points"

            if type(expiry_date) is not date:
                return False, "Invalid expiry date"

            # Expired points cannot be used
            if expiry_date <= today:
                expired_points += points

            else:
                available_points += points

                if expiry_date <= warning_date:
                    expiring_points += points

        warning = None

        if expiring_points > 0:
            warning = (
                f"{expiring_points} loyalty points are due "
                f"to expire within {self.EXPIRY_WARNING_DAYS} days"
            )

        return True, {
            "available_points": available_points,
            "expired_points": expired_points,
            "expiring_points": expiring_points,
            "warning": warning
        }
