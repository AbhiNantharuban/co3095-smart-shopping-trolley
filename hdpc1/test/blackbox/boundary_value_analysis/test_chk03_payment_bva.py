# CHK-03 - Payment method selection
# Black-box testing - Boundary Value Analysis
# Tool: pytest
# Written by Hemanth (hdpc1)
#
# Values on and around each boundary. Today is 12/26.

from source.checkout.payments import process_payment


def gift(balance=20.0, expiry="12/27"):
    return {"GC1": {"balance": balance, "expiry": expiry}}


# --- boundary 1: amount must be more than 0 ---

def test_amount_just_below_zero():
    assert process_payment("contactless", -0.01)["message"] == "Payment amount must be greater than 0"


def test_amount_zero():
    assert process_payment("contactless", 0)["message"] == "Payment amount must be greater than 0"


def test_amount_one_penny():
    assert process_payment("contactless", 0.01)["success"] == True


# --- boundary 2: contactless limit is 100 ---

def test_contactless_99_99():
    assert process_payment("contactless", 99.99)["success"] == True


def test_contactless_100():
    assert process_payment("contactless", 100)["success"] == True


def test_contactless_100_01():
    assert process_payment("contactless", 100.01)["message"] == "Contactless limit is £100"


# --- boundary 3: gift card balance (balance is 20) ---

def test_gift_amount_just_over_balance():
    r = process_payment("gift card", 20.01, gift_code="GC1", gift_cards=gift())
    assert r["message"] == "Not enough gift card balance"


def test_gift_amount_equal_balance():
    r = process_payment("gift card", 20, gift_code="GC1", gift_cards=gift())
    assert r["remaining_balance"] == 0.0


def test_gift_amount_just_under_balance():
    r = process_payment("gift card", 19.99, gift_code="GC1", gift_cards=gift())
    assert r["remaining_balance"] == 0.01


# --- boundary 4: gift card expiry vs today (12/26) ---

def test_gift_expired_last_month():
    r = process_payment("gift card", 5, gift_code="GC1", gift_cards=gift(expiry="11/26"))
    assert r["message"] == "Gift card has expired"


def test_gift_expires_this_month():
    r = process_payment("gift card", 5, gift_code="GC1", gift_cards=gift(expiry="12/26"))
    assert r["success"] == True


def test_gift_expires_next_month():
    r = process_payment("gift card", 5, gift_code="GC1", gift_cards=gift(expiry="01/27"))
    assert r["success"] == True