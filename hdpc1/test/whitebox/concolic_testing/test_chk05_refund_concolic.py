# test_chk05_refund_concolic.py
# CHK-05 - Concolic tests for process_refund
# Start with a concrete valid input, then flip one condition each run
#
# Run | Flipped condition              | Result
# 1   | (start) return 1 soap          | partial refund £3.00
# 2   | some left -> all refunded      | full refund £8.40
# 3   | damaged -> not damaged (milk)  | perishable rejected
# 4   | Q + A <= B -> Q + A > B        | more than purchased
# 5   | A < B -> A >= B                | already refunded
# 6   | Q > 0 -> Q <= 0                | invalid quantity
# 7   | in TXN -> not in TXN           | not part of transaction
# 8   | items given -> no items        | no items selected
# 9   | reason given -> blank          | reason required
# 10  | D <= 30 -> D > 30              | return period passed
# 11  | D >= 0 -> D < 0                | invalid days
# 12  | TXN exists -> TXN missing      | transaction not found
# Written by Hemanth (hdpc1)
from source.checkout.transactions import process_refund


def make_data():
    transactions = {"TXN-1": {"status": "completed", "items": {
        "P1": {"name": "Milk", "price": 1.20, "quantity": 2, "perishable": True},
        "P2": {"name": "Soap", "price": 3.00, "quantity": 2, "perishable": False}}}}
    stock = {"P1": 5, "P2": 0}
    return transactions, stock


def test_run1_concrete_partial():
    t, s = make_data()
    r = process_refund("TXN-1", t, {"P2": {"quantity": 1}}, "Faulty", 5, s)
    assert r["refund_type"] == "partial"
    assert r["refund_amount"] == 3.0


def test_run2_full_refund():
    t, s = make_data()
    returns = {"P1": {"quantity": 2, "damaged": True}, "P2": {"quantity": 2}}
    r = process_refund("TXN-1", t, returns, "Faulty", 5, s)
    assert r["refund_type"] == "full"


def test_run3_perishable_not_damaged():
    t, s = make_data()
    r = process_refund("TXN-1", t, {"P1": {"quantity": 1}}, "Faulty", 5, s)
    assert r["message"] == "Perishable item P1 can only be returned if damaged"


def test_run4_more_than_bought():
    t, s = make_data()
    r = process_refund("TXN-1", t, {"P2": {"quantity": 3}}, "Faulty", 5, s)
    assert r["message"] == "Return quantity is more than purchased for P2"


def test_run5_already_refunded():
    t, s = make_data()
    t["TXN-1"]["refunded"] = {"P2": 2}
    r = process_refund("TXN-1", t, {"P2": {"quantity": 1}}, "Faulty", 5, s)
    assert r["message"] == "Item P2 has already been refunded"


def test_run6_zero_quantity():
    t, s = make_data()
    r = process_refund("TXN-1", t, {"P2": {"quantity": 0}}, "Faulty", 5, s)
    assert r["message"] == "Invalid return quantity for P2"


def test_run7_not_in_txn():
    t, s = make_data()
    r = process_refund("TXN-1", t, {"P7": {"quantity": 1}}, "Faulty", 5, s)
    assert r["message"] == "Item P7 was not part of this transaction"


def test_run8_no_items():
    t, s = make_data()
    r = process_refund("TXN-1", t, {}, "Faulty", 5, s)
    assert r["message"] == "No items selected for return"


def test_run9_blank_reason():
    t, s = make_data()
    r = process_refund("TXN-1", t, {"P2": {"quantity": 1}}, "  ", 5, s)
    assert r["message"] == "A reason for the return is required"


def test_run10_days_31():
    t, s = make_data()
    r = process_refund("TXN-1", t, {"P2": {"quantity": 1}}, "Faulty", 31, s)
    assert r["message"] == "Return period of 30 days has passed"


def test_run11_days_negative():
    t, s = make_data()
    r = process_refund("TXN-1", t, {"P2": {"quantity": 1}}, "Faulty", -2, s)
    assert r["message"] == "Invalid number of days"


def test_run12_txn_missing():
    t, s = make_data()
    r = process_refund("TXN-0", t, {"P2": {"quantity": 1}}, "Faulty", 5, s)
    assert r["message"] == "Transaction not found"