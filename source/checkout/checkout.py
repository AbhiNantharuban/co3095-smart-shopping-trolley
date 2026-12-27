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


# CHK-04 - Itemised receipt generation
# Written by Hemanth (hdpc1)


def generate_receipt(transaction, fmt="full", file_path=None):
    # makes a receipt for a paid transaction
    # transaction is a dictionary like:
    #   {"transaction_id": "TXN-1", "status": "completed", "date": "22/12/2026 14:30",
    #    "items": {"P1": {"name": "Milk", "price": 1.20, "quantity": 2}},
    #    "discount": 0.50, "payment_method": "card", "card_number": "4111111111111111"}
    # fmt can be "full" (shows every item) or "summary" (just the totals)
    # if file_path is given the receipt is also saved to that text file

    result = {"success": False, "message": "", "receipt": None}

    # check 1 - need a transaction
    if transaction is None:
        result["message"] = "No transaction given"
        return result

    # check 2 - only paid transactions get a receipt
    if transaction.get("status") != "completed":
        result["message"] = "Cannot create receipt for unpaid transaction"
        return result

    # check 3 - order cant be empty
    items = transaction.get("items")
    if not items:
        result["message"] = "Cannot create receipt for empty order"
        return result

    # check 4 - only 2 formats allowed
    if fmt != "full" and fmt != "summary":
        result["message"] = "Receipt format must be full or summary"
        return result

    # check 5 - need the transaction id and date
    if not transaction.get("transaction_id") or not transaction.get("date"):
        result["message"] = "Transaction ID and date are required"
        return result

    # go through each item, make a line for it and add up the subtotal
    item_lines = []
    subtotal = 0
    for product_id in items:
        item = items[product_id]
        qty = item["quantity"]
        if qty <= 0:
            result["message"] = "Invalid quantity for " + product_id
            return result
        line_total = item["price"] * qty
        subtotal = subtotal + line_total
        item_lines.append(f"{item['name']} x{qty}  £{line_total:.2f}")
    subtotal = round(subtotal, 2)

    # check the discount
    discount = transaction.get("discount", 0)
    if discount < 0:
        result["message"] = "Discount cannot be negative"
        return result
    if discount > subtotal:
        result["message"] = "Discount cannot be more than subtotal"
        return result

    total = round(subtotal - discount, 2)

    # vat is 20% and is already included in the price
    vat = round(total - total / 1.2, 2)

    # payment method - hide the card number except the last 4 digits
    method = transaction.get("payment_method")
    card_number = transaction.get("card_number")
    if method == "card" or method == "contactless":
        if card_number and len(card_number) >= 4:
            payment_line = "Paid by " + method + " **** " + card_number[-4:]
        else:
            payment_line = "Paid by " + method
    elif method == "gift card":
        payment_line = "Paid by gift card"
    else:
        payment_line = "Paid by other"

    # build the receipt
    lines = ["SMART TROLLEY RECEIPT",
             "Transaction: " + transaction["transaction_id"],
             "Date: " + transaction["date"]]
    if fmt == "full":
        lines = lines + item_lines
    lines.append(f"Subtotal: £{subtotal:.2f}")
    if discount > 0:
        lines.append(f"Discount: -£{discount:.2f}")
    lines.append(f"Total: £{total:.2f}")
    lines.append(f"VAT included (20%): £{vat:.2f}")
    lines.append(payment_line)

    receipt = "\n".join(lines)

    # save it to a text file if asked
    if file_path is not None:
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(receipt)

    result["success"] = True
    result["message"] = "Receipt created"
    result["receipt"] = receipt
    return result