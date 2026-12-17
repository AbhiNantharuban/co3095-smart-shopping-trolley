"""
Checkout module - Smart Shopping Trolley
Author: Hemanth (hdpc1)
"""
import uuid


def _fail(message):
    """Helper: builds a failed checkout result."""
    return {"success": False, "message": message, "warning": None, "transaction": None}


def checkout(trolley, shopper_id, stock_levels, weight_check_passed,
             age_verified, payment_successful, budget=None):
    """
    CHK-01: Checkout from Trolley

    trolley:      dict of items, e.g. {"P001": {"name": "Milk", "price": 1.20, "quantity": 2}}
    shopper_id:   the logged-in shopper's ID (None or "" means not logged in)
    stock_levels: dict of stock, e.g. {"P001": 10}
    weight_check_passed: True if the trolley weight sensor check passed
    age_verified:        True if age-restricted items are verified
    payment_successful:  True if the payment went through
    budget:       optional spending limit in pounds

    Returns a dict: success, message, warning, transaction
    """
    # Rule 1: reject checkout if the trolley is empty
    if not trolley:
        return _fail("Trolley is empty")

    # Rule 2: reject checkout if the shopper is not logged in
    if shopper_id is None or shopper_id == "":
        return _fail("Shopper must be logged in")

    # Rule 3: verify every item is still in stock, and work out the total
    total = 0.0
    for product_id, item in trolley.items():
        quantity = item["quantity"]
        if quantity <= 0:
            return _fail(f"Invalid quantity for {product_id}")
        available = stock_levels.get(product_id, 0)
        if available < quantity:
            return _fail(f"Not enough stock for {product_id}")
        total += item["price"] * quantity
    total = round(total, 2)

    # Rule 4: reject checkout if the trolley weight check has failed
    if not weight_check_passed:
        return _fail("Trolley weight check failed")

    # Rule 5: block checkout if age-restricted items are not verified
    if not age_verified:
        return _fail("Age-restricted items have not been verified")

    # Rule 6: warn the shopper if the total exceeds their budget
    warning = None
    if budget is not None and total > budget:
        warning = f"Total £{total:.2f} exceeds your budget of £{budget:.2f}"

    # Rule 7: reject checkout if the payment fails
    if not payment_successful:
        return _fail("Payment failed")

    # Rule 8: reduce stock levels after a successful payment
    for product_id, item in trolley.items():
        stock_levels[product_id] -= item["quantity"]

    # Rule 9: create a transaction record with a unique ID
    transaction = {
        "transaction_id": "TXN-" + uuid.uuid4().hex[:8].upper(),
        "shopper_id": shopper_id,
        "items": trolley,
        "total": total,
        "status": "completed",
    }
    return {"success": True, "message": "Checkout complete",
            "warning": warning, "transaction": transaction}
