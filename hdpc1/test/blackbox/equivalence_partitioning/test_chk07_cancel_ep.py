# test_chk07_cancel_ep.py
# CHK-07 - Equivalence Partitioning tests for cancel_payment
# Written by Hemanth (hdpc1)
from source.checkout.cancellation import cancel_payment


def make_data():
    transactions = {
        "TXN-1": {"shopper_id": "S1", "status": "pending",
                  "items": {"P1": {"quantity": 2}, "P2": {"quantity": 1}},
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
    stock = {"P1": 3, "P2": 0}
    gift_cards = {"GC1": {"balance": 5.0}}
    return transactions, stock, gift_cards


# valid partitions
def test_cancel_card_payment():
    t, s, g = make_data()
    r = cancel_payment("TXN-1", t, "S1", "Wrong item", 2, s, g)
    assert r["success"] == True
    assert r["refund_amount"] == 10.0


def test_cancel_gift_card_payment():
    t, s, g = make_data()
    cancel_payment("TXN-2", t, "S1", "Changed my mind", 2, s, g)
    assert g["GC1"]["balance"] == 9.0


def test_stock_restored():
    t, s, g = make_data()
    cancel_payment("TXN-1", t, "S1", "Wrong item", 2, s, g)
    assert s["P1"] == 5
    assert s["P2"] == 1


def test_reason_recorded():
    t, s, g = make_data()
    cancel_payment("TXN-1", t, "S1", "Wrong item", 2, s, g)
    assert t["TXN-1"]["cancel_reason"] == "Wrong item"


def test_status_becomes_cancelled():
    t, s, g = make_data()
    cancel_payment("TXN-1", t, "S1", "Wrong item", 2, s, g)
    assert t["TXN-1"]["status"] == "cancelled"


# invalid partitions
def test_transaction_not_found():
    t, s, g = make_data()
    r = cancel_payment("TXN-9", t, "S1", "Wrong item", 2, s, g)
    assert r["message"] == "Transaction not found"


def test_wrong_shopper():
    t, s, g = make_data()
    r = cancel_payment("TXN-1", t, "S2", "Wrong item", 2, s, g)
    assert r["message"] == "Only the shopper who made the payment can cancel it"


def test_completed_payment():
    t, s, g = make_data()
    r = cancel_payment("TXN-3", t, "S1", "Wrong item", 2, s, g)
    assert r["message"] == "Completed payments cannot be cancelled"


def test_already_cancelled():
    t, s, g = make_data()
    r = cancel_payment("TXN-4", t, "S1", "Wrong item", 2, s, g)
    assert r["message"] == "Payment has already been cancelled"


def test_other_status():
    t, s, g = make_data()
    r = cancel_payment("TXN-5", t, "S1", "Wrong item", 2, s, g)
    assert r["message"] == "Only pending payments can be cancelled"


def test_after_5_minutes():
    t, s, g = make_data()
    r = cancel_payment("TXN-1", t, "S1", "Wrong item", 10, s, g)
    assert r["message"] == "Cancellation window of 5 minutes has passed"


def test_negative_time():
    t, s, g = make_data()
    r = cancel_payment("TXN-1", t, "S1", "Wrong item", -3, s, g)
    assert r["message"] == "Invalid time"


def test_no_reason():
    t, s, g = make_data()
    r = cancel_payment("TXN-1", t, "S1", None, 2, s, g)
    assert r["message"] == "A reason for cancellation is required"


def test_blank_reason():
    t, s, g = make_data()
    r = cancel_payment("TXN-1", t, "S1", "   ", 2, s, g)
    assert r["message"] == "A reason for cancellation is required"


def test_gift_card_not_found():
    t, s, g = make_data()
    r = cancel_payment("TXN-2", t, "S1", "Wrong item", 2, s, None)
    assert r["message"] == "Gift card not found"