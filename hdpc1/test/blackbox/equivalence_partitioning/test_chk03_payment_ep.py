# CHK-03 - Payment method selection
# Black-box testing - Equivalence Partitioning
# Tool: pytest
# Written by Hemanth (hdpc1)
#
# One value from each valid and invalid group of inputs.

from source.checkout.payments import process_payment

GOOD_CARD = {"number": "4111111111111111", "expiry": "12/28", "cvv": "123", "name": "Hemanth"}
EXPIRED_CARD = {"number": "4111111111111111", "expiry": "12/24", "cvv": "123", "name": "Hemanth"}


def gifts():
    # fresh gift cards for every test (balance changes when used)
    return {"GC1": {"balance": 50.0, "expiry": "12/27"},
            "OLD": {"balance": 50.0, "expiry": "01/25"}}


# EP1 - valid contactless
def test_contactless_valid():
    assert process_payment("contactless", 20)["message"] == "Contactless payment accepted"


# EP2 - valid card
def test_card_valid():
    assert process_payment("card", 20, card=GOOD_CARD)["message"] == "Card payment accepted"


# EP3 - valid gift card
def test_gift_valid():
    r = process_payment("gift card", 20, gift_code="GC1", gift_cards=gifts())
    assert r["success"] == True


# EP4 - amount not positive
def test_amount_zero():
    assert process_payment("contactless", 0)["message"] == "Payment amount must be greater than 0"


# EP5 - unsupported method
def test_method_unsupported():
    assert process_payment("cash", 20)["message"] == "Payment method not supported"


# EP6 - contactless over the limit
def test_contactless_over_limit():
    assert process_payment("contactless", 150)["message"] == "Contactless limit is £100"


# EP7 - card details missing
def test_card_missing():
    assert process_payment("card", 20)["message"] == "Card details are required"


# EP8 - card fails validation (expired)
def test_card_invalid():
    assert process_payment("card", 20, card=EXPIRED_CARD)["message"] == "Card has expired"


# EP9 - gift code does not exist
def test_gift_not_found():
    r = process_payment("gift card", 20, gift_code="NOPE", gift_cards=gifts())
    assert r["message"] == "Gift card not found"


# EP10 - no gift cards at all
def test_gift_cards_none():
    r = process_payment("gift card", 20, gift_code="GC1", gift_cards=None)
    assert r["message"] == "Gift card not found"


# EP11 - gift card expired
def test_gift_expired():
    r = process_payment("gift card", 20, gift_code="OLD", gift_cards=gifts())
    assert r["message"] == "Gift card has expired"


# EP12 - gift card balance too low
def test_gift_not_enough():
    r = process_payment("gift card", 80, gift_code="GC1", gift_cards=gifts())
    assert r["message"] == "Not enough gift card balance"


# EP13 - gift card balance goes down
def test_gift_balance_reduced():
    r = process_payment("gift card", 20, gift_code="GC1", gift_cards=gifts())
    assert r["remaining_balance"] == 30.0