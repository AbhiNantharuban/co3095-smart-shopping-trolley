# CHK-02 - Card payment validation
# White-box testing - Symbolic Execution
# Tool: pytest
# Written by Hemanth (hdpc1)
#
# Symbols: C = card, E = expiry, M = month, Y = year,
#          V = cvv, N = name, A = amount. Today = 12/26.
# Every check either stops with an error or moves on,
# so there are 11 paths (10 errors + 1 success).
# One test per path, with values picked to make it happen.

from source.checkout.payments import validate_card


def check(card="4111111111111111", expiry="12/28", cvv="123", name="Hemanth", amount=10):
    return validate_card(card, expiry, cvv, name, amount, 12, 26)


# PATH 1: len(C) != 16  ->  picked C = "4111"
def test_path1_wrong_length():
    assert check(card="4111")["message"] == "Card number must be 16 digits"


# PATH 2: len(C) = 16, C not digits  ->  picked C = "411111111111111z"
def test_path2_not_digits():
    assert check(card="411111111111111z")["message"] == "Card number must contain digits only"


# PATH 3: C digits, C[0] not 4 or 5  ->  picked C = "6111111111111111"
def test_path3_wrong_type():
    assert check(card="6111111111111111")["message"] == "Card type not supported"


# PATH 4: card ok, E not MM/YY shape  ->  picked E = "1228"
def test_path4_expiry_shape():
    assert check(expiry="1228")["message"] == "Expiry date must be in MM/YY format"


# PATH 5: E shape ok, M not digits  ->  picked E = "ab/28"
def test_path5_expiry_letters():
    assert check(expiry="ab/28")["message"] == "Expiry date must be in MM/YY format"


# PATH 6: M digits, M not 1-12  ->  picked E = "13/28"
def test_path6_bad_month():
    assert check(expiry="13/28")["message"] == "Expiry month must be between 01 and 12"


# PATH 7: M ok, Y < 26  ->  picked E = "12/25"
def test_path7_expired():
    assert check(expiry="12/25")["message"] == "Card has expired"


# PATH 8: not expired, len(V) != 3  ->  picked V = "12"
def test_path8_bad_cvv():
    assert check(cvv="12")["message"] == "CVV must be 3 digits"


# PATH 9: V ok, N blank  ->  picked N = "   "
def test_path9_no_name():
    assert check(name="   ")["message"] == "Cardholder name is required"


# PATH 10: N ok, A <= 0  ->  picked A = 0
def test_path10_bad_amount():
    assert check(amount=0)["message"] == "Payment amount must be greater than 0"


# PATH 11: A > 0, everything valid
def test_path11_valid():
    r = check()
    assert r["valid"] == True
    assert r["message"] == "Card is valid"