# CHK-01 - Checkout from trolley
# White-box testing - Concolic Testing (concrete + symbolic)
# Tool: pytest
# Written by Hemanth (hdpc1)
#
# How I did it:
#  1. start with one real (concrete) input and run it
#  2. write down which path it took
#  3. flip the last condition on that path and pick a new input for it
#  4. repeat until every path has been found
#
# Each run below is one step. The comment says which condition I flipped.

from source.checkout.checkout import checkout


def make_trolley(q):
    return {"P1": {"name": "Pasta", "price": 2.00, "quantity": q}}


# each run: (trolley, shopper, stock, weight_ok, age_ok, pay_ok, budget, expected message)
RUNS = [
    # run 1 - starting input, everything valid
    (make_trolley(2), "U1", {"P1": 5}, True, True, True, None, "Checkout complete"),
    # run 2 - flipped P (payment) to false
    (make_trolley(2), "U1", {"P1": 5}, True, True, False, None, "Payment failed"),
    # run 3 - flipped budget so X > B (total 4 > budget 1), payment still false
    (make_trolley(2), "U1", {"P1": 5}, True, True, False, 1.00, "Payment failed"),
    # run 4 - flipped P back to true, still over budget
    (make_trolley(2), "U1", {"P1": 5}, True, True, True, 1.00, "Checkout complete"),
    # run 5 - flipped G (age) to false
    (make_trolley(2), "U1", {"P1": 5}, True, False, True, None, "Age-restricted items have not been verified"),
    # run 6 - flipped W (weight) to false
    (make_trolley(2), "U1", {"P1": 5}, False, True, True, None, "Trolley weight check failed"),
    # run 7 - flipped A >= Q to A < Q (stock 1, quantity 2)
    (make_trolley(2), "U1", {"P1": 1}, True, True, True, None, "Not enough stock for P1"),
    # run 8 - flipped Q > 0 to Q <= 0 (quantity 0)
    (make_trolley(0), "U1", {"P1": 5}, True, True, True, None, "Invalid quantity for P1"),
    # run 9 - flipped S to None (not logged in)
    (make_trolley(2), None, {"P1": 5}, True, True, True, None, "Shopper must be logged in"),
    # run 10 - flipped T to empty trolley, nothing left to flip after this
    ({}, "U1", {"P1": 5}, True, True, True, None, "Trolley is empty"),
]


def run_one(i):
    trolley, shopper, stock, weight, age, pay, budget, expected = RUNS[i]
    result = checkout(trolley, shopper, stock, weight, age, pay, budget)
    assert result["message"] == expected
    return result


def test_run1_start():
    r = run_one(0)
    assert r["warning"] == None


def test_run2_flip_payment():
    run_one(1)


def test_run3_flip_budget():
    run_one(2)


def test_run4_flip_payment_back():
    r = run_one(3)
    assert r["warning"] != None


def test_run5_flip_age():
    run_one(4)


def test_run6_flip_weight():
    run_one(5)


def test_run7_flip_stock():
    run_one(6)


def test_run8_flip_quantity():
    run_one(7)


def test_run9_flip_shopper():
    run_one(8)


def test_run10_flip_trolley():
    run_one(9)


# checks that every run found a NEW path (no two runs took the same path)
def test_all_runs_found_different_paths():
    paths_found = []
    for i in range(len(RUNS)):
        trolley, shopper, stock, weight, age, pay, budget, expected = RUNS[i]
        r = checkout(trolley, shopper, dict(stock), weight, age, pay, budget)
        path = (r["message"], r["warning"] != None, budget != None)
        assert path not in paths_found
        paths_found.append(path)
    assert len(paths_found) == 10