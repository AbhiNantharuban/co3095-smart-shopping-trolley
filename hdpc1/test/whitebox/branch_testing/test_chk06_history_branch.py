# test_chk06_history_branch.py
# CHK-06 - Branch tests for get_transaction_history
# Each test makes one if-statement go True or False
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
        {"transaction_id": "TXN-4", "shopper_id": "S2", "date": "2026-12-05", "total": 9.0,
         "payment_method": "card", "status": "completed"},
    ]


def get_ids(r):
    ids = []
    for t in r["transactions"]:
        ids.append(t["transaction_id"])
    return ids


# validation branches
def test_b1_shopper_none():
    r = get_transaction_history(make_data(), None)
    assert r["message"] == "Shopper must be logged in"


def test_b2_shopper_empty():
    r = get_transaction_history(make_data(), "")
    assert r["message"] == "Shopper must be logged in"


def test_b3_no_transactions_for_shopper():
    r = get_transaction_history(make_data(), "S3")
    assert r["message"] == "You have no transactions yet"


def test_b4_start_after_end():
    r = get_transaction_history(make_data(), "S1", start_date="2026-12-15", end_date="2026-12-01")
    assert r["message"] == "Start date cannot be after end date"


def test_b5_only_start_date_given():
    r = get_transaction_history(make_data(), "S1", start_date="2026-12-05")
    assert get_ids(r) == ["TXN-3", "TXN-2"]


def test_b6_min_negative():
    r = get_transaction_history(make_data(), "S1", min_amount=-1)
    assert r["message"] == "Amount cannot be negative"


def test_b7_max_negative():
    r = get_transaction_history(make_data(), "S1", max_amount=-1)
    assert r["message"] == "Amount cannot be negative"


def test_b8_min_greater_than_max():
    r = get_transaction_history(make_data(), "S1", min_amount=15, max_amount=5)
    assert r["message"] == "Minimum amount cannot be greater than maximum"


def test_b9_bad_status():
    r = get_transaction_history(make_data(), "S1", status="pending")
    assert r["message"] == "Status must be completed, refunded or cancelled"


def test_b10_bad_sort():
    r = get_transaction_history(make_data(), "S1", sort_by="name")
    assert r["message"] == "Sort must be newest, oldest or amount"


def test_b11_bad_limit():
    r = get_transaction_history(make_data(), "S1", limit=-3)
    assert r["message"] == "Limit must be greater than 0"


# filter branches (each one skips something)
def test_b12_start_filter_skips():
    r = get_transaction_history(make_data(), "S1", start_date="2026-12-11")
    assert get_ids(r) == ["TXN-3"]


def test_b13_end_filter_skips():
    r = get_transaction_history(make_data(), "S1", end_date="2026-12-09")
    assert get_ids(r) == ["TXN-1"]


def test_b14_min_filter_skips():
    r = get_transaction_history(make_data(), "S1", min_amount=15)
    assert get_ids(r) == ["TXN-1"]


def test_b15_max_filter_skips():
    r = get_transaction_history(make_data(), "S1", max_amount=6)
    assert get_ids(r) == ["TXN-2"]


def test_b16_payment_filter_skips():
    r = get_transaction_history(make_data(), "S1", payment_method="contactless")
    assert get_ids(r) == ["TXN-3"]


def test_b17_status_filter_skips():
    r = get_transaction_history(make_data(), "S1", status="completed")
    assert get_ids(r) == ["TXN-1"]


# sort branches
def test_b18_sort_newest():
    r = get_transaction_history(make_data(), "S1", sort_by="newest")
    assert get_ids(r) == ["TXN-3", "TXN-2", "TXN-1"]


def test_b19_sort_oldest():
    r = get_transaction_history(make_data(), "S1", sort_by="oldest")
    assert get_ids(r) == ["TXN-1", "TXN-2", "TXN-3"]


def test_b20_sort_amount():
    r = get_transaction_history(make_data(), "S1", sort_by="amount")
    assert get_ids(r) == ["TXN-1", "TXN-3", "TXN-2"]


# limit and message branches
def test_b21_limit_applied():
    r = get_transaction_history(make_data(), "S1", limit=1)
    assert get_ids(r) == ["TXN-3"]


def test_b22_no_matches_message():
    r = get_transaction_history(make_data(), "S1", min_amount=100)
    assert r["message"] == "No transactions match your filters"


def test_b23_found_message():
    r = get_transaction_history(make_data(), "S1")
    assert r["message"] == "Found 3 transactions"