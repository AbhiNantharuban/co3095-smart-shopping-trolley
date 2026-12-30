# test_chk06_history_bva.py
# CHK-06 - Boundary Value Analysis tests for get_transaction_history
# Boundaries: dates (first/last day), amounts (0, exact totals), limit (0, 1, count)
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


# date boundaries
def test_start_on_first_date():
    r = get_transaction_history(make_data(), "S1", start_date="2026-12-01")
    assert "TXN-1" in get_ids(r)


def test_start_one_day_after_first():
    r = get_transaction_history(make_data(), "S1", start_date="2026-12-02")
    assert "TXN-1" not in get_ids(r)


def test_end_on_last_date():
    r = get_transaction_history(make_data(), "S1", end_date="2026-12-15")
    assert "TXN-3" in get_ids(r)


def test_end_one_day_before_last():
    r = get_transaction_history(make_data(), "S1", end_date="2026-12-14")
    assert "TXN-3" not in get_ids(r)


def test_start_equal_end():
    r = get_transaction_history(make_data(), "S1", start_date="2026-12-10", end_date="2026-12-10")
    assert get_ids(r) == ["TXN-2"]


# amount boundaries
def test_min_amount_zero():
    r = get_transaction_history(make_data(), "S1", min_amount=0)
    assert len(r["transactions"]) == 3


def test_min_amount_just_below_zero():
    r = get_transaction_history(make_data(), "S1", min_amount=-0.01)
    assert r["message"] == "Amount cannot be negative"


def test_min_equal_highest_total():
    r = get_transaction_history(make_data(), "S1", min_amount=20.0)
    assert get_ids(r) == ["TXN-1"]


def test_min_just_above_highest_total():
    r = get_transaction_history(make_data(), "S1", min_amount=20.01)
    assert r["message"] == "No transactions match your filters"


def test_max_equal_lowest_total():
    r = get_transaction_history(make_data(), "S1", max_amount=5.5)
    assert get_ids(r) == ["TXN-2"]


def test_min_equal_max():
    r = get_transaction_history(make_data(), "S1", min_amount=12.0, max_amount=12.0)
    assert get_ids(r) == ["TXN-3"]


# limit boundaries (shopper has 3 transactions)
def test_limit_zero():
    r = get_transaction_history(make_data(), "S1", limit=0)
    assert r["message"] == "Limit must be greater than 0"


def test_limit_one():
    r = get_transaction_history(make_data(), "S1", limit=1)
    assert len(r["transactions"]) == 1


def test_limit_equal_count():
    r = get_transaction_history(make_data(), "S1", limit=3)
    assert len(r["transactions"]) == 3


def test_limit_more_than_count():
    r = get_transaction_history(make_data(), "S1", limit=4)
    assert len(r["transactions"]) == 3