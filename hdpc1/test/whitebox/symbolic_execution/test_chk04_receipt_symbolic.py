# test_chk04_receipt_symbolic.py
# CHK-04 - Symbolic execution tests for generate_receipt
# Symbols: T=transaction, S=status, I=items, F=fmt, ID=id/date,
#          Q=quantity, D=discount, SUB=subtotal, M=method, L=len(card_number)
#
# Tree:
# T == None ............................................ P1 fail
# T != None
#   S != "completed" ................................... P2 fail
#   S == "completed"
#     I empty .......................................... P3 fail
#     I not empty
#       F not in {full, summary} ....................... P4 fail
#       F ok
#         ID missing ................................... P5 fail
#         ID ok
#           Q <= 0 ..................................... P6 fail
#           Q > 0
#             D < 0 .................................... P7 fail
#             D > SUB .................................. P8 fail
#             0 <= D <= SUB
#               M in {card, contactless} and L >= 4 .... P9  "**** last4"
#               M in {card, contactless} and L < 4 ..... P10 "Paid by card"
#               M == gift card ......................... P11 "gift card"
#               M other ................................ P12 "other"
# Written by Hemanth (hdpc1)
from source.checkout.checkout import generate_receipt


def make_txn():
    return {"transaction_id": "TXN-1", "status": "completed",
            "date": "22/12/2026 14:30",
            "items": {"P1": {"name": "Milk", "price": 1.20, "quantity": 2}},
            "discount": 0.40, "payment_method": "card",
            "card_number": "4111111111111234"}


def test_p1_t_none():
    assert generate_receipt(None)["message"] == "No transaction given"


def test_p2_status_not_completed():
    t = make_txn()
    t["status"] = "pending"
    assert generate_receipt(t)["message"] == "Cannot create receipt for unpaid transaction"


def test_p3_items_empty():
    t = make_txn()
    t["items"] = {}
    assert generate_receipt(t)["message"] == "Cannot create receipt for empty order"


def test_p4_bad_format():
    assert generate_receipt(make_txn(), fmt="x")["message"] == "Receipt format must be full or summary"


def test_p5_id_missing():
    t = make_txn()
    del t["date"]
    assert generate_receipt(t)["message"] == "Transaction ID and date are required"


def test_p6_quantity_not_positive():
    t = make_txn()
    t["items"]["P1"]["quantity"] = 0
    assert generate_receipt(t)["message"] == "Invalid quantity for P1"


def test_p7_discount_negative():
    t = make_txn()
    t["discount"] = -0.5
    assert generate_receipt(t)["message"] == "Discount cannot be negative"


def test_p8_discount_over_subtotal():
    t = make_txn()
    t["discount"] = 3
    assert generate_receipt(t)["message"] == "Discount cannot be more than subtotal"


def test_p9_card_long_number():
    assert "Paid by card **** 1234" in generate_receipt(make_txn())["receipt"]


def test_p10_card_short_number():
    t = make_txn()
    t["card_number"] = "99"
    assert "****" not in generate_receipt(t)["receipt"]


def test_p11_gift_card():
    t = make_txn()
    t["payment_method"] = "gift card"
    assert "Paid by gift card" in generate_receipt(t)["receipt"]


def test_p12_other():
    t = make_txn()
    t["payment_method"] = "cash"
    assert "Paid by other" in generate_receipt(t)["receipt"]