# test_chk07_cancel_concolic.py
# CHK-07 - Concolic tests for cancel_payment
# Start with a concrete valid input, then flip one condition each run
#
# Run | Flipped condition              | Result
# 1   | (start) card, S1, 2 mins       | cancelled, refund £10
# 2   | card -> gift card              | cancelled, gift balance back
# 3   | gift card found -> missing     | gift card not found
# 4   | reason given -> None           | reason required
# 5   | reason given -> blank          | reason required
# 6   | M <= 5 -> M > 5                | window passed
# 7   | M >= 0 -> M < 0                | invalid time
# 8   | pending -> failed              | only pending can be cancelled
# 9   | pending -> completed           | completed cannot be cancelled
# 10  | pending -> cancelled           | already cancelled
# 11  | same shopper -> other shopper  | only the shopper can cancel
# 12  | TXN exists -> TXN missing      | transaction not found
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
    }
    stock = {"P1": 3}
    gift_cards = {"GC1": {"balance": 5.0}}
    return transactions, stock, gift_cards


def test_run1_concrete_card_cancel():
    t, s, g = make_data()
    r = cancel_payment("TXN-1", t, "S1", "Mistake", 2, s, g)
    assert r["success"] == True
    assert r["refund_amount"] == 10.0


def test_run2_gift_card_cancel():
    t, s, g = make_data()
    cancel_payment("TXN-2", t, "S1", "Mistake", 2, s, g)
    assert g["GC1"]["balance"] == 9.0


def test_run3_gift_card_missing():
    t, s, g = make_data()
    r = cancel_payment("TXN-2", t, "S1", "Mistake", 2, s, {})
    assert r["message"] == "Gift card not found"


def test_run4_reason_none():
    t, s, g = make_data()
    r = cancel_payment("TXN-1", t, "S1", None, 2, s, g)
    assert r["message"] == "A reason for cancellation is required"


def test_run5_reason_blank():
    t, s, g = make_data()
    r = cancel_payment("TXN-1", t, "S1", "  ", 2, s, g)
    assert r["message"] == "A reason for cancellation is required"


def test_run6_minutes_7():
    t, s, g = make_data()
    r = cancel_payment("TXN-1", t, "S1", "Mistake", 7, s, g)
    assert r["message"] == "Cancellation window of 5 minutes has passed"


def test_run7_minutes_negative():
    t, s, g = make_data()
    r = cancel_payment("TXN-1", t, "S1", "Mistake", -1, s, g)
    assert r["message"] == "Invalid time"


def test_run8_status_failed():
    t, s, g = make_data()
    t["TXN-1"]["status"] = "failed"
    r = cancel_payment("TXN-1", t, "S1", "Mistake", 2, s, g)
    assert r["message"] == "Only pending payments can be cancelled"


def test_run9_status_completed():
    t, s, g = make_data()
    t["TXN-1"]["status"] = "completed"
    r = cancel_payment("TXN-1", t, "S1", "Mistake", 2, s, g)
    assert r["message"] == "Completed payments cannot be cancelled"


def test_run10_status_cancelled():
    t, s, g = make_data()
    t["TXN-1"]["status"] = "cancelled"
    r = cancel_payment("TXN-1", t, "S1", "Mistake", 2, s, g)
    assert r["message"] == "Payment has already been cancelled"


def test_run11_other_shopper():
    t, s, g = make_data()
    r = cancel_payment("TXN-1", t, "S3", "Mistake", 2, s, g)
    assert r["message"] == "Only the shopper who made the payment can cancel it"


def test_run12_txn_missing():
    t, s, g = make_data()
    r = cancel_payment("TXN-7", t, "S1", "Mistake", 2, s, g)
    assert r["message"] == "Transaction not found"