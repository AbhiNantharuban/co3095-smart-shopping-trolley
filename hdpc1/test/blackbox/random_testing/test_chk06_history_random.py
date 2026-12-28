# test_chk06_history_random.py
# CHK-06 - Random tests for get_transaction_history
# Fixed seed so the results can be repeated
# Written by Hemanth (hdpc1)
import random
from source.checkout.history import get_transaction_history

SEED = 3095
RUNS = 500


def random_transactions(rng):
    data = []
    for i in range(rng.randint(1, 15)):
        data.append({"transaction_id": "TXN-" + str(i),
                     "shopper_id": rng.choice(["S1", "S2"]),
                     "date": "2026-12-" + str(rng.randint(1, 28)).zfill(2),
                     "total": rng.randint(1, 5000) / 100,
                     "payment_method": rng.choice(["card", "contactless", "gift card"]),
                     "status": rng.choice(["completed", "refunded", "cancelled"])})
    return data


def test_random_amount_filters():
    rng = random.Random(SEED)
    for _ in range(RUNS):
        data = random_transactions(rng)
        a = rng.randint(0, 5000) / 100
        b = rng.randint(0, 5000) / 100
        low = min(a, b)
        high = max(a, b)
        r = get_transaction_history(data, "S1", min_amount=low, max_amount=high)
        assert r["success"] == True

        # work out by hand how many should come back
        expected = 0
        for t in data:
            if t["shopper_id"] == "S1" and low <= t["total"] <= high:
                expected += 1
        assert len(r["transactions"]) == expected

        # every result must belong to S1 and be in range, newest first
        dates = []
        for t in r["transactions"]:
            assert t["shopper_id"] == "S1"
            assert low <= t["total"] <= high
            dates.append(t["date"])
        assert dates == sorted(dates, reverse=True)


def test_random_min_greater_than_max():
    rng = random.Random(SEED)
    for _ in range(RUNS):
        data = random_transactions(rng)
        data.append({"transaction_id": "TXN-X", "shopper_id": "S1", "date": "2026-12-01",
                     "total": 1.0, "payment_method": "card", "status": "completed"})
        high = rng.randint(0, 4000) / 100
        low = high + rng.randint(1, 1000) / 100
        r = get_transaction_history(data, "S1", min_amount=low, max_amount=high)
        assert r["message"] == "Minimum amount cannot be greater than maximum"


def test_random_limits():
    rng = random.Random(SEED)
    for _ in range(RUNS):
        data = random_transactions(rng)
        limit = rng.randint(1, 10)
        r = get_transaction_history(data, "S1", limit=limit)
        assert len(r["transactions"]) <= limit