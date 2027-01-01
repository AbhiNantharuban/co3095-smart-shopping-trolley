# sales_report.py
# CHK-09 - Daily sales report
# Written by Hemanth (hdpc1)


def generate_daily_report(transactions, report_date, today, previous_day_total=None):
    # makes a summary of one day of sales for the store manager
    # dates are strings like "2027-01-01"
    # cancelled transactions are not counted as sales

    result = {"success": False, "message": "", "report": None}

    # check 1 - report date must be in the right format
    if report_date is None or report_date == "":
        result["message"] = "Report date is required"
        return result
    parts = report_date.split("-")
    if len(parts) != 3 or not parts[0].isdigit() or not parts[1].isdigit() or not parts[2].isdigit():
        result["message"] = "Report date must be in YYYY-MM-DD format"
        return result

    # check 2 - cant make a report for the future
    if report_date > today:
        result["message"] = "Report date cannot be in the future"
        return result

    # check 3 - get the paid transactions for that day
    day_transactions = []
    for t in transactions:
        if t["date"] == report_date and t["status"] != "cancelled":
            day_transactions.append(t)

    if len(day_transactions) == 0:
        result["success"] = True
        result["message"] = "No transactions for this day"
        return result

    # add everything up
    total_sales = 0
    refunds = 0
    payment_breakdown = {}
    product_counts = {}
    product_names = {}

    for t in day_transactions:
        total_sales += t["total"]

        # refunded ones still count as a sale but the money goes back
        if t["status"] == "refunded":
            refunds += t.get("refund_amount", t["total"])

        # sales for each payment method
        method = t["payment_method"]
        if method in payment_breakdown:
            payment_breakdown[method] += t["total"]
        else:
            payment_breakdown[method] = t["total"]

        # count how many of each product was sold
        for pid in t["items"]:
            qty = t["items"][pid]["quantity"]
            product_counts[pid] = product_counts.get(pid, 0) + qty
            product_names[pid] = t["items"][pid].get("name", pid)

    total_sales = round(total_sales, 2)
    refunds = round(refunds, 2)
    net_revenue = round(total_sales - refunds, 2)
    count = len(day_transactions)
    average = round(total_sales / count, 2)

    for method in payment_breakdown:
        payment_breakdown[method] = round(payment_breakdown[method], 2)

    # top 3 products by quantity sold
    sorted_products = sorted(product_counts.items(), key=lambda p: p[1], reverse=True)
    top_products = []
    for pid, qty in sorted_products[:3]:
        top_products.append(product_names[pid])

    # compare with yesterday
    if previous_day_total is None:
        compared = "no data"
    elif net_revenue > previous_day_total:
        compared = "up"
    elif net_revenue < previous_day_total:
        compared = "down"
    else:
        compared = "same"

    result["success"] = True
    result["message"] = "Report generated"
    result["report"] = {"date": report_date,
                        "total_sales": total_sales,
                        "refunds": refunds,
                        "net_revenue": net_revenue,
                        "transaction_count": count,
                        "average_value": average,
                        "top_products": top_products,
                        "payment_breakdown": payment_breakdown,
                        "compared_to_previous": compared}
    return result