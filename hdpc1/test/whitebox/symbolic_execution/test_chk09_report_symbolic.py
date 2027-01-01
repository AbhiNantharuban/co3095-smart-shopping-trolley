# test_chk09_report_symbolic.py
# CHK-09 - Symbolic execution tests for generate_daily_report
# net = net revenue, prev = previous day total
# One test for each path P1 - P8 (see symbolic tree in evidence)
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
    ]


def test_p1_date_missing():
    r = generate_daily_report(make_data(), None, TODAY)
    assert r["message"] == "Report date is required"


def test_p2_bad_format():
    r = generate_daily_report(make_data(), "01/01/2027", TODAY)
    assert r["message"] == "Report date must be in YYYY-MM-DD format"


def test_p3_future_date():
    r = generate_daily_report(make_data(), "2027-02-01", TODAY)
    assert r["message"] == "Report date cannot be in the future"


def test_p4_no_transactions():
    r = generate_daily_report(make_data(), "2026-12-25", TODAY)
    assert r["message"] == "No transactions for this day"


def test_p5_no_previous_total():
    r = generate_daily_report(make_data(), "2027-01-01", TODAY)
    assert r["report"]["compared_to_previous"] == "no data"


def test_p6_net_up():
    r = generate_daily_report(make_data(), "2027-01-01", TODAY, previous_day_total=20.0)
    assert r["report"]["compared_to_previous"] == "up"


def test_p7_net_down():
    r = generate_daily_report(make_data(), "2027-01-01", TODAY, previous_day_total=30.0)
    assert r["report"]["compared_to_previous"] == "down"


def test_p8_net_same():
    r = generate_daily_report(make_data(), "2027-01-01", TODAY, previous_day_total=26.0)
    assert r["report"]["compared_to_previous"] == "same"