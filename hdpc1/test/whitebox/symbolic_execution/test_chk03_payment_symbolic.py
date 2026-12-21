# CHK-03 - Payment method selection
# White-box testing - Symbolic Execution
# Tool: pytest
# Written by Hemanth (hdpc1)
#
# Symbols: A = amount, M = method, C = card, G = gift cards,
#          K = gift code, E = gift expiry, B = gift balance. Today = 12/26.
# The symbolic tree has 11 paths. One test per path.

from source.checkout.payments import process_payment

GOOD_CARD = {"number": "4111111111111111", "expiry": "12/28", "cvv": "123", "name": "Hemanth"}
EXPIRED_CARD = {"number": "4111111111111111", "expiry": "12/24", "cvv": "123", "name": "Hemanth"}


def gift(balance=50.0, expiry="12/27"):
    return {"GC1": {"balance": balance, "expiry": expiry}}


# PATH 1: A <= 0  ->  picked A = 0
def test_path1_amount_error():
    assert process_payment("card", 0)["message"] == "Payment amount must be greater than 0"


# PATH 2: A > 0, M not supported  ->  picked M = "cash"
def test_path2_bad_method():
    assert process_payment("cash", 10)["message"] == "Payment method not supported"


# PATH 3: M = contactless, A > 100  ->  picked A = 150
def test_path3_contactless_over():
    assert process_payment("contactless", 150)["message"] == "Contactless limit is £100"


# PATH 4: M = contactless, A <= 100  ->  picked A = 50
def test_path4_contactless_ok():
    assert process_payment("contactless", 50)["message"] == "Contactless payment accepted"


# PATH 5: M = card, C is None
def test_path5_no_card():
    assert process_payment("card", 10)["message"] == "Card details are required"


# PATH 6: M = card, C invalid  ->  picked expired card
def test_path6_card_invalid():
    assert process_payment("card", 10, card=EXPIRED_CARD)["message"] == "Card has expired"


# PATH 7: M = card, C valid
def test_path7_card_ok():
    assert process_payment("card", 10, card=GOOD_CARD)["message"] == "Card payment accepted"


# PATH 8: M = gift card, K not in G  ->  picked K = "XX"
def test_path8_gift_not_found():
    r = process_payment("gift card", 10, gift_code="XX", gift_cards=gift())
    assert r["message"] == "Gift card not found"


# PATH 9: K in G, E expired  ->  picked E = "12/25"
def test_path9_gift_expired():
    r = process_payment("gift card", 10, gift_code="GC1", gift_cards=gift(expiry="12/25"))
    assert r["message"] == "Gift card has expired"


# PATH 10: E ok, B < A  ->  picked B = 5, A = 10
def test_path10_not_enough():
    r = process_payment("gift card", 10, gift_code="GC1", gift_cards=gift(balance=5.0))
    assert r["message"] == "Not enough gift card balance"


# PATH 11: E ok, B >= A  ->  picked B = 50, A = 10
def test_path11_gift_ok():
    r = process_payment("gift card", 10, gift_code="GC1", gift_cards=gift())
    assert r["remaining_balance"] == 40.0