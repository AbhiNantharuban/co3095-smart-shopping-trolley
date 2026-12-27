# transactions.py
# CHK-05 - Returns and refunds
# Written by Hemanth (hdpc1)


def process_refund(transaction_id, transactions, return_items, reason,
                   days_since_purchase, stock_levels):
    # lets a shopper return items from a paid transaction and get money back
    # return_items looks like {"P1": {"quantity": 1, "damaged": False}}

    result = {"success": False, "message": "", "refund_amount": 0, "refund_type": None}

    # check 1 - transaction has to exist
    if transaction_id not in transactions:
        result["message"] = "Transaction not found"
        return result

    transaction = transactions[transaction_id]

    # check 2 - days must make sense and be within 30 days
    if days_since_purchase < 0:
        result["message"] = "Invalid number of days"
        return result
    if days_since_purchase > 30:
        result["message"] = "Return period of 30 days has passed"
        return result

    # check 3 - shopper must give a reason
    if reason is None or reason.strip() == "":
        result["message"] = "A reason for the return is required"
        return result

    # check 4 - must return at least one item
    if not return_items:
        result["message"] = "No items selected for return"
        return result

    bought_items = transaction["items"]
    refunded = transaction.get("refunded", {})

    # check 5 - check every item first before changing anything
    refund_total = 0
    for pid in return_items:
        qty = return_items[pid]["quantity"]
        damaged = return_items[pid].get("damaged", False)

        if pid not in bought_items:
            result["message"] = "Item " + pid + " was not part of this transaction"
            return result

        if qty <= 0:
            result["message"] = "Invalid return quantity for " + pid
            return result

        bought_qty = bought_items[pid]["quantity"]
        already = refunded.get(pid, 0)

        if already >= bought_qty:
            result["message"] = "Item " + pid + " has already been refunded"
            return result

        if qty + already > bought_qty:
            result["message"] = "Return quantity is more than purchased for " + pid
            return result

        if bought_items[pid].get("perishable", False) and not damaged:
            result["message"] = "Perishable item " + pid + " can only be returned if damaged"
            return result

        refund_total += bought_items[pid]["price"] * qty

    # everything is fine - now update refunded amounts and put stock back
    for pid in return_items:
        qty = return_items[pid]["quantity"]
        refunded[pid] = refunded.get(pid, 0) + qty
        stock_levels[pid] = stock_levels.get(pid, 0) + qty
    transaction["refunded"] = refunded

    # work out if it is a full or partial refund
    full_refund = True
    for pid in bought_items:
        if refunded.get(pid, 0) < bought_items[pid]["quantity"]:
            full_refund = False

    if full_refund:
        result["refund_type"] = "full"
        transaction["status"] = "refunded"
    else:
        result["refund_type"] = "partial"
        transaction["status"] = "partially refunded"

    refund_total = round(refund_total, 2)
    result["success"] = True
    result["refund_amount"] = refund_total
    result["message"] = f"Refund of £{refund_total:.2f} processed"
    return result