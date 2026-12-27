# test_chk05_refund_random.py
# CHK-05 - Random tests for process_refund
# Fixed seed so the results can be repeated
# Written by Hemanth (hdpc1)
import random
from source.checkout.transactions import process_refund

SEED = 3095
RUNS = 500


def random_data(rng):
    items = {}
    stock = {}
    for i in range(rng.randint(1, 5)):
        pid = "P" + str(i)
        items[pid] = {"name": "Item" + str(i), "price": rng.randint(1, 500) / 100,
                      "quantity": rng.randint(1, 10), "perishable": False}
        stock[pid] = rng.randint(0, 20)
    transactions = {"TXN-1": {"status": "completed", "items": items}}
    return transactions, stock


def test_random_valid_refunds():
    rng = random.Random(SEED)
    for _ in range(RUNS):
        t, s = random_data(rng)
        items = t["TXN-1"]["items"]
        start_stock = dict(s)
        returns = {}
        expected = 0
        all_returned = True
        for pid in items:
            q = rng.randint(1, items[pid]["quantity"])
            returns[pid] = {"quantity": q}
            expected += items[pid]["price"] * q
            if q < items[pid]["quantity"]:
                all_returned = False
        r = process_refund("TXN-1", t, returns, "Changed my mind", rng.randint(0, 30), s)
        assert r["success"] == True
        assert abs(r["refund_amount"] - expected) <= 0.01
        if all_returned:
            assert r["refund_type"] == "full"
        else:
            assert r["refund_type"] == "partial"
        # stock should go up by the returned amount
        for pid in returns:
            assert s[pid] == start_stock[pid] + returns[pid]["quantity"]


def test_random_late_returns():
    rng = random.Random(SEED)
    for _ in range(RUNS):
        t, s = random_data(rng)
        days = rng.randint(31, 365)
        r = process_refund("TXN-1", t, {"P0": {"quantity": 1}}, "Faulty", days, s)
        assert r["success"] == False
        assert r["message"] == "Return period of 30 days has passed"


def test_random_too_many_returned():
    rng = random.Random(SEED)
    for _ in range(RUNS):
        t, s = random_data(rng)
        bought = t["TXN-1"]["items"]["P0"]["quantity"]
        q = bought + rng.randint(1, 10)
        r = process_refund("TXN-1", t, {"P0": {"quantity": q}}, "Faulty", 5, s)
        assert r["message"] == "Return quantity is more than purchased for P0"