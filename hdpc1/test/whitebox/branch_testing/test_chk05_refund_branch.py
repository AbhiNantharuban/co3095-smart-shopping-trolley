# test_chk05_refund_branch.py
# CHK-05 - Branch tests for process_refund
# Each test makes one if-statement go True or False
# Written by Hemanth (hdpc1)
from source.checkout.transactions import process_refund


def make_data():
    transactions = {"TXN-1": {"status": "completed", "items": {
        "P1": {"name": "Milk", "price": 1.20, "quantity": 2, "perishable": True},
        "P2": {"name": "Soap", "price": 3.00, "quantity": 2, "perishable": False}}}}
    stock = {"P1": 5, "P2": 0}
    return transactions, stock


def test_b1_transaction_missing():
    t, s = make_data()
    r = process_refund("TXN-9", t, {"P2": {"quantity": 1}}, "Faulty", 5, s)
    assert r["message"] == "Transaction not found"


def test_b2_days_negative():
    t, s = make_data()
    r = process_refund("TXN-1", t, {"P2": {"quantity": 1}}, "Faulty", -5, s)
    assert r["message"] == "Invalid number of days"


def test_b3_days_over_30():
    t, s = make_data()
    r = process_refund("TXN-1", t, {"P2": {"quantity": 1}}, "Faulty", 45, s)
    assert r["message"] == "Return period of 30 days has passed"


def test_b4_reason_none():
    t, s = make_data()
    r = process_refund("TXN-1", t, {"P2": {"quantity": 1}}, None, 5, s)
    assert r["message"] == "A reason for the return is required"


def test_b5_reason_blank():
    t, s = make_data()
    r = process_refund("TXN-1", t, {"P2": {"quantity": 1}}, "", 5, s)
    assert r["message"] == "A reason for the return is required"


def test_b6_no_items():
    t, s = make_data()
    r = process_refund("TXN-1", t, {}, "Faulty", 5, s)
    assert r["message"] == "No items selected for return"


def test_b7_item_not_in_transaction():
    t, s = make_data()
    r = process_refund("TXN-1", t, {"P5": {"quantity": 1}}, "Faulty", 5, s)
    assert r["message"] == "Item P5 was not part of this transaction"


def test_b8_quantity_not_positive():
    t, s = make_data()
    r = process_refund("TXN-1", t, {"P2": {"quantity": -1}}, "Faulty", 5, s)
    assert r["message"] == "Invalid return quantity for P2"


def test_b9_already_fully_refunded():
    t, s = make_data()
    t["TXN-1"]["refunded"] = {"P2": 2}
    r = process_refund("TXN-1", t, {"P2": {"quantity": 1}}, "Faulty", 5, s)
    assert r["message"] == "Item P2 has already been refunded"


def test_b10_more_than_left():
    t, s = make_data()
    t["TXN-1"]["refunded"] = {"P2": 1}
    r = process_refund("TXN-1", t, {"P2": {"quantity": 2}}, "Faulty", 5, s)
    assert r["message"] == "Return quantity is more than purchased for P2"


def test_b11_perishable_not_damaged():
    t, s = make_data()
    r = process_refund("TXN-1", t, {"P1": {"quantity": 1, "damaged": False}}, "Faulty", 5, s)
    assert r["message"] == "Perishable item P1 can only be returned if damaged"


def test_b12_perishable_damaged():
    t, s = make_data()
    r = process_refund("TXN-1", t, {"P1": {"quantity": 1, "damaged": True}}, "Gone off", 5, s)
    assert r["success"] == True
    assert r["refund_amount"] == 1.2


def test_b13_not_perishable():
    t, s = make_data()
    r = process_refund("TXN-1", t, {"P2": {"quantity": 1}}, "Wrong item", 5, s)
    assert r["success"] == True


def test_b14_full_refund_status():
    t, s = make_data()
    returns = {"P1": {"quantity": 2, "damaged": True}, "P2": {"quantity": 2}}
    r = process_refund("TXN-1", t, returns, "Faulty", 5, s)
    assert r["refund_type"] == "full"
    assert t["TXN-1"]["status"] == "refunded"


def test_b15_partial_refund_status():
    t, s = make_data()
    r = process_refund("TXN-1", t, {"P2": {"quantity": 1}}, "Faulty", 5, s)
    assert r["refund_type"] == "partial"
    assert t["TXN-1"]["status"] == "partially refunded"


def test_b16_item_not_in_stock_list():
    t, s = make_data()
    s = {}
    process_refund("TXN-1", t, {"P2": {"quantity": 1}}, "Faulty", 5, s)
    assert s["P2"] == 1


def test_b17_two_refunds_in_a_row():
    t, s = make_data()
    process_refund("TXN-1", t, {"P2": {"quantity": 1}}, "Faulty", 5, s)
    r = process_refund("TXN-1", t, {"P2": {"quantity": 1}}, "Faulty", 6, s)
    assert r["success"] == True
    assert t["TXN-1"]["refunded"]["P2"] == 2


def test_b18_message_format():
    t, s = make_data()
    r = process_refund("TXN-1", t, {"P2": {"quantity": 1}}, "Faulty", 5, s)
    assert r["message"] == "Refund of £3.00 processed"