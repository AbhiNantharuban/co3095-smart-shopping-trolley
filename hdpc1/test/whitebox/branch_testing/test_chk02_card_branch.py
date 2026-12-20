# CHK-02 - Card payment validation
# White-box testing - Branch Testing (every decision True and False)
# Tool: pytest + coverage.py (--branch)
# Written by Hemanth (hdpc1)
#
# Decisions in validate_card():
#  D1  card is None or len != 16
#  D2  not card.isdigit()
#  D3  card[0] != "4" and card[0] != "5"
#  D4  expiry is None or len != 5 or expiry[2] != "/"
#  D5  month not digits or year not digits
#  D6  month < 1 or month > 12
#  D7  year < current year or (same year and month < current month)
#  D8  cvv is None or len != 3 or not digits
#  D9  name is None or name is blank
#  D10 amount <= 0
# Today is set to month 12, year 26.

from source.checkout.payments import validate_card

GOOD_CARD = "4111111111111111"


def check(card=GOOD_CARD, expiry="12/28", cvv="123", name="Hemanth", amount=10):
    return validate_card(card, expiry, cvv, name, amount, 12, 26)


# D1 True - card is None
def test_d1_card_none():
    assert check(card=None)["message"] == "Card number must be 16 digits"


# D1 True - card wrong length
def test_d1_card_wrong_length():
    assert check(card="4111")["message"] == "Card number must be 16 digits"


# D2 True - card has letters
def test_d2_card_letters():
    assert check(card="411111111111111z")["message"] == "Card number must contain digits only"


# D3 True - card starts with 6
def test_d3_card_type_wrong():
    assert check(card="6111111111111111")["message"] == "Card type not supported"


# D3 False (second part) - card starts with 5
def test_d3_false_mastercard():
    assert check(card="5111111111111111")["valid"] == True


# D4 True - expiry is None
def test_d4_expiry_none():
    assert check(expiry=None)["message"] == "Expiry date must be in MM/YY format"


# D4 True - expiry wrong length
def test_d4_expiry_wrong_length():
    assert check(expiry="1228")["message"] == "Expiry date must be in MM/YY format"


# D4 True - expiry has no slash in the middle
def test_d4_expiry_no_slash():
    assert check(expiry="12-28")["message"] == "Expiry date must be in MM/YY format"


# D5 True - month is not digits
def test_d5_month_letters():
    assert check(expiry="ab/28")["message"] == "Expiry date must be in MM/YY format"


# D5 True - year is not digits
def test_d5_year_letters():
    assert check(expiry="12/ab")["message"] == "Expiry date must be in MM/YY format"


# D6 True - month too low
def test_d6_month_too_low():
    assert check(expiry="00/28")["message"] == "Expiry month must be between 01 and 12"


# D6 True - month too high
def test_d6_month_too_high():
    assert check(expiry="13/28")["message"] == "Expiry month must be between 01 and 12"


# D7 True - year before current year
def test_d7_year_past():
    assert check(expiry="12/25")["message"] == "Card has expired"


# D7 True - same year, earlier month
def test_d7_same_year_earlier_month():
    assert check(expiry="11/26")["message"] == "Card has expired"


# D7 False - same year, same month
def test_d7_false_same_month():
    assert check(expiry="12/26")["valid"] == True


# D8 True - cvv is None
def test_d8_cvv_none():
    assert check(cvv=None)["message"] == "CVV must be 3 digits"


# D8 True - cvv wrong length
def test_d8_cvv_wrong_length():
    assert check(cvv="12")["message"] == "CVV must be 3 digits"


# D8 True - cvv has a letter
def test_d8_cvv_letter():
    assert check(cvv="12a")["message"] == "CVV must be 3 digits"


# D9 True - name is None
def test_d9_name_none():
    assert check(name=None)["message"] == "Cardholder name is required"


# D9 True - name is only spaces
def test_d9_name_blank():
    assert check(name="   ")["message"] == "Cardholder name is required"


# D10 True - amount is 0
def test_d10_amount_zero():
    assert check(amount=0)["message"] == "Payment amount must be greater than 0"


# All decisions False - happy path
def test_all_false_valid_card():
    r = check()
    assert r["valid"] == True
    assert r["message"] == "Card is valid"