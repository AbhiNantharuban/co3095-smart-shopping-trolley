"""
CHK-01: Checkout from Trolley
White-box testing - Branch Testing (every decision True and False)
Tool: pytest + coverage.py (--branch)
Author: Hemanth (hdpc1)

Decisions in checkout():
  D1  if not trolley
  D2  if shopper_id is None or shopper_id == ""
  D3  if quantity <= 0                (inside loop)
  D4  if available < quantity         (inside loop)
  D5  if not weight_check_passed
  D6  if not age_verified
  D7  if budget is not None and total > budget
  D8  if not payment_successful
"""
from source.checkout.checkout import checkout

ITEM = {"P1": {"name": "Tea", "price": 3.00, "quantity": 1}}


def run(trolley=None, shopper="U1", stock=None, weight=True, age=True, pay=True, budget=None):
    """Helper: calls checkout with sensible defaults."""
    trolley = ITEM if trolley is None else trolley
    stock = {"P1": 5} if stock is None else stock
    return checkout(trolley, shopper, stock, weight, age, pay, budget)


# D1 True - empty trolley
def test_d1_true_empty_trolley():
    assert run(trolley={})["message"] == "Trolley is empty"


# D2 True (first condition) - shopper is None
def test_d2_true_shopper_none():
    assert run(shopper=None)["message"] == "Shopper must be logged in"


# D2 True (second condition) - shopper is ""
def test_d2_true_shopper_empty():
    assert run(shopper="")["message"] == "Shopper must be logged in"


# D3 True - quantity is zero
def test_d3_true_bad_quantity():
    bad = {"P1": {"name": "Tea", "price": 3.00, "quantity": 0}}
    assert run(trolley=bad)["message"] == "Invalid quantity for P1"


# D4 True - not enough stock
def test_d4_true_not_enough_stock():
    assert run(stock={"P1": 0})["message"] == "Not enough stock for P1"


# D5 True - weight check failed
def test_d5_true_weight_failed():
    assert run(weight=False)["message"] == "Trolley weight check failed"


# D6 True - age not verified
def test_d6_true_age_not_verified():
    assert run(age=False)["message"] == "Age-restricted items have not been verified"


# D7 True - budget given AND total over budget
def test_d7_true_over_budget():
    assert run(budget=1.00)["warning"] is not None


# D7 False (first condition) - no budget given
def test_d7_false_no_budget():
    assert run(budget=None)["warning"] is None


# D7 False (second condition) - budget given but total under it
def test_d7_false_under_budget():
    assert run(budget=50.00)["warning"] is None


# D8 True - payment failed
def test_d8_true_payment_failed():
    assert run(pay=False)["message"] == "Payment failed"


# All decisions False - happy path, loop runs over several items
def test_all_false_happy_path_multiple_items():
    trolley = {"P1": {"name": "Tea", "price": 3.00, "quantity": 1},
               "P2": {"name": "Jam", "price": 2.50, "quantity": 2}}
    stock = {"P1": 5, "P2": 5}
    result = run(trolley=trolley, stock=stock)
    assert result["success"] is True
    assert result["transaction"]["total"] == 8.00
    assert stock == {"P1": 4, "P2": 3}