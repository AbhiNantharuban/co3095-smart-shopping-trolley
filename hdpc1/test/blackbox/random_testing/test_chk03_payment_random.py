# CHK-03 - Payment method selection
# Black-box testing - Random Testing
# Tool: pytest + random module
# Written by Hemanth (hdpc1)
#
# 500 random payments per test with a fixed seed, checking rules
# that must always be true.

import random

from source.checkout.payments import process_payment

SEED = 3095
RUNS = 500
GOOD_CARD = {"number": "4111111111111111", "expiry": "12/28", "cvv": "123", "name": "Hemanth"}
EXPIRED_CARD = {"number": "4111111111111111", "expiry": "12/24", "cvv": "123", "name": "Hemanth"}
ALLOWED = [
    "Payment amount must be greater than 0", "Payment method not supported",
    "Contactless limit is £100", "Contactless payment accepted",
    "Card details are required", "Card has expired", "Card payment accepted",
    "Gift card not found", "Gift card has expired", "Not enough gift card balance",
    "Gift card payment accepted",
]


def random_payment(rng):
    method = rng.choice(["card", "contactless", "gift card", "cash", "paypal", ""])
    amount = round(rng.uniform(-10, 200), 2)
    card = rng.choice([GOOD_CARD, EXPIRED_CARD, None])
    gifts = {"GC1": {"balance": round(rng.uniform(0, 150), 2),
                     "expiry": rng.choice(["12/27", "01/25", "12/26"])}}
    code = rng.choice(["GC1", "NOPE"])
    return method, amount, card, gifts, code


# RT1 - every result has the right shape and a known message
def test_random_results_well_formed():
    rng = random.Random(SEED)
    for i in range(RUNS):
        method, amount, card, gifts, code = random_payment(rng)
        r = process_payment(method, amount, card, code, gifts)
        assert set(r) == {"success", "message", "remaining_balance"}
        assert r["message"] in ALLOWED
        assert r["success"] == r["message"].endswith("accepted")


# RT2 - contactless works only when 0 < amount <= 100
def test_random_contactless_limit():
    rng = random.Random(SEED + 1)
    for i in range(RUNS):
        amount = round(rng.uniform(-10, 200), 2)
        r = process_payment("contactless", amount)
        assert r["success"] == (amount > 0 and amount <= 100)


# RT3 - gift card balance goes down by exactly the amount, or stays the same
def test_random_gift_balance_correct():
    rng = random.Random(SEED + 2)
    for i in range(RUNS):
        before = round(rng.uniform(0, 150), 2)
        amount = round(rng.uniform(0.01, 150), 2)
        gifts = {"GC1": {"balance": before, "expiry": "12/27"}}
        r = process_payment("gift card", amount, gift_code="GC1", gift_cards=gifts)
        if r["success"]:
            assert r["remaining_balance"] == round(before - amount, 2)
            assert r["remaining_balance"] >= 0
        else:
            assert gifts["GC1"]["balance"] == before