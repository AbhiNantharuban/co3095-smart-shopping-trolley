# test_chk09_report_branch.py
# CHK-09 - Branch tests for generate_daily_report
# Each test makes one if-statement go True or False
# Written by Hemanth (hdpc1)
from source.checkout.sales_report import generate_daily_report

TODAY = "2027-01-01"


def sale(date, total, status, method, items, refund=None):
    t = {"transaction_id": "T", "date": date, "total": total, "status": status,
         "payment_method": method, "items": items}
    if refund is not None:
        t["refund_amount"] = refund
    return t


def milk(qty):
    return {"P1": {"name": "Milk", "quantity": qty}}


# date validation branches
def test_b1_date_none():
    r = generate_daily_report([], None, TODAY)
    assert r["message"] == "Report date is required"


def test_b2_date_empty():
    r = generate_daily_report([], "", TODAY)
    assert r["message"] == "Report date is required"


def test_b3_date_wrong_number_of_parts():
    r = generate_daily_report([], "2027-01", TODAY)
    assert r["message"] == "Report date must be in YYYY-MM-DD format"


def test_b4_year_not_digits():
    r = generate_daily_report([], "abcd-01-01", TODAY)
    assert r["message"] == "Report date must be in YYYY-MM-DD format"


def test_b5_month_not_digits():
    r = generate_daily_report([], "2027-ab-01", TODAY)
    assert r["message"] == "Report date must be in YYYY-MM-DD format"


def test_b6_day_not_digits():
    r = generate_daily_report([], "2027-01-ab", TODAY)
    assert r["message"] == "Report date must be in YYYY-MM-DD format"


def test_b7_future_date():
    r = generate_daily_report([], "2027-03-01", TODAY)
    assert r["message"] == "Report date cannot be in the future"


# filtering branches
def test_b8_other_date_skipped():
    data = [sale("2026-12-30", 10.0, "completed", "card", milk(1))]
    r = generate_daily_report(data, "2027-01-01", TODAY)
    assert r["message"] == "No transactions for this day"


def test_b9_cancelled_skipped():
    data = [sale("2027-01-01", 10.0, "cancelled", "card", milk(1))]
    r = generate_daily_report(data, "2027-01-01", TODAY)
    assert r["message"] == "No transactions for this day"


def test_b10_no_transactions_at_all():
    r = generate_daily_report([], "2027-01-01", TODAY)
    assert r["success"] == True
    assert r["report"] is None


# refund branches
def test_b11_refund_with_amount():
    data = [sale("2027-01-01", 10.0, "refunded", "card", milk(1), refund=3.0)]
    r = generate_daily_report(data, "2027-01-01", TODAY)
    assert r["report"]["refunds"] == 3.0


def test_b12_refund_without_amount():
    data = [sale("2027-01-01", 10.0, "refunded", "card", milk(1))]
    r = generate_daily_report(data, "2027-01-01", TODAY)
    assert r["report"]["refunds"] == 10.0


def test_b13_completed_no_refund():
    data = [sale("2027-01-01", 10.0, "completed", "card", milk(1))]
    r = generate_daily_report(data, "2027-01-01", TODAY)
    assert r["report"]["refunds"] == 0


# payment method and product branches
def test_b14_same_payment_method_added_up():
    data = [sale("2027-01-01", 10.0, "completed", "card", milk(1)),
            sale("2027-01-01", 5.5, "completed", "card", milk(1))]
    r = generate_daily_report(data, "2027-01-01", TODAY)
    assert r["report"]["payment_breakdown"] == {"card": 15.5}


def test_b15_same_product_added_up():
    data = [sale("2027-01-01", 10.0, "completed", "card",
                 {"P1": {"name": "Milk", "quantity": 1}, "P2": {"name": "Bread", "quantity": 2}}),
            sale("2027-01-01", 5.0, "completed", "card", milk(3))]
    r = generate_daily_report(data, "2027-01-01", TODAY)
    assert r["report"]["top_products"] == ["Milk", "Bread"]


def test_b16_product_with_no_name():
    data = [sale("2027-01-01", 10.0, "completed", "card", {"P9": {"quantity": 2}})]
    r = generate_daily_report(data, "2027-01-01", TODAY)
    assert r["report"]["top_products"] == ["P9"]


# compare with previous day branches (net is 10.0)
def test_b17_no_previous():
    data = [sale("2027-01-01", 10.0, "completed", "card", milk(1))]
    r = generate_daily_report(data, "2027-01-01", TODAY)
    assert r["report"]["compared_to_previous"] == "no data"


def test_b18_up():
    data = [sale("2027-01-01", 10.0, "completed", "card", milk(1))]
    r = generate_daily_report(data, "2027-01-01", TODAY, previous_day_total=5.0)
    assert r["report"]["compared_to_previous"] == "up"


def test_b19_down():
    data = [sale("2027-01-01", 10.0, "completed", "card", milk(1))]
    r = generate_daily_report(data, "2027-01-01", TODAY, previous_day_total=15.0)
    assert r["report"]["compared_to_previous"] == "down"


def test_b20_same():
    data = [sale("2027-01-01", 10.0, "completed", "card", milk(1))]
    r = generate_daily_report(data, "2027-01-01", TODAY, previous_day_total=10.0)
    assert r["report"]["compared_to_previous"] == "same"