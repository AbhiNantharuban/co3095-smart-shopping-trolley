# test_chk04_receipt_random.py
# CHK-04 - Random tests for generate_receipt
# Fixed seed so the results can be repeated
# Written by Hemanth (hdpc1)
import random
from source.checkout.checkout import generate_receipt

SEED = 3095
RUNS = 500


def random_items(rng):
    items = {}
    for i in range(rng.randint(1, 5)):
        items["P" + str(i)] = {"name": "Item" + str(i),
                               "price": rng.randint(1, 500) / 100,
                               "quantity": rng.randint(1, 10)}
    return items


def get_subtotal(items):
    total = 0
    for pid in items:
        total += items[pid]["price"] * items[pid]["quantity"]
    return total


def test_random_valid_receipts():
    rng = random.Random(SEED)
    for _ in range(RUNS):
        items = random_items(rng)
        subtotal = get_subtotal(items)
        discount = rng.randint(0, int(subtotal * 100)) / 100
        t = {"transaction_id": "TXN-1", "status": "completed", "date": "22/12/2026",
             "items": items, "discount": discount, "payment_method": "card",
             "card_number": "4111111111111234"}
        r = generate_receipt(t)
        assert r["success"] == True
        lines = r["receipt"].split("\n")
        assert lines[0] == "SMART TROLLEY RECEIPT"
        # one line per item
        item_lines = [l for l in lines if " x" in l]
        assert len(item_lines) == len(items)
        # check total is correct (allow 1p rounding)
        total_line = [l for l in lines if l.startswith("Total:")][0]
        shown = float(total_line.replace("Total: £", ""))
        assert abs(shown - (subtotal - discount)) <= 0.01


def test_random_invalid_quantities():
    rng = random.Random(SEED)
    for _ in range(RUNS):
        items = random_items(rng)
        items["P0"]["quantity"] = rng.randint(-10, 0)
        t = {"transaction_id": "TXN-1", "status": "completed", "date": "22/12/2026",
             "items": items, "discount": 0, "payment_method": "cash"}
        r = generate_receipt(t)
        assert r["success"] == False
        assert r["message"].startswith("Invalid quantity for")


def test_random_discount_too_big():
    rng = random.Random(SEED)
    for _ in range(RUNS):
        items = random_items(rng)
        discount = get_subtotal(items) + rng.randint(1, 1000) / 100
        t = {"transaction_id": "TXN-1", "status": "completed", "date": "22/12/2026",
             "items": items, "discount": discount, "payment_method": "cash"}
        r = generate_receipt(t)
        assert r["message"] == "Discount cannot be more than subtotal"