# test_chk04_receipt_bva.py
# CHK-04 - Boundary Value Analysis tests for generate_receipt
# Boundaries: quantity (0/1), discount (0 and subtotal), card number length (4)
# Written by Hemanth (hdpc1)
from source.checkout.checkout import generate_receipt


def make_txn():
    return {"transaction_id": "TXN-1", "status": "completed",
            "date": "22/12/2026 14:30",
            "items": {"P1": {"name": "Milk", "price": 1.20, "quantity": 2}},
            "discount": 0, "payment_method": "card",
            "card_number": "4111111111111234"}


# quantity boundary
def test_quantity_minus_one():
    t = make_txn()
    t["items"]["P1"]["quantity"] = -1
    assert generate_receipt(t)["success"] == False


def test_quantity_zero():
    t = make_txn()
    t["items"]["P1"]["quantity"] = 0
    assert generate_receipt(t)["message"] == "Invalid quantity for P1"


def test_quantity_one():
    t = make_txn()
    t["items"]["P1"]["quantity"] = 1
    r = generate_receipt(t)
    assert r["success"] == True
    assert "Milk x1  £1.20" in r["receipt"]


# discount lower boundary
def test_discount_just_below_zero():
    t = make_txn()
    t["discount"] = -0.01
    assert generate_receipt(t)["message"] == "Discount cannot be negative"


def test_discount_zero():
    r = generate_receipt(make_txn())
    assert r["success"] == True
    assert "Discount:" not in r["receipt"]


def test_discount_just_above_zero():
    t = make_txn()
    t["discount"] = 0.01
    assert "Discount: -£0.01" in generate_receipt(t)["receipt"]


# discount upper boundary (subtotal is 2.40)
def test_discount_equal_to_subtotal():
    t = make_txn()
    t["discount"] = 2.40
    r = generate_receipt(t)
    assert r["success"] == True
    assert "Total: £0.00" in r["receipt"]


def test_discount_just_above_subtotal():
    t = make_txn()
    t["discount"] = 2.41
    assert generate_receipt(t)["message"] == "Discount cannot be more than subtotal"


# card number length boundary
def test_card_number_3_digits():
    t = make_txn()
    t["card_number"] = "123"
    r = generate_receipt(t)
    assert "Paid by card" in r["receipt"]
    assert "****" not in r["receipt"]


def test_card_number_4_digits():
    t = make_txn()
    t["card_number"] = "1234"
    assert "Paid by card **** 1234" in generate_receipt(t)["receipt"]