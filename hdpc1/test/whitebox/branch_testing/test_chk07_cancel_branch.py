# test_chk07_cancel_branch.py
# CHK-07 - Branch tests for cancel_payment
# Each test makes one if-statement go True or False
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
    }
    stock = {"P1": 3, "P2": 0}
    gift_cards = {"GC1": {"balance": 5.0}}
    return transactions, stock, gift_cards


def test_b1_transaction_missing():
    t, s, g = make_data()
    r = cancel_payment("TXN-0", t, "S1", "Mistake", 2, s, g)
    assert r["message"] == "Transaction not found"


def test_b2_wrong_shopper():
    t, s, g = make_data()
    r = cancel_payment("TXN-1", t, "S7", "Mistake", 2, s, g)
    assert r["message"] == "Only the shopper who made the payment can cancel it"


def test_b3_status_cancelled():
    t, s, g = make_data()
    t["TXN-1"]["status"] = "cancelled"
    r = cancel_payment("TXN-1", t, "S1", "Mistake", 2, s, g)
    assert r["message"] == "Payment has already been cancelled"


def test_b4_status_completed():
    t, s, g = make_data()
    t["TXN-1"]["status"] = "completed"
    r = cancel_payment("TXN-1", t, "S1", "Mistake", 2, s, g)
    assert r["message"] == "Completed payments cannot be cancelled"


def test_b5_status_other():
    t, s, g = make_data()
    t["TXN-1"]["status"] = "refunded"
    r = cancel_payment("TXN-1", t, "S1", "Mistake", 2, s, g)
    assert r["message"] == "Only pending payments can be cancelled"


def test_b6_status_pending():
    t, s, g = make_data()
    r = cancel_payment("TXN-1", t, "S1", "Mistake", 2, s, g)
    assert r["success"] == True


def test_b7_minutes_negative():
    t, s, g = make_data()
    r = cancel_payment("TXN-1", t, "S1", "Mistake", -5, s, g)
    assert r["message"] == "Invalid time"


def test_b8_minutes_over_5():
    t, s, g = make_data()
    r = cancel_payment("TXN-1", t, "S1", "Mistake", 30, s, g)
    assert r["message"] == "Cancellation window of 5 minutes has passed"


def test_b9_reason_none():
    t, s, g = make_data()
    r = cancel_payment("TXN-1", t, "S1", None, 2, s, g)
    assert r["message"] == "A reason for cancellation is required"


def test_b10_reason_blank():
    t, s, g = make_data()
    r = cancel_payment("TXN-1", t, "S1", "", 2, s, g)
    assert r["message"] == "A reason for cancellation is required"


def test_b11_gift_cards_none():
    t, s, g = make_data()
    r = cancel_payment("TXN-2", t, "S1", "Mistake", 2, s, None)
    assert r["message"] == "Gift card not found"


def test_b12_gift_code_not_in_list():
    t, s, g = make_data()
    r = cancel_payment("TXN-2", t, "S1", "Mistake", 2, s, {"GC9": {"balance": 1.0}})
    assert r["message"] == "Gift card not found"


def test_b13_gift_card_balance_returned():
    t, s, g = make_data()
    cancel_payment("TXN-2", t, "S1", "Mistake", 2, s, g)
    assert g["GC1"]["balance"] == 9.0


def test_b14_card_payment_gift_cards_untouched():
    t, s, g = make_data()
    cancel_payment("TXN-1", t, "S1", "Mistake", 2, s, g)
    assert g["GC1"]["balance"] == 5.0


def test_b15_item_not_in_stock_list():
    t, s, g = make_data()
    s = {}
    cancel_payment("TXN-1", t, "S1", "Mistake", 2, s, g)
    assert s["P1"] == 2
    assert s["P2"] == 1


def test_b16_stock_restored_for_all_items():
    t, s, g = make_data()
    cancel_payment("TXN-1", t, "S1", "Mistake", 2, s, g)
    assert s == {"P1": 5, "P2": 1}


def test_b17_gift_balance_rounded():
    t, s, g = make_data()
    t["TXN-2"]["total"] = 0.1
    g["GC1"]["balance"] = 0.2
    cancel_payment("TXN-2", t, "S1", "Mistake", 2, s, g)
    assert g["GC1"]["balance"] == 0.3


def test_b18_message_and_refund():
    t, s, g = make_data()
    r = cancel_payment("TXN-1", t, "S1", "Mistake", 2, s, g)
    assert r["message"] == "Payment cancelled"
    assert r["refund_amount"] == 10.0