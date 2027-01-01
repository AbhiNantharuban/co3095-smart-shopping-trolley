# test_chk07_cancel_random.py
# CHK-07 - Random tests for cancel_payment
# Fixed seed so the results can be repeated
# Written by Hemanth (hdpc1)
import random
from source.checkout.cancellation import cancel_payment

SEED = 3095
RUNS = 500


def random_data(rng):
    items = {}
    stock = {}
    for i in range(rng.randint(1, 5)):
        pid = "P" + str(i)
        items[pid] = {"quantity": rng.randint(1, 10)}
        stock[pid] = rng.randint(0, 20)
    total = rng.randint(100, 10000) / 100
    transactions = {"TXN-1": {"shopper_id": "S1", "status": "pending", "items": items,
                              "total": total, "payment_method": "card"}}
    return transactions, stock


def test_random_valid_cancellations():
    rng = random.Random(SEED)
    for _ in range(RUNS):
        t, s = random_data(rng)
        start_stock = dict(s)
        minutes = rng.randint(0, 5)
        r = cancel_payment("TXN-1", t, "S1", "Mistake", minutes, s)
        assert r["success"] == True
        assert r["refund_amount"] == t["TXN-1"]["total"]
        assert t["TXN-1"]["status"] == "cancelled"
        # stock should go back up by the quantity bought
        for pid in t["TXN-1"]["items"]:
            assert s[pid] == start_stock[pid] + t["TXN-1"]["items"][pid]["quantity"]


def test_random_late_cancellations():
    rng = random.Random(SEED)
    for _ in range(RUNS):
        t, s = random_data(rng)
        minutes = rng.randint(6, 120)
        r = cancel_payment("TXN-1", t, "S1", "Mistake", minutes, s)
        assert r["message"] == "Cancellation window of 5 minutes has passed"
        assert t["TXN-1"]["status"] == "pending"


def test_random_wrong_shopper():
    rng = random.Random(SEED)
    for _ in range(RUNS):
        t, s = random_data(rng)
        start_stock = dict(s)
        other = "S" + str(rng.randint(2, 99))
        r = cancel_payment("TXN-1", t, other, "Mistake", 2, s)
        assert r["message"] == "Only the shopper who made the payment can cancel it"
        # nothing should change
        assert s == start_stock