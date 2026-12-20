# CHK-02 - Card payment validation
# Black-box testing - Random Testing
# Tool: pytest + random module
# Written by Hemanth (hdpc1)
#
# I make 500 random card inputs. For each one I already know if each
# part is good or bad, so I know what message should come back.
# Fixed seed so the same random tests run every time.
# Today is set to month 12, year 26.

import random

from source.checkout.payments import validate_card

SEED = 3095
RUNS = 500


def digits(rng, n):
    text = ""
    for i in range(n):
        text = text + str(rng.randint(0, 9))
    return text


def random_card(rng):
    # returns (card, error message or None if good)
    choice = rng.randint(1, 5)
    if choice == 1:
        return None, "Card number must be 16 digits"
    if choice == 2:
        length = rng.choice([0, 5, 12, 15, 17, 20])
        return "4" + digits(rng, max(length - 1, 0)), "Card number must be 16 digits"
    if choice == 3:
        return "4" + digits(rng, 14) + "x", "Card number must contain digits only"
    if choice == 4:
        first = rng.choice(["0", "1", "2", "3", "6", "7", "8", "9"])
        return first + digits(rng, 15), "Card type not supported"
    first = rng.choice(["4", "5"])
    return first + digits(rng, 15), None


def random_expiry(rng):
    choice = rng.randint(1, 5)
    if choice == 1:
        return "1228", "Expiry date must be in MM/YY format"
    if choice == 2:
        return rng.choice(["00/28", "13/28", "20/30"]), "Expiry month must be between 01 and 12"
    if choice == 3:
        month = rng.randint(1, 12)
        year = rng.randint(20, 25)
        return f"{month:02d}/{year}", "Card has expired"
    month = rng.randint(1, 12)
    year = rng.randint(27, 35)
    return f"{month:02d}/{year}", None


def random_cvv(rng):
    if rng.randint(1, 4) == 1:
        return rng.choice(["12", "1234", "ab3"]), "CVV must be 3 digits"
    return digits(rng, 3), None


def random_name(rng):
    if rng.randint(1, 4) == 1:
        return rng.choice(["", "   "]), "Cardholder name is required"
    return rng.choice(["Hemanth", "Abhi", "Delix"]), None


def random_amount(rng):
    if rng.randint(1, 4) == 1:
        return rng.choice([0, -1, -25.5]), "Payment amount must be greater than 0"
    return round(rng.uniform(0.01, 500), 2), None


def expected_message(errors):
    # the function checks in this order, so the first error is what we expect
    for e in errors:
        if e is not None:
            return e
    return "Card is valid"


# RT1 - 500 random cards always give the expected message
def test_random_cards_give_correct_message():
    rng = random.Random(SEED)
    for i in range(RUNS):
        card, e1 = random_card(rng)
        expiry, e2 = random_expiry(rng)
        cvv, e3 = random_cvv(rng)
        name, e4 = random_name(rng)
        amount, e5 = random_amount(rng)
        r = validate_card(card, expiry, cvv, name, amount, 12, 26)
        assert r["message"] == expected_message([e1, e2, e3, e4, e5])


# RT2 - "valid" is True only when the message is "Card is valid"
def test_random_valid_flag_matches_message():
    rng = random.Random(SEED + 1)
    for i in range(RUNS):
        card, e1 = random_card(rng)
        expiry, e2 = random_expiry(rng)
        cvv, e3 = random_cvv(rng)
        name, e4 = random_name(rng)
        amount, e5 = random_amount(rng)
        r = validate_card(card, expiry, cvv, name, amount, 12, 26)
        assert r["valid"] == (r["message"] == "Card is valid")


# RT3 - fully good random cards are always accepted
def test_random_good_cards_always_valid():
    rng = random.Random(SEED + 2)
    for i in range(RUNS):
        card = rng.choice(["4", "5"]) + digits(rng, 15)
        expiry = f"{rng.randint(1, 12):02d}/{rng.randint(27, 35)}"
        r = validate_card(card, expiry, digits(rng, 3), "Hemanth", 10, 12, 26)
        assert r["valid"] == True