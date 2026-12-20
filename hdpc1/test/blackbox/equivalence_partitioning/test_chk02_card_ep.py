# CHK-02 - Card payment validation
# Black-box testing - Equivalence Partitioning
# Tool: pytest
# Written by Hemanth (hdpc1)
#
# I split each input into valid and invalid groups and picked
# one value from each group. Today is set to month 12, year 26.

from source.checkout.payments import validate_card

GOOD_CARD = "4111111111111111"


def check(card=GOOD_CARD, expiry="12/28", cvv="123", name="Hemanth", amount=10):
    return validate_card(card, expiry, cvv, name, amount, 12, 26)


# EP1 - all inputs valid (visa)
def test_valid_visa_card():
    r = check()
    assert r["valid"] == True
    assert r["message"] == "Card is valid"


# EP2 - valid mastercard (starts with 5)
def test_valid_mastercard():
    r = check(card="5111111111111111")
    assert r["valid"] == True


# EP3 - card number missing
def test_card_number_none():
    r = check(card=None)
    assert r["message"] == "Card number must be 16 digits"


# EP4 - card number wrong length
def test_card_number_too_short():
    r = check(card="41111111")
    assert r["message"] == "Card number must be 16 digits"


# EP5 - card number has letters
def test_card_number_has_letters():
    r = check(card="4111abcd11111111")
    assert r["message"] == "Card number must contain digits only"


# EP6 - unsupported card type (starts with 3)
def test_card_type_not_supported():
    r = check(card="3111111111111111")
    assert r["message"] == "Card type not supported"


# EP7 - expiry wrong format (no slash)
def test_expiry_wrong_format():
    r = check(expiry="1228")
    assert r["message"] == "Expiry date must be in MM/YY format"


# EP8 - expiry has letters
def test_expiry_has_letters():
    r = check(expiry="ab/cd")
    assert r["message"] == "Expiry date must be in MM/YY format"


# EP9 - expiry month invalid
def test_expiry_month_invalid():
    r = check(expiry="13/28")
    assert r["message"] == "Expiry month must be between 01 and 12"


# EP10 - card expired (past year)
def test_card_expired():
    r = check(expiry="12/24")
    assert r["message"] == "Card has expired"


# EP11 - cvv wrong
def test_cvv_invalid():
    r = check(cvv="12")
    assert r["message"] == "CVV must be 3 digits"


# EP12 - name empty
def test_name_empty():
    r = check(name="   ")
    assert r["message"] == "Cardholder name is required"


# EP13 - amount not positive
def test_amount_zero():
    r = check(amount=0)
    assert r["message"] == "Payment amount must be greater than 0"