# test_chk09_report_bva.py
# CHK-09 - Boundary Value Analysis tests for generate_daily_report
# Boundaries: date (today / tomorrow / yesterday), top 3 products, comparing with previous day
# Written by Hemanth (hdpc1)
from source.checkout.sales_report import generate_daily_report

TODAY = "2027-01-01"


def one_sale(date, total, items):
    return {"transaction_id": "T-" + date, "date": date, "total": total, "status": "completed",
            "payment_method": "card", "items": items}


def make_data():
    return [one_sale("2027-01-01", 26.0, {"P1": {"name": "Milk", "quantity": 1}}),
            one_sale("2026-12-31", 50.0, {"P2": {"name": "Bread", "quantity": 1}})]


# date boundaries
def test_report_date_is_today():
    r = generate_daily_report(make_data(), "2027-01-01", TODAY)
    assert r["message"] == "Report generated"


def test_report_date_is_tomorrow():
    r = generate_daily_report(make_data(), "2027-01-02", TODAY)
    assert r["message"] == "Report date cannot be in the future"


def test_report_date_is_yesterday():
    r = generate_daily_report(make_data(), "2026-12-31", TODAY)
    assert r["report"]["total_sales"] == 50.0


# top products boundary (1, 3 and 4 products)
def test_only_one_product():
    r = generate_daily_report(make_data(), "2027-01-01", TODAY)
    assert r["report"]["top_products"] == ["Milk"]


def test_exactly_three_products():
    items = {"A": {"name": "A", "quantity": 3}, "B": {"name": "B", "quantity": 2},
             "C": {"name": "C", "quantity": 1}}
    r = generate_daily_report([one_sale("2027-01-01", 10.0, items)], "2027-01-01", TODAY)
    assert r["report"]["top_products"] == ["A", "B", "C"]


def test_four_products_only_top_three_shown():
    items = {"A": {"name": "A", "quantity": 5}, "B": {"name": "B", "quantity": 4},
             "C": {"name": "C", "quantity": 3}, "D": {"name": "D", "quantity": 1}}
    r = generate_daily_report([one_sale("2027-01-01", 10.0, items)], "2027-01-01", TODAY)
    assert r["report"]["top_products"] == ["A", "B", "C"]


# comparing with previous day (net revenue is 26.0)
def test_previous_just_below():
    r = generate_daily_report(make_data(), "2027-01-01", TODAY, previous_day_total=25.99)
    assert r["report"]["compared_to_previous"] == "up"


def test_previous_just_above():
    r = generate_daily_report(make_data(), "2027-01-01", TODAY, previous_day_total=26.01)
    assert r["report"]["compared_to_previous"] == "down"


# refund boundary - whole total refunded
def test_refund_equals_total():
    data = [{"transaction_id": "T1", "date": "2027-01-01", "total": 8.0, "status": "refunded",
             "refund_amount": 8.0, "payment_method": "card",
             "items": {"P1": {"name": "Milk", "quantity": 1}}}]
    r = generate_daily_report(data, "2027-01-01", TODAY)
    assert r["report"]["net_revenue"] == 0.0


# one transaction - average is the same as the total
def test_one_transaction_average():
    r = generate_daily_report(make_data(), "2027-01-01", TODAY)
    assert r["report"]["average_value"] == 26.0