# test_chk05_refund_bva.py
# CHK-05 - Boundary Value Analysis tests for process_refund
# Boundaries: days (0 and 30), quantity (1 and bought = 2), already refunded
# Written by Hemanth (hdpc1)
from source.checkout.transactions import process_refund


def make_data():
    transactions = {"TXN-1": {"status": "completed", "items": {
        "P1": {"name": "Milk", "price": 1.20, "quantity": 2, "perishable": True},
        "P2": {"name": "Soap", "price": 3.00, "quantity": 2, "perishable": False}}}}
    stock = {"P1": 5, "P2": 0}
    return transactions, stock


# days boundary
def test_days_minus_one():
    t, s = make_data()
    r = process_refund("TXN-1", t, {"P2": {"quantity": 1}}, "Faulty", -1, s)
    assert r["success"] == False


def test_days_zero():
    t, s = make_data()
    r = process_refund("TXN-1", t, {"P2": {"quantity": 1}}, "Faulty", 0, s)
    assert r["success"] == True


def test_days_30():
    t, s = make_data()
    r = process_refund("TXN-1", t, {"P2": {"quantity": 1}}, "Faulty", 30, s)
    assert r["success"] == True


def test_days_31():
    t, s = make_data()
    r = process_refund("TXN-1", t, {"P2": {"quantity": 1}}, "Faulty", 31, s)
    assert r["message"] == "Return period of 30 days has passed"


# quantity boundary (bought 2)
def test_quantity_zero():
    t, s = make_data()
    r = process_refund("TXN-1", t, {"P2": {"quantity": 0}}, "Faulty", 5, s)
    assert r["message"] == "Invalid return quantity for P2"


def test_quantity_one():
    t, s = make_data()
    r = process_refund("TXN-1", t, {"P2": {"quantity": 1}}, "Faulty", 5, s)
    assert r["refund_amount"] == 3.0


def test_quantity_equal_bought():
    t, s = make_data()
    r = process_refund("TXN-1", t, {"P2": {"quantity": 2}}, "Faulty", 5, s)
    assert r["refund_amount"] == 6.0


def test_quantity_one_more_than_bought():
    t, s = make_data()
    r = process_refund("TXN-1", t, {"P2": {"quantity": 3}}, "Faulty", 5, s)
    assert r["message"] == "Return quantity is more than purchased for P2"


# already refunded boundary
def test_already_1_return_1():
    t, s = make_data()
    t["TXN-1"]["refunded"] = {"P2": 1}
    r = process_refund("TXN-1", t, {"P2": {"quantity": 1}}, "Faulty", 5, s)
    assert r["success"] == True


def test_already_1_return_2():
    t, s = make_data()
    t["TXN-1"]["refunded"] = {"P2": 1}
    r = process_refund("TXN-1", t, {"P2": {"quantity": 2}}, "Faulty", 5, s)
    assert r["message"] == "Return quantity is more than purchased for P2"


def test_already_all_refunded():
    t, s = make_data()
    t["TXN-1"]["refunded"] = {"P2": 2}
    r = process_refund("TXN-1", t, {"P2": {"quantity": 1}}, "Faulty", 5, s)
    assert r["message"] == "Item P2 has already been refunded"


# reason boundary (1 character is enough)
def test_reason_one_character():
    t, s = make_data()
    r = process_refund("TXN-1", t, {"P2": {"quantity": 1}}, "x", 5, s)
    assert r["success"] == True