# test_chk04_receipt_ep.py
# CHK-04 - Equivalence Partitioning tests for generate_receipt
# Written by Hemanth (hdpc1)
from source.checkout.checkout import generate_receipt


def make_txn():
    return {"transaction_id": "TXN-1", "status": "completed",
            "date": "22/12/2026 14:30",
            "items": {"P1": {"name": "Milk", "price": 1.20, "quantity": 2}},
            "discount": 0.40, "payment_method": "card",
            "card_number": "4111111111111234"}


# valid partitions
def test_valid_full_receipt():
    r = generate_receipt(make_txn())
    assert r["success"] == True
    assert "Milk x2  £2.40" in r["receipt"]
    assert "Total: £2.00" in r["receipt"]


def test_valid_summary_receipt():
    r = generate_receipt(make_txn(), fmt="summary")
    assert r["success"] == True
    assert "Milk x2" not in r["receipt"]


# invalid partitions
def test_no_transaction():
    r = generate_receipt(None)
    assert r["success"] == False
    assert r["message"] == "No transaction given"


def test_unpaid_transaction():
    t = make_txn()
    t["status"] = "pending"
    assert generate_receipt(t)["message"] == "Cannot create receipt for unpaid transaction"


def test_empty_items():
    t = make_txn()
    t["items"] = {}
    assert generate_receipt(t)["message"] == "Cannot create receipt for empty order"


def test_invalid_format():
    r = generate_receipt(make_txn(), fmt="short")
    assert r["message"] == "Receipt format must be full or summary"


def test_missing_transaction_id():
    t = make_txn()
    del t["transaction_id"]
    assert generate_receipt(t)["message"] == "Transaction ID and date are required"


def test_missing_date():
    t = make_txn()
    del t["date"]
    assert generate_receipt(t)["message"] == "Transaction ID and date are required"


def test_invalid_quantity():
    t = make_txn()
    t["items"]["P1"]["quantity"] = 0
    assert generate_receipt(t)["message"] == "Invalid quantity for P1"


def test_negative_discount():
    t = make_txn()
    t["discount"] = -1
    assert generate_receipt(t)["message"] == "Discount cannot be negative"


def test_discount_more_than_subtotal():
    t = make_txn()
    t["discount"] = 5
    assert generate_receipt(t)["message"] == "Discount cannot be more than subtotal"


# payment method partitions
def test_contactless_payment():
    t = make_txn()
    t["payment_method"] = "contactless"
    assert "Paid by contactless **** 1234" in generate_receipt(t)["receipt"]


def test_gift_card_payment():
    t = make_txn()
    t["payment_method"] = "gift card"
    assert "Paid by gift card" in generate_receipt(t)["receipt"]


def test_other_payment():
    t = make_txn()
    t["payment_method"] = "cash"
    assert "Paid by other" in generate_receipt(t)["receipt"]