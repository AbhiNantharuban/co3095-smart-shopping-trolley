# test_chk09_report_ep.py
# CHK-09 - Equivalence Partitioning tests for generate_daily_report
# Written by Hemanth (hdpc1)
from source.checkout.sales_report import generate_daily_report

TODAY = "2027-01-01"


def make_data():
    return [
        {"transaction_id": "T1", "date": "2027-01-01", "total": 20.0, "status": "completed",
         "payment_method": "card",
         "items": {"P1": {"name": "Milk", "quantity": 3}, "P2": {"name": "Bread", "quantity": 1}}},
        {"transaction_id": "T2", "date": "2027-01-01", "total": 10.0, "status": "refunded",
         "refund_amount": 4.0, "payment_method": "gift card",
         "items": {"P1": {"name": "Milk", "quantity": 1}, "P3": {"name": "Eggs", "quantity": 2}}},
        {"transaction_id": "T3", "date": "2027-01-01", "total": 15.0, "status": "cancelled",
         "payment_method": "card",
         "items": {"P4": {"name": "Cheese", "quantity": 5}}},
        {"transaction_id": "T4", "date": "2026-12-31", "total": 50.0, "status": "completed",
         "payment_method": "card",
         "items": {"P4": {"name": "Cheese", "quantity": 1}}},
    ]


# valid partitions
def test_report_generated():
    r = generate_daily_report(make_data(), "2027-01-01", TODAY)
    assert r["success"] == True
    assert r["message"] == "Report generated"


def test_total_sales():
    r = generate_daily_report(make_data(), "2027-01-01", TODAY)
    assert r["report"]["total_sales"] == 30.0


def test_net_revenue_after_refunds():
    r = generate_daily_report(make_data(), "2027-01-01", TODAY)
    assert r["report"]["refunds"] == 4.0
    assert r["report"]["net_revenue"] == 26.0


def test_transaction_count_ignores_cancelled():
    r = generate_daily_report(make_data(), "2027-01-01", TODAY)
    assert r["report"]["transaction_count"] == 2


def test_average_value():
    r = generate_daily_report(make_data(), "2027-01-01", TODAY)
    assert r["report"]["average_value"] == 15.0


def test_top_products():
    r = generate_daily_report(make_data(), "2027-01-01", TODAY)
    assert r["report"]["top_products"] == ["Milk", "Eggs", "Bread"]


def test_payment_breakdown():
    r = generate_daily_report(make_data(), "2027-01-01", TODAY)
    assert r["report"]["payment_breakdown"] == {"card": 20.0, "gift card": 10.0}


def test_compared_up():
    r = generate_daily_report(make_data(), "2027-01-01", TODAY, previous_day_total=20.0)
    assert r["report"]["compared_to_previous"] == "up"


def test_compared_down():
    r = generate_daily_report(make_data(), "2027-01-01", TODAY, previous_day_total=30.0)
    assert r["report"]["compared_to_previous"] == "down"


def test_compared_same():
    r = generate_daily_report(make_data(), "2027-01-01", TODAY, previous_day_total=26.0)
    assert r["report"]["compared_to_previous"] == "same"


def test_no_previous_day():
    r = generate_daily_report(make_data(), "2027-01-01", TODAY)
    assert r["report"]["compared_to_previous"] == "no data"


def test_refund_with_no_amount_refunds_full_total():
    data = [{"transaction_id": "T1", "date": "2027-01-01", "total": 10.0, "status": "refunded",
             "payment_method": "card", "items": {"P1": {"name": "Milk", "quantity": 1}}}]
    r = generate_daily_report(data, "2027-01-01", TODAY)
    assert r["report"]["refunds"] == 10.0
    assert r["report"]["net_revenue"] == 0.0


# invalid partitions
def test_no_transactions_for_day():
    r = generate_daily_report(make_data(), "2026-12-25", TODAY)
    assert r["success"] == True
    assert r["message"] == "No transactions for this day"


def test_future_date():
    r = generate_daily_report(make_data(), "2027-02-01", TODAY)
    assert r["message"] == "Report date cannot be in the future"


def test_wrong_date_format():
    r = generate_daily_report(make_data(), "01/01/2027", TODAY)
    assert r["message"] == "Report date must be in YYYY-MM-DD format"


def test_date_missing():
    r = generate_daily_report(make_data(), None, TODAY)
    assert r["message"] == "Report date is required"