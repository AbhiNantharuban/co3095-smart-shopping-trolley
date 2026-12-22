# test_chk04_receipt_concolic.py
# CHK-04 - Concolic tests for generate_receipt
# Start with a concrete valid input, then flip one condition each run
#
# Run | Flipped condition          | Result
# 1   | (start) valid card receipt | success, **** 1234
# 2   | file_path None -> given    | file saved
# 3   | M card -> gift_card        | Paid by gift card
# 4   | D > 0 -> D == 0            | no discount line
# 5   | D <= SUB -> D > SUB        | discount too big
# 6   | D >= 0 -> D < 0            | discount negative
# 7   | Q > 0 -> Q <= 0            | invalid quantity
# 8   | ID ok -> ID missing        | id/date required
# 9   | F ok -> F bad              | bad format
# 10  | I not empty -> I empty     | empty order
# 11  | S completed -> S pending   | unpaid
# 12  | T not None -> T None       | no transaction
# Written by Hemanth (hdpc1)
from source.checkout.checkout import generate_receipt


def make_txn():
    return {"transaction_id": "TXN-1", "status": "completed",
            "date": "22/12/2026 14:30",
            "items": {"P1": {"name": "Milk", "price": 1.20, "quantity": 2}},
            "discount": 0.40, "payment_method": "card",
            "card_number": "4111111111111234"}


def test_run1_concrete_valid():
    r = generate_receipt(make_txn())
    assert r["success"] == True
    assert "Paid by card **** 1234" in r["receipt"]


def test_run2_save_file(tmp_path):
    path = tmp_path / "r.txt"
    generate_receipt(make_txn(), file_path=str(path))
    assert path.exists()


def test_run3_gift_card():
    t = make_txn()
    t["payment_method"] = "gift card"
    assert "Paid by gift card" in generate_receipt(t)["receipt"]


def test_run4_no_discount():
    t = make_txn()
    t["discount"] = 0
    assert "Discount:" not in generate_receipt(t)["receipt"]


def test_run5_discount_too_big():
    t = make_txn()
    t["discount"] = 2.50
    assert generate_receipt(t)["message"] == "Discount cannot be more than subtotal"


def test_run6_discount_negative():
    t = make_txn()
    t["discount"] = -0.40
    assert generate_receipt(t)["message"] == "Discount cannot be negative"


def test_run7_quantity_zero():
    t = make_txn()
    t["items"]["P1"]["quantity"] = 0
    assert generate_receipt(t)["message"] == "Invalid quantity for P1"


def test_run8_missing_id():
    t = make_txn()
    del t["transaction_id"]
    assert generate_receipt(t)["message"] == "Transaction ID and date are required"


def test_run9_bad_format():
    assert generate_receipt(make_txn(), fmt="mini")["message"] == "Receipt format must be full or summary"


def test_run10_empty_items():
    t = make_txn()
    t["items"] = {}
    assert generate_receipt(t)["message"] == "Cannot create receipt for empty order"


def test_run11_unpaid():
    t = make_txn()
    t["status"] = "pending"
    assert generate_receipt(t)["message"] == "Cannot create receipt for unpaid transaction"


def test_run12_none():
    assert generate_receipt(None)["message"] == "No transaction given"