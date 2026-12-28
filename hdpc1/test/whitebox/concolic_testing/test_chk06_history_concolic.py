# test_chk06_history_concolic.py
# CHK-06 - Concolic tests for get_transaction_history
# Start with a concrete valid input, then flip one condition each run
#
# Run | Flipped condition              | Result
# 1   | (start) S1, default newest     | TXN-3, TXN-2, TXN-1
# 2   | sort newest -> oldest          | TXN-1, TXN-2, TXN-3
# 3   | sort oldest -> amount          | TXN-1, TXN-3, TXN-2
# 4   | some match -> no match         | no transactions match
# 5   | limit > 0 -> limit <= 0        | limit must be > 0
# 6   | sort valid -> sort bad         | sort must be valid
# 7   | status valid -> status bad     | status must be valid
# 8   | min <= max -> min > max        | min greater than max
# 9   | amount >= 0 -> amount < 0      | amount cannot be negative
# 10  | start <= end -> start > end    | start after end
# 11  | has transactions -> none       | no transactions yet
# 12  | logged in -> not logged in     | must be logged in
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


def test_run1_concrete_newest():
    r = get_transaction_history(make_data(), "S1")
    assert get_ids(r) == ["TXN-3", "TXN-2", "TXN-1"]


def test_run2_sort_oldest():
    r = get_transaction_history(make_data(), "S1", sort_by="oldest")
    assert get_ids(r) == ["TXN-1", "TXN-2", "TXN-3"]


def test_run3_sort_amount():
    r = get_transaction_history(make_data(), "S1", sort_by="amount")
    assert get_ids(r) == ["TXN-1", "TXN-3", "TXN-2"]


def test_run4_no_match():
    r = get_transaction_history(make_data(), "S1", status="completed", payment_method="gift card")
    assert r["message"] == "No transactions match your filters"


def test_run5_limit_zero():
    r = get_transaction_history(make_data(), "S1", limit=0)
    assert r["message"] == "Limit must be greater than 0"


def test_run6_bad_sort():
    r = get_transaction_history(make_data(), "S1", sort_by="random")
    assert r["message"] == "Sort must be newest, oldest or amount"


def test_run7_bad_status():
    r = get_transaction_history(make_data(), "S1", status="waiting")
    assert r["message"] == "Status must be completed, refunded or cancelled"


def test_run8_min_greater_than_max():
    r = get_transaction_history(make_data(), "S1", min_amount=10, max_amount=9)
    assert r["message"] == "Minimum amount cannot be greater than maximum"


def test_run9_negative_amount():
    r = get_transaction_history(make_data(), "S1", max_amount=-2)
    assert r["message"] == "Amount cannot be negative"


def test_run10_start_after_end():
    r = get_transaction_history(make_data(), "S1", start_date="2026-12-12", end_date="2026-12-11")
    assert r["message"] == "Start date cannot be after end date"


def test_run11_no_transactions():
    r = get_transaction_history(make_data(), "S5")
    assert r["message"] == "You have no transactions yet"


def test_run12_not_logged_in():
    r = get_transaction_history(make_data(), "")
    assert r["message"] == "Shopper must be logged in"