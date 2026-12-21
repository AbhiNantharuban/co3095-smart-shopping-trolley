# CHK-03 - Payment method selection
# White-box testing - Concolic Testing (concrete + symbolic)
# Tool: pytest
# Written by Hemanth (hdpc1)
#
# Start with a real gift card payment that works, then keep flipping
# the last condition on the path and picking a new input, until all
# 11 paths are found.

from source.checkout.payments import process_payment

GOOD_CARD = {"number": "4111111111111111", "expiry": "12/28", "cvv": "123", "name": "Hemanth"}
EXPIRED_CARD = {"number": "4111111111111111", "expiry": "12/24", "cvv": "123", "name": "Hemanth"}


def gift(balance=50.0, expiry="12/27"):
    return {"GC1": {"balance": balance, "expiry": expiry}}


# each run: (method, amount, card, gift code, gift cards, expected message)
def runs():
    return [
        ("gift card", 10, None, "GC1", gift(), "Gift card payment accepted"),                 # run 1 - start
        ("gift card", 10, None, "GC1", gift(balance=5.0), "Not enough gift card balance"),    # run 2 - flipped B >= A
        ("gift card", 10, None, "GC1", gift(expiry="12/25"), "Gift card has expired"),        # run 3 - flipped E
        ("gift card", 10, None, "XX", gift(), "Gift card not found"),                         # run 4 - flipped K
        ("card", 10, GOOD_CARD, None, None, "Card payment accepted"),                         # run 5 - flipped M to card
        ("card", 10, EXPIRED_CARD, None, None, "Card has expired"),                           # run 6 - flipped C valid
        ("card", 10, None, None, None, "Card details are required"),                          # run 7 - flipped C to None
        ("contactless", 50, None, None, None, "Contactless payment accepted"),                # run 8 - flipped M to contactless
        ("contactless", 150, None, None, None, "Contactless limit is £100"),                  # run 9 - flipped A > 100
        ("cash", 10, None, None, None, "Payment method not supported"),                       # run 10 - flipped M supported
        ("card", 0, None, None, None, "Payment amount must be greater than 0"),               # run 11 - flipped A > 0
    ]


def run_one(i):
    method, amount, card, code, gifts, expected = runs()[i]
    r = process_payment(method, amount, card, code, gifts)
    assert r["message"] == expected
    return r


def test_run1_start():
    assert run_one(0)["remaining_balance"] == 40.0


def test_run2_flip_balance():
    run_one(1)


def test_run3_flip_expiry():
    run_one(2)


def test_run4_flip_code():
    run_one(3)


def test_run5_flip_to_card():
    run_one(4)


def test_run6_flip_card_valid():
    run_one(5)


def test_run7_flip_card_none():
    run_one(6)


def test_run8_flip_to_contactless():
    run_one(7)


def test_run9_flip_limit():
    run_one(8)


def test_run10_flip_method():
    run_one(9)


def test_run11_flip_amount():
    run_one(10)


# every run found a different path (11 different messages)
def test_all_paths_different():
    messages = []
    for i in range(11):
        messages.append(run_one(i)["message"])
    assert len(set(messages)) == 11