# cancellation.py
# CHK-07 - Payment cancellation
# Written by Hemanth (hdpc1)


def cancel_payment(transaction_id, transactions, shopper_id, reason,
                   minutes_since_payment, stock_levels, gift_cards=None):
    # lets a shopper cancel a pending payment so they are not charged
    # gift_cards looks like {"GC1": {"balance": 5.0}}

    result = {"success": False, "message": "", "refund_amount": 0}

    # check 1 - transaction has to exist
    if transaction_id not in transactions:
        result["message"] = "Transaction not found"
        return result

    transaction = transactions[transaction_id]

    # check 2 - only the shopper who paid can cancel
    if transaction["shopper_id"] != shopper_id:
        result["message"] = "Only the shopper who made the payment can cancel it"
        return result

    # check 3 - status has to be pending
    status = transaction["status"]
    if status == "cancelled":
        result["message"] = "Payment has already been cancelled"
        return result
    if status == "completed":
        result["message"] = "Completed payments cannot be cancelled"
        return result
    if status != "pending":
        result["message"] = "Only pending payments can be cancelled"
        return result

    # check 4 - must be within 5 minutes
    if minutes_since_payment < 0:
        result["message"] = "Invalid time"
        return result
    if minutes_since_payment > 5:
        result["message"] = "Cancellation window of 5 minutes has passed"
        return result

    # check 5 - shopper must give a reason
    if reason is None or reason.strip() == "":
        result["message"] = "A reason for cancellation is required"
        return result

    # check 6 - if paid by gift card, the card must exist so we can give money back
    total = transaction["total"]
    if transaction["payment_method"] == "gift card":
        code = transaction.get("gift_code")
        if gift_cards is None or code not in gift_cards:
            result["message"] = "Gift card not found"
            return result

    # everything is fine - put the stock back
    for pid in transaction["items"]:
        qty = transaction["items"][pid]["quantity"]
        stock_levels[pid] = stock_levels.get(pid, 0) + qty

    # give the gift card balance back
    if transaction["payment_method"] == "gift card":
        code = transaction["gift_code"]
        gift_cards[code]["balance"] = round(gift_cards[code]["balance"] + total, 2)

    # mark it as cancelled and save the reason
    transaction["status"] = "cancelled"
    transaction["cancel_reason"] = reason

    result["success"] = True
    result["message"] = "Payment cancelled"
    result["refund_amount"] = total
    return result