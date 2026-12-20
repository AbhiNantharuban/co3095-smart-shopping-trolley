# CHK-02 - Card payment validation
# Black-box testing - Boundary Value Analysis
# Tool: pytest
# Written by Hemanth (hdpc1)
#
# I tested values on and around each boundary.
# Today is set to month 12, year 26.

from source.checkout.payments import validate_card

GOOD_CARD = "4111111111111111"


def check(card=GOOD_CARD, expiry="12/28", cvv="123", name="Hemanth", amount=10):
    return validate_card(card, expiry, cvv, name, amount, 12, 26)


# --- boundary 1: card number length (must be exactly 16) ---

# BVA1 - 15 digits, just below
def test_card_15_digits():
    r = check(card="411111111111111")
    assert r["message"] == "Card number must be 16 digits"


# BVA2 - 16 digits, on the boundary
def test_card_16_digits():
    r = check(card="4111111111111111")
    assert r["valid"] == True


# BVA3 - 17 digits, just above
def test_card_17_digits():
    r = check(card="41111111111111111")
    assert r["message"] == "Card number must be 16 digits"


# --- boundary 2: expiry month (must be 01 to 12) ---

# BVA4 - month 00, below the lowest
def test_month_00():
    r = check(expiry="00/28")
    assert r["message"] == "Expiry month must be between 01 and 12"


# BVA5 - month 01, lowest valid
def test_month_01():
    r = check(expiry="01/28")
    assert r["valid"] == True


# BVA6 - month 12, highest valid
def test_month_12():
    r = check(expiry="12/28")
    assert r["valid"] == True


# BVA7 - month 13, above the highest
def test_month_13():
    r = check(expiry="13/28")
    assert r["message"] == "Expiry month must be between 01 and 12"


# --- boundary 3: expiry date vs today (12/26) ---

# BVA8 - one month before today -> expired
def test_expiry_last_month():
    r = check(expiry="11/26")
    assert r["message"] == "Card has expired"


# BVA9 - this month -> still valid
def test_expiry_this_month():
    r = check(expiry="12/26")
    assert r["valid"] == True


# BVA10 - next month -> valid
def test_expiry_next_month():
    r = check(expiry="01/27")
    assert r["valid"] == True


# BVA11 - last year -> expired
def test_expiry_last_year():
    r = check(expiry="12/25")
    assert r["message"] == "Card has expired"


# --- boundary 4: cvv length (must be exactly 3) ---

# BVA12 - 2 digits
def test_cvv_2_digits():
    r = check(cvv="12")
    assert r["message"] == "CVV must be 3 digits"


# BVA13 - 3 digits
def test_cvv_3_digits():
    r = check(cvv="123")
    assert r["valid"] == True


# BVA14 - 4 digits
def test_cvv_4_digits():
    r = check(cvv="1234")
    assert r["message"] == "CVV must be 3 digits"


# --- boundary 5: amount (must be more than 0) ---

# BVA15 - just below 0
def test_amount_negative():
    r = check(amount=-0.01)
    assert r["message"] == "Payment amount must be greater than 0"


# BVA16 - exactly 0
def test_amount_zero():
    r = check(amount=0)
    assert r["message"] == "Payment amount must be greater than 0"


# BVA17 - just above 0
def test_amount_one_penny():
    r = check(amount=0.01)
    assert r["valid"] == True