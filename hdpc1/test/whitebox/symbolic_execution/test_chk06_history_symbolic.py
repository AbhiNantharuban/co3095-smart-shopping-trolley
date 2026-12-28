# test_chk06_history_symbolic.py
# CHK-06 - Symbolic execution tests for get_transaction_history
# One test for each path P1 - P12 (see symbolic tree in evidence)
# Written by Hemanth (hdpc1)
from source.checkout.history import get_transaction_history


def make_data():
    return [
        {"transaction_id": "TXN-1", "shopper_id": "S1", "date": "2026-12-01", "total": 20.0,
         "payment_method": "card", "status": "completed"},
        {"transaction_id": "TXN-2", "shopper_id": "S1", "date": "2026-12-10", "total": 5.5,
         "payment_method": "gift card", "status": "refunded"},
        {"transaction_id": "TXN-3", "shopper_id": "S1", "date": "2026-12-15", "total": 12.0,
         "payment_method": "contactless", "status": "cancelled"},
    ]


def get_ids(r):
    ids = []
    for t in r["transactions"]:
        ids.append(t["transaction_id"])
    return ids


def test_p1_no_shopper():
    r = get_transaction_history(make_data(), None)
    assert r["message"] == "Shopper must be logged in"


def test_p2_no_transactions():
    r = get_transaction_history(make_data(), "S9")
    assert r["message"] == "You have no transactions yet"


def test_p3_start_after_end():
    r = get_transaction_history(make_data(), "S1", start_date="2026-12-20", end_date="2026-12-01")
    assert r["message"] == "Start date cannot be after end date"


def test_p4_negative_amount():
    r = get_transaction_history(make_data(), "S1", min_amount=-5)
    assert r["message"] == "Amount cannot be negative"


def test_p5_min_greater_than_max():
    r = get_transaction_history(make_data(), "S1", min_amount=20, max_amount=10)
    assert r["message"] == "Minimum amount cannot be greater than maximum"


def test_p6_bad_status():
    r = get_transaction_history(make_data(), "S1", status="lost")
    assert r["message"] == "Status must be completed, refunded or cancelled"


def test_p7_bad_sort():
    r = get_transaction_history(make_data(), "S1", sort_by="price")
    assert r["message"] == "Sort must be newest, oldest or amount"


def test_p8_bad_limit():
    r = get_transaction_history(make_data(), "S1", limit=0)
    assert r["message"] == "Limit must be greater than 0"


def test_p9_no_match():
    r = get_transaction_history(make_data(), "S1", payment_method="cash")
    assert r["message"] == "No transactions match your filters"


def test_p10_sort_newest():
    r = get_transaction_history(make_data(), "S1")
    assert get_ids(r) == ["TXN-3", "TXN-2", "TXN-1"]


def test_p11_sort_oldest():
    r = get_transaction_history(make_data(), "S1", sort_by="oldest")
    assert get_ids(r) == ["TXN-1", "TXN-2", "TXN-3"]


def test_p12_sort_amount():
    r = get_transaction_history(make_data(), "S1", sort_by="amount")
    assert get_ids(r) == ["TXN-1", "TXN-3", "TXN-2"]