# test_chk07_cancel_bva.py
# CHK-07 - Boundary Value Analysis tests for cancel_payment
# Boundaries: minutes (0 and 5), reason length, gift card balance 0, quantity 1
# Written by Hemanth (hdpc1)
from source.checkout.cancellation import cancel_payment


def make_data():
    transactions = {
        "TXN-1": {"shopper_id": "S1", "status": "pending",
                  "items": {"P1": {"quantity": 1}},
                  "total": 10.0, "payment_method": "card"},
        "TXN-2": {"shopper_id": "S1", "status": "pending",
                  "items": {"P1": {"quantity": 1}},
                  "total": 4.0, "payment_method": "gift card", "gift_code": "GC1"},
    }
    stock = {"P1": 3}
    gift_cards = {"GC1": {"balance": 5.0}}
    return transactions, stock, gift_cards


# minutes boundary
def test_minutes_minus_one():
    t, s, g = make_data()
    r = cancel_payment("TXN-1", t, "S1", "Wrong item", -1, s, g)
    assert r["message"] == "Invalid time"


def test_minutes_zero():
    t, s, g = make_data()
    r = cancel_payment("TXN-1", t, "S1", "Wrong item", 0, s, g)
    assert r["success"] == True


def test_minutes_one():
    t, s, g = make_data()
    r = cancel_payment("TXN-1", t, "S1", "Wrong item", 1, s, g)
    assert r["success"] == True


def test_minutes_four():
    t, s, g = make_data()
    r = cancel_payment("TXN-1", t, "S1", "Wrong item", 4, s, g)
    assert r["success"] == True


def test_minutes_five():
    t, s, g = make_data()
    r = cancel_payment("TXN-1", t, "S1", "Wrong item", 5, s, g)
    assert r["success"] == True


def test_minutes_six():
    t, s, g = make_data()
    r = cancel_payment("TXN-1", t, "S1", "Wrong item", 6, s, g)
    assert r["message"] == "Cancellation window of 5 minutes has passed"


# reason boundary
def test_reason_one_character():
    t, s, g = make_data()
    r = cancel_payment("TXN-1", t, "S1", "x", 2, s, g)
    assert r["success"] == True


def test_reason_only_space():
    t, s, g = make_data()
    r = cancel_payment("TXN-1", t, "S1", " ", 2, s, g)
    assert r["message"] == "A reason for cancellation is required"


# gift card balance boundary
def test_gift_card_balance_zero():
    t, s, g = make_data()
    g["GC1"]["balance"] = 0
    cancel_payment("TXN-2", t, "S1", "Wrong item", 2, s, g)
    assert g["GC1"]["balance"] == 4.0


# stock boundary (quantity 1 and stock 0)
def test_stock_zero_goes_to_one():
    t, s, g = make_data()
    s["P1"] = 0
    cancel_payment("TXN-1", t, "S1", "Wrong item", 2, s, g)
    assert s["P1"] == 1