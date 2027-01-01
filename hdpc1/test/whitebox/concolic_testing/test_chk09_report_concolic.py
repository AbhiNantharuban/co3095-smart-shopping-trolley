# test_chk09_report_concolic.py
# CHK-09 - Concolic tests for generate_daily_report
# Start with a concrete valid input, then flip one condition each run
#
# Run | Flipped condition                 | Result
# 1   | (start) 1 Jan, no previous total  | report, "no data"
# 2   | no previous -> previous = 20      | "up"
# 3   | net > prev -> prev = 30           | "down"
# 4   | net < prev -> prev = 26           | "same"
# 5   | has sales -> date with no sales   | no transactions for this day
# 6   | paid -> all cancelled             | no transactions for this day
# 7   | date <= today -> future           | date in the future
# 8   | format ok -> bad format           | wrong format
# 9   | date given -> None                | date required
# 10  | date given -> ""                  | date required
# 11  | refunded -> completed             | refunds = 0
# 12  | refund amount given -> missing    | full total refunded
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


def test_run1_concrete_no_previous():
    r = generate_daily_report(make_data(), "2027-01-01", TODAY)
    assert r["report"]["compared_to_previous"] == "no data"


def test_run2_up():
    r = generate_daily_report(make_data(), "2027-01-01", TODAY, previous_day_total=20.0)
    assert r["report"]["compared_to_previous"] == "up"


def test_run3_down():
    r = generate_daily_report(make_data(), "2027-01-01", TODAY, previous_day_total=30.0)
    assert r["report"]["compared_to_previous"] == "down"


def test_run4_same():
    r = generate_daily_report(make_data(), "2027-01-01", TODAY, previous_day_total=26.0)
    assert r["report"]["compared_to_previous"] == "same"


def test_run5_day_with_no_sales():
    r = generate_daily_report(make_data(), "2026-12-20", TODAY)
    assert r["message"] == "No transactions for this day"


def test_run6_all_cancelled():
    data = make_data()
    for t in data:
        t["status"] = "cancelled"
    r = generate_daily_report(data, "2027-01-01", TODAY)
    assert r["message"] == "No transactions for this day"


def test_run7_future():
    r = generate_daily_report(make_data(), "2027-01-05", TODAY)
    assert r["message"] == "Report date cannot be in the future"


def test_run8_bad_format():
    r = generate_daily_report(make_data(), "2027/01/01", TODAY)
    assert r["message"] == "Report date must be in YYYY-MM-DD format"


def test_run9_date_none():
    r = generate_daily_report(make_data(), None, TODAY)
    assert r["message"] == "Report date is required"


def test_run10_date_empty():
    r = generate_daily_report(make_data(), "", TODAY)
    assert r["message"] == "Report date is required"


def test_run11_refunded_to_completed():
    data = make_data()
    data[1]["status"] = "completed"
    r = generate_daily_report(data, "2027-01-01", TODAY)
    assert r["report"]["refunds"] == 0


def test_run12_refund_amount_missing():
    data = make_data()
    del data[1]["refund_amount"]
    r = generate_daily_report(data, "2027-01-01", TODAY)
    assert r["report"]["refunds"] == 10.0