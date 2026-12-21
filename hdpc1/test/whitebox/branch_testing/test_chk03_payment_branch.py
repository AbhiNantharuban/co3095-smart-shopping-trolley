# CHK-03 - Payment method selection
# White-box testing - Branch Testing (every decision True and False)
# Tool: pytest + coverage.py (--branch)
# Written by Hemanth (hdpc1)
#
# Decisions in process_payment():
#  D1  amount <= 0
#  D2  method not card and not contactless and not gift card
#  D3  method == contactless
#  D4  amount > 100
#  D5  method == card
#  D6  card is None
#  D7  card not valid
#  D8  gift_cards is None or code not in gift_cards
#  D9  year < current year or (same year and month < current month)
#  D10 balance < amount

from source.checkout.payments import process_payment

GOOD_CARD = {"number": "4111111111111111", "expiry": "12/28", "cvv": "123", "name": "Hemanth"}
BAD_CARD = {"number": "4111", "expiry": "12/28", "cvv": "123", "name": "Hemanth"}


def gift(balance=50.0, expiry="12/27"):
    return {"GC1": {"balance": balance, "expiry": expiry}}


def test_d1_true_amount_zero():
    assert process_payment("card", 0)["message"] == "Payment amount must be greater than 0"


def test_d2_true_bad_method():
    assert process_payment("cash", 10)["message"] == "Payment method not supported"


def test_d3_true_d4_false_contactless_ok():
    assert process_payment("contactless", 50)["message"] == "Contactless payment accepted"


def test_d4_true_contactless_over():
    assert process_payment("contactless", 150)["message"] == "Contactless limit is £100"


def test_d5_true_d6_true_no_card():
    assert process_payment("card", 10)["message"] == "Card details are required"


def test_d6_false_d7_true_bad_card():
    assert process_payment("card", 10, card=BAD_CARD)["message"] == "Card number must be 16 digits"


def test_d7_false_good_card():
    assert process_payment("card", 10, card=GOOD_CARD)["message"] == "Card payment accepted"


def test_d8_true_gift_cards_none():
    r = process_payment("gift card", 10, gift_code="GC1", gift_cards=None)
    assert r["message"] == "Gift card not found"


def test_d8_true_code_missing():
    r = process_payment("gift card", 10, gift_code="XX", gift_cards=gift())
    assert r["message"] == "Gift card not found"


def test_d9_true_year_past():
    r = process_payment("gift card", 10, gift_code="GC1", gift_cards=gift(expiry="12/25"))
    assert r["message"] == "Gift card has expired"


def test_d9_true_same_year_earlier_month():
    r = process_payment("gift card", 10, gift_code="GC1", gift_cards=gift(expiry="11/26"))
    assert r["message"] == "Gift card has expired"


def test_d9_false_same_month():
    r = process_payment("gift card", 10, gift_code="GC1", gift_cards=gift(expiry="12/26"))
    assert r["success"] == True


def test_d10_true_not_enough():
    r = process_payment("gift card", 60, gift_code="GC1", gift_cards=gift())
    assert r["message"] == "Not enough gift card balance"


def test_all_false_gift_success():
    r = process_payment("gift card", 10, gift_code="GC1", gift_cards=gift())
    assert r["message"] == "Gift card payment accepted"
    assert r["remaining_balance"] == 40.0