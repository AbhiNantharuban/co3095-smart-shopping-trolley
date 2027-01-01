# test_chk07_cancel_symbolic.py
# CHK-07 - Symbolic execution tests for cancel_payment
# M = minutes since payment
# One test for each path P1 - P11 (see symbolic tree in evidence)
# Written by Hemanth (hdpc1)
from source.checkout.cancellation import cancel_payment


def make_data():
    transactions = {
        "TXN-1": {"shopper_id": "S1", "status": "pending",
                  "items": {"P1": {"quantity": 2}},
                  "total": 10.0, "payment_method": "card"},
        "TXN-2": {"shopper_id": "S1", "status": "pending",
                  "items": {"P1": {"quantity": 1}},
                  "total": 4.0, "payment_method": "gift card", "gift_code": "GC1"},
        "TXN-3": {"shopper_id": "S1", "status": "completed",
                  "items": {"P1": {"quantity": 1}}, "total": 2.0, "payment_method": "card"},
        "TXN-4": {"shopper_id": "S1", "status": "cancelled",
                  "items": {"P1": {"quantity": 1}}, "total": 2.0, "payment_method": "card"},
        "TXN-5": {"shopper_id": "S1", "status": "failed",
                  "items": {"P1": {"quantity": 1}}, "total": 2.0, "payment_method": "card"},
    }
    stock = {"P1": 3}
    gift_cards = {"GC1": {"balance": 5.0}}
    return transactions, stock, gift_cards


def test_p1_txn_missing():
    t, s, g = make_data()
    r = cancel_payment("TXN-9", t, "S1", "Mistake", 2, s, g)
    assert r["message"] == "Transaction not found"


def test_p2_wrong_shopper():
    t, s, g = make_data()
    r = cancel_payment("TXN-1", t, "S2", "Mistake", 2, s, g)
    assert r["message"] == "Only the shopper who made the payment can cancel it"


def test_p3_already_cancelled():
    t, s, g = make_data()
    r = cancel_payment("TXN-4", t, "S1", "Mistake", 2, s, g)
    assert r["message"] == "Payment has already been cancelled"


def test_p4_completed():
    t, s, g = make_data()
    r = cancel_payment("TXN-3", t, "S1", "Mistake", 2, s, g)
    assert r["message"] == "Completed payments cannot be cancelled"


def test_p5_not_pending():
    t, s, g = make_data()
    r = cancel_payment("TXN-5", t, "S1", "Mistake", 2, s, g)
    assert r["message"] == "Only pending payments can be cancelled"


def test_p6_minutes_negative():
    t, s, g = make_data()
    r = cancel_payment("TXN-1", t, "S1", "Mistake", -3, s, g)
    assert r["message"] == "Invalid time"


def test_p7_minutes_over_5():
    t, s, g = make_data()
    r = cancel_payment("TXN-1", t, "S1", "Mistake", 10, s, g)
    assert r["message"] == "Cancellation window of 5 minutes has passed"


def test_p8_no_reason():
    t, s, g = make_data()
    r = cancel_payment("TXN-1", t, "S1", None, 2, s, g)
    assert r["message"] == "A reason for cancellation is required"


def test_p9_gift_card_missing():
    t, s, g = make_data()
    r = cancel_payment("TXN-2", t, "S1", "Mistake", 2, s, None)
    assert r["message"] == "Gift card not found"


def test_p10_gift_card_cancelled():
    t, s, g = make_data()
    r = cancel_payment("TXN-2", t, "S1", "Mistake", 2, s, g)
    assert r["success"] == True
    assert g["GC1"]["balance"] == 9.0


def test_p11_card_cancelled():
    t, s, g = make_data()
    r = cancel_payment("TXN-1", t, "S1", "Mistake", 2, s, g)
    assert r["success"] == True
    assert r["refund_amount"] == 10.0