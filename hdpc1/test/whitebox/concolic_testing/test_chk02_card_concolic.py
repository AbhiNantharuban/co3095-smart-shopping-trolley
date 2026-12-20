# CHK-02 - Card payment validation
# White-box testing - Concolic Testing (concrete + symbolic)
# Tool: pytest
# Written by Hemanth (hdpc1)
#
# How I did it:
#  1. start with one real valid card and run it
#  2. flip the LAST condition on that path and pick a new input
#  3. keep going backwards until every path has been found
# Today is set to 12/26.

from source.checkout.payments import validate_card

GOOD = {"card": "4111111111111111", "expiry": "12/28", "cvv": "123",
        "name": "Hemanth", "amount": 10}

# each run: (what I changed from the good card, expected message)
RUNS = [
    ({}, "Card is valid"),                                                   # run 1 - start
    ({"amount": 0}, "Payment amount must be greater than 0"),                # run 2 - flipped A
    ({"name": "   "}, "Cardholder name is required"),                        # run 3 - flipped N
    ({"cvv": "12"}, "CVV must be 3 digits"),                                 # run 4 - flipped V
    ({"expiry": "12/25"}, "Card has expired"),                               # run 5 - flipped Y
    ({"expiry": "13/28"}, "Expiry month must be between 01 and 12"),         # run 6 - flipped M range
    ({"expiry": "ab/28"}, "Expiry date must be in MM/YY format"),            # run 7 - flipped M digits
    ({"expiry": "1228"}, "Expiry date must be in MM/YY format"),             # run 8 - flipped E shape
    ({"card": "6111111111111111"}, "Card type not supported"),               # run 9 - flipped C[0]
    ({"card": "411111111111111z"}, "Card number must contain digits only"),  # run 10 - flipped C digits
    ({"card": "4111"}, "Card number must be 16 digits"),                     # run 11 - flipped C length
]


def run_one(i):
    changes, expected = RUNS[i]
    inputs = dict(GOOD)
    inputs.update(changes)
    r = validate_card(inputs["card"], inputs["expiry"], inputs["cvv"],
                      inputs["name"], inputs["amount"], 12, 26)
    assert r["message"] == expected
    return r


def test_run1_start():
    assert run_one(0)["valid"] == True


def test_run2_flip_amount():
    run_one(1)


def test_run3_flip_name():
    run_one(2)


def test_run4_flip_cvv():
    run_one(3)


def test_run5_flip_year():
    run_one(4)


def test_run6_flip_month_range():
    run_one(5)


def test_run7_flip_month_digits():
    run_one(6)


def test_run8_flip_expiry_shape():
    run_one(7)


def test_run9_flip_card_type():
    run_one(8)


def test_run10_flip_card_digits():
    run_one(9)


def test_run11_flip_card_length():
    run_one(10)


# checks we reached every different outcome
# (paths 4 and 5 give the same message, so 11 paths = 10 different messages)
def test_all_outcomes_found():
    messages = []
    for i in range(len(RUNS)):
        messages.append(run_one(i)["message"])
    assert len(RUNS) == 11
    assert len(set(messages)) == 10