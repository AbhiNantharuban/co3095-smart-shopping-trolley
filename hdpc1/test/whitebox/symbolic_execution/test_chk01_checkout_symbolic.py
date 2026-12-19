# CHK-01 - Checkout from trolley
# White-box testing - Symbolic Execution
# Tool: pytest
# Written by Hemanth (hdpc1)
#
# I gave each input a symbol instead of a real value:
#   T = trolley empty?   S = shopper id      Q = quantity
#   A = stock available  W = weight ok?      G = age verified?
#   B = budget           X = total (price x Q)   P = payment ok?
#
# Following every if statement gives 10 paths (see symbolic tree in report).
# For each path I picked real values that make it happen.
# Price is 2.00 so X = 2 * Q.

from source.checkout.checkout import checkout


def make_trolley(q):
    return {"P1": {"name": "Rice", "price": 2.00, "quantity": q}}


# PATH 1: T is empty
def test_path1_empty_trolley():
    r = checkout({}, "U1", {"P1": 5}, True, True, True)
    assert r["message"] == "Trolley is empty"


# PATH 2: T not empty, S is None
def test_path2_not_logged_in():
    r = checkout(make_trolley(1), None, {"P1": 5}, True, True, True)
    assert r["message"] == "Shopper must be logged in"


# PATH 3: S ok, Q <= 0  ->  picked Q = 0
def test_path3_bad_quantity():
    r = checkout(make_trolley(0), "U1", {"P1": 5}, True, True, True)
    assert r["message"] == "Invalid quantity for P1"


# PATH 4: Q > 0, A < Q  ->  picked Q = 2, A = 1
def test_path4_not_enough_stock():
    r = checkout(make_trolley(2), "U1", {"P1": 1}, True, True, True)
    assert r["message"] == "Not enough stock for P1"


# PATH 5: A >= Q, W false  ->  picked W = False
def test_path5_weight_failed():
    r = checkout(make_trolley(2), "U1", {"P1": 5}, False, True, True)
    assert r["message"] == "Trolley weight check failed"


# PATH 6: W true, G false  ->  picked G = False
def test_path6_age_not_verified():
    r = checkout(make_trolley(2), "U1", {"P1": 5}, True, False, True)
    assert r["message"] == "Age-restricted items have not been verified"


# PATH 7: G true, X > B, P false  ->  picked X = 4, B = 1, P = False
def test_path7_over_budget_payment_failed():
    r = checkout(make_trolley(2), "U1", {"P1": 5}, True, True, False, budget=1.00)
    assert r["message"] == "Payment failed"


# PATH 8: G true, X > B, P true  ->  picked X = 4, B = 1, P = True
def test_path8_over_budget_success_with_warning():
    r = checkout(make_trolley(2), "U1", {"P1": 5}, True, True, True, budget=1.00)
    assert r["success"] == True
    assert r["warning"] != None


# PATH 9: G true, X not > B, P false  ->  picked B = None, P = False
def test_path9_no_budget_payment_failed():
    r = checkout(make_trolley(2), "U1", {"P1": 5}, True, True, False)
    assert r["message"] == "Payment failed"


# PATH 10: G true, X not > B, P true  ->  picked B = None, P = True
def test_path10_success_no_warning():
    r = checkout(make_trolley(2), "U1", {"P1": 5}, True, True, True)
    assert r["success"] == True
    assert r["warning"] == None