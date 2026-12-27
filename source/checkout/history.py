# history.py
# CHK-06 - Transaction history
# Written by Hemanth (hdpc1)


def get_transaction_history(transactions, shopper_id, start_date=None, end_date=None,
                            min_amount=None, max_amount=None, payment_method=None,
                            status=None, sort_by="newest", limit=None):
    # shows a shopper their past transactions with filters
    # dates are strings like "2026-12-01" so they can be compared easily

    result = {"success": False, "message": "", "transactions": []}

    # check 1 - shopper must be logged in
    if shopper_id is None or shopper_id == "":
        result["message"] = "Shopper must be logged in"
        return result

    # check 2 - find this shopper's transactions
    my_transactions = []
    for t in transactions:
        if t["shopper_id"] == shopper_id:
            my_transactions.append(t)

    if len(my_transactions) == 0:
        result["success"] = True
        result["message"] = "You have no transactions yet"
        return result

    # check 3 - date range must make sense
    if start_date is not None and end_date is not None and start_date > end_date:
        result["message"] = "Start date cannot be after end date"
        return result

    # check 4 - amounts must make sense
    if (min_amount is not None and min_amount < 0) or (max_amount is not None and max_amount < 0):
        result["message"] = "Amount cannot be negative"
        return result
    if min_amount is not None and max_amount is not None and min_amount > max_amount:
        result["message"] = "Minimum amount cannot be greater than maximum"
        return result

    # check 5 - status, sort and limit must be valid
    if status is not None and status not in ["completed", "refunded", "cancelled"]:
        result["message"] = "Status must be completed, refunded or cancelled"
        return result
    if sort_by not in ["newest", "oldest", "amount"]:
        result["message"] = "Sort must be newest, oldest or amount"
        return result
    if limit is not None and limit <= 0:
        result["message"] = "Limit must be greater than 0"
        return result

    # go through and keep only the ones that match the filters
    filtered = []
    for t in my_transactions:
        if start_date is not None and t["date"] < start_date:
            continue
        if end_date is not None and t["date"] > end_date:
            continue
        if min_amount is not None and t["total"] < min_amount:
            continue
        if max_amount is not None and t["total"] > max_amount:
            continue
        if payment_method is not None and t["payment_method"] != payment_method:
            continue
        if status is not None and t["status"] != status:
            continue
        filtered.append(t)

    # sort them
    if sort_by == "newest":
        filtered = sorted(filtered, key=lambda t: t["date"], reverse=True)
    elif sort_by == "oldest":
        filtered = sorted(filtered, key=lambda t: t["date"])
    else:
        filtered = sorted(filtered, key=lambda t: t["total"], reverse=True)

    # only show the first few if a limit is given
    if limit is not None:
        filtered = filtered[:limit]

    result["success"] = True
    result["transactions"] = filtered
    if len(filtered) == 0:
        result["message"] = "No transactions match your filters"
    else:
        result["message"] = "Found " + str(len(filtered)) + " transactions"
    return result