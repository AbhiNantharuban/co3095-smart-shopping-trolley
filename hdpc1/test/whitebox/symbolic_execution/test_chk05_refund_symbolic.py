# test_chk05_refund_symbolic.py
# CHK-05 - Symbolic execution tests for process_refund
# Symbols: TXN = transaction_id, D = days, Q = return quantity,
#          B = bought quantity, A = already refunded
# One test for each path P1 - P12 (see symbolic tree in evidence)
# Written by Hemanth (hdpc1)
from source.checkout.transactions import process_refund


def make_data():
    transactions = {"TXN-1": {"status": "completed", "items": {
        "P1": {"name": "Milk", "price": 1.20, "quantity": 2, "perishable": True},
        "P2": {"name": "Soap", "price": 3.00, "quantity": 2, "perishable": False}}}}
    stock = {"P1": 5, "P2": 0}
    return transactions, stock


def test_p1_txn_missing():
    t, s = make_data()
    r = process_refund("TXN-9", t, {"P2": {"quantity": 1}}, "Faulty", 5, s)
    assert r["message"] == "Transaction not found"


def test_p2_days_negative():
    t, s = make_data()
    r = process_refund("TXN-1", t, {"P2": {"quantity": 1}}, "Faulty", -1, s)
    assert r["message"] == "Invalid number of days"


def test_p3_days_over_30():
    t, s = make_data()
    r = process_refund("TXN-1", t, {"P2": {"quantity": 1}}, "Faulty", 40, s)
    assert r["message"] == "Return period of 30 days has passed"


def test_p4_no_reason():
    t, s = make_data()
    r = process_refund("TXN-1", t, {"P2": {"quantity": 1}}, None, 5, s)
    assert r["message"] == "A reason for the return is required"


def test_p5_no_items():
    t, s = make_data()
    r = process_refund("TXN-1", t, {}, "Faulty", 5, s)
    assert r["message"] == "No items selected for return"


def test_p6_not_in_txn():
    t, s = make_data()
    r = process_refund("TXN-1", t, {"P9": {"quantity": 1}}, "Faulty", 5, s)
    assert r["message"] == "Item P9 was not part of this transaction"


def test_p7_quantity_not_positive():
    t, s = make_data()
    r = process_refund("TXN-1", t, {"P2": {"quantity": 0}}, "Faulty", 5, s)
    assert r["message"] == "Invalid return quantity for P2"


def test_p8_already_refunded():
    t, s = make_data()
    t["TXN-1"]["refunded"] = {"P2": 2}
    r = process_refund("TXN-1", t, {"P2": {"quantity": 1}}, "Faulty", 5, s)
    assert r["message"] == "Item P2 has already been refunded"


def test_p9_more_than_bought():
    t, s = make_data()
    r = process_refund("TXN-1", t, {"P2": {"quantity": 3}}, "Faulty", 5, s)
    assert r["message"] == "Return quantity is more than purchased for P2"


def test_p10_perishable_not_damaged():
    t, s = make_data()
    r = process_refund("TXN-1", t, {"P1": {"quantity": 1}}, "Faulty", 5, s)
    assert r["message"] == "Perishable item P1 can only be returned if damaged"


def test_p11_full_refund():
    t, s = make_data()
    returns = {"P1": {"quantity": 2, "damaged": True}, "P2": {"quantity": 2}}
    r = process_refund("TXN-1", t, returns, "Faulty", 5, s)
    assert r["refund_type"] == "full"
    assert r["refund_amount"] == 8.4


def test_p12_partial_refund():
    t, s = make_data()
    r = process_refund("TXN-1", t, {"P2": {"quantity": 1}}, "Faulty", 5, s)
    assert r["refund_type"] == "partial"
    assert r["refund_amount"] == 3.0