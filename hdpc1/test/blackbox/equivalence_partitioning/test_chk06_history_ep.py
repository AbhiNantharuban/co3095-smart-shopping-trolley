# test_chk06_history_ep.py
# CHK-06 - Equivalence Partitioning tests for get_transaction_history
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


# valid partitions
def test_all_transactions_newest_first():
    r = get_transaction_history(make_data(), "S1")
    assert r["success"] == True
    assert get_ids(r) == ["TXN-3", "TXN-2", "TXN-1"]


def test_filter_by_date_range():
    r = get_transaction_history(make_data(), "S1", start_date="2026-12-05", end_date="2026-12-12")
    assert get_ids(r) == ["TXN-2"]


def test_filter_by_amount():
    r = get_transaction_history(make_data(), "S1", min_amount=10, max_amount=15)
    assert get_ids(r) == ["TXN-3"]


def test_filter_by_payment_method():
    r = get_transaction_history(make_data(), "S1", payment_method="card")
    assert get_ids(r) == ["TXN-1"]


def test_filter_by_status():
    r = get_transaction_history(make_data(), "S1", status="refunded")
    assert get_ids(r) == ["TXN-2"]


def test_sort_oldest():
    r = get_transaction_history(make_data(), "S1", sort_by="oldest")
    assert get_ids(r) == ["TXN-1", "TXN-2", "TXN-3"]


def test_sort_amount():
    r = get_transaction_history(make_data(), "S1", sort_by="amount")
    assert get_ids(r) == ["TXN-1", "TXN-3", "TXN-2"]


def test_limit_results():
    r = get_transaction_history(make_data(), "S1", limit=2)
    assert len(r["transactions"]) == 2


def test_no_matching_transactions():
    r = get_transaction_history(make_data(), "S1", payment_method="cash")
    assert r["success"] == True
    assert r["message"] == "No transactions match your filters"


def test_shopper_has_no_transactions():
    r = get_transaction_history(make_data(), "S9")
    assert r["success"] == True
    assert r["message"] == "You have no transactions yet"


# invalid partitions
def test_not_logged_in():
    r = get_transaction_history(make_data(), None)
    assert r["message"] == "Shopper must be logged in"


def test_empty_shopper_id():
    r = get_transaction_history(make_data(), "")
    assert r["message"] == "Shopper must be logged in"


def test_start_after_end():
    r = get_transaction_history(make_data(), "S1", start_date="2026-12-20", end_date="2026-12-01")
    assert r["message"] == "Start date cannot be after end date"


def test_min_greater_than_max():
    r = get_transaction_history(make_data(), "S1", min_amount=20, max_amount=10)
    assert r["message"] == "Minimum amount cannot be greater than maximum"


def test_negative_amount():
    r = get_transaction_history(make_data(), "S1", min_amount=-5)
    assert r["message"] == "Amount cannot be negative"


def test_invalid_status():
    r = get_transaction_history(make_data(), "S1", status="lost")
    assert r["message"] == "Status must be completed, refunded or cancelled"


def test_invalid_sort():
    r = get_transaction_history(make_data(), "S1", sort_by="price")
    assert r["message"] == "Sort must be newest, oldest or amount"


def test_invalid_limit():
    r = get_transaction_history(make_data(), "S1", limit=0)
    assert r["message"] == "Limit must be greater than 0"