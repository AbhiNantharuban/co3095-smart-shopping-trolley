# test_chk04_receipt_branch.py
# CHK-04 - Branch tests for generate_receipt
# Each test makes one if-statement go True or False
# Written by Hemanth (hdpc1)
from source.checkout.checkout import generate_receipt


def make_txn():
    return {"transaction_id": "TXN-1", "status": "completed",
            "date": "22/12/2026 14:30",
            "items": {"P1": {"name": "Milk", "price": 1.20, "quantity": 2}},
            "discount": 0.40, "payment_method": "card",
            "card_number": "4111111111111234"}


def test_b1_transaction_none():
    assert generate_receipt(None)["message"] == "No transaction given"


def test_b2_status_not_completed():
    t = make_txn()
    t["status"] = "failed"
    assert generate_receipt(t)["success"] == False


def test_b3_no_items():
    t = make_txn()
    t["items"] = {}
    assert generate_receipt(t)["message"] == "Cannot create receipt for empty order"


def test_b4_bad_format():
    assert generate_receipt(make_txn(), fmt="long")["success"] == False


def test_b5_missing_id():
    t = make_txn()
    del t["transaction_id"]
    assert generate_receipt(t)["message"] == "Transaction ID and date are required"


def test_b6_bad_quantity():
    t = make_txn()
    t["items"]["P1"]["quantity"] = -3
    assert generate_receipt(t)["message"] == "Invalid quantity for P1"


def test_b7_negative_discount():
    t = make_txn()
    t["discount"] = -2
    assert generate_receipt(t)["message"] == "Discount cannot be negative"


def test_b8_discount_too_big():
    t = make_txn()
    t["discount"] = 10
    assert generate_receipt(t)["message"] == "Discount cannot be more than subtotal"


def test_b9_discount_shown():
    assert "Discount: -£0.40" in generate_receipt(make_txn())["receipt"]


def test_b10_discount_not_shown():
    t = make_txn()
    t["discount"] = 0
    assert "Discount:" not in generate_receipt(t)["receipt"]


def test_b11_card_with_number():
    assert "Paid by card **** 1234" in generate_receipt(make_txn())["receipt"]


def test_b12_card_short_number():
    t = make_txn()
    t["card_number"] = "12"
    r = generate_receipt(t)
    assert "Paid by card" in r["receipt"]
    assert "****" not in r["receipt"]


def test_b13_contactless():
    t = make_txn()
    t["payment_method"] = "contactless"
    assert "Paid by contactless **** 1234" in generate_receipt(t)["receipt"]


def test_b14_gift_card():
    t = make_txn()
    t["payment_method"] = "gift card"
    assert "Paid by gift card" in generate_receipt(t)["receipt"]


def test_b15_other_method():
    t = make_txn()
    t["payment_method"] = "voucher"
    assert "Paid by other" in generate_receipt(t)["receipt"]


def test_b16_summary_no_item_lines():
    r = generate_receipt(make_txn(), fmt="summary")
    assert r["success"] == True
    assert "Milk" not in r["receipt"]


def test_b17_save_to_file(tmp_path):
    path = tmp_path / "receipt.txt"
    r = generate_receipt(make_txn(), file_path=str(path))
    assert r["message"] == "Receipt created"
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == r["receipt"]


def test_b18_no_file():
    r = generate_receipt(make_txn())
    assert r["success"] == True
    assert r["receipt"].startswith("SMART TROLLEY RECEIPT")