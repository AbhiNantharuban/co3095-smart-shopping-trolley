# checkout.py
# CHK-01 - Checkout from trolley
# Written by Hemanth (hdpc1)

import random


def checkout(trolley, shopper_id, stock_levels, weight_check_passed,
             age_verified, payment_successful, budget=None):
    # this function checks everything before the shopper can pay
    # it returns a dictionary saying if it worked or not

    result = {"success": False, "message": "", "warning": None, "transaction": None}

    # check 1 - trolley cant be empty
    if not trolley:
        result["message"] = "Trolley is empty"
        return result

    # check 2 - shopper has to be logged in
    if shopper_id is None or shopper_id == "":
        result["message"] = "Shopper must be logged in"
        return result

    # check 3 - go through each item, check quantity and stock, add up total
    total = 0
    for product_id in trolley:
        item = trolley[product_id]
        qty = item["quantity"]

        if qty <= 0:
            result["message"] = "Invalid quantity for " + product_id
            return result

        stock = stock_levels.get(product_id, 0)
        if stock < qty:
            result["message"] = "Not enough stock for " + product_id
            return result

        total = total + item["price"] * qty

    total = round(total, 2)

    # check 4 - the trolley weight sensor must match
    if not weight_check_passed:
        result["message"] = "Trolley weight check failed"
        return result

    # check 5 - age restricted items need to be verified
    if not age_verified:
        result["message"] = "Age-restricted items have not been verified"
        return result

    # check 6 - warn if they go over their budget (still allowed to pay)
    if budget is not None and total > budget:
        result["warning"] = f"Total £{total:.2f} exceeds your budget of £{budget:.2f}"

    # check 7 - payment has to go through
    if not payment_successful:
        result["message"] = "Payment failed"
        result["warning"] = None
        return result

    # everything ok - take the items out of stock
    for product_id in trolley:
        stock_levels[product_id] = stock_levels[product_id] - trolley[product_id]["quantity"]

    # make a transaction record with a random id
    transaction_id = "TXN-" + str(random.randint(10000000, 99999999))
    result["transaction"] = {
        "transaction_id": transaction_id,
        "shopper_id": shopper_id,
        "items": trolley,
        "total": total,
        "status": "completed",
    }
    result["success"] = True
    result["message"] = "Checkout complete"
    return result