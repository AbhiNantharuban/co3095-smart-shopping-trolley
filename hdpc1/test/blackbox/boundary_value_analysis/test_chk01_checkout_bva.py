"""
CHK-01: Checkout from Trolley
Black-box testing - Boundary Value Analysis
Tool: pytest
Author: Hemanth (hdpc1)

Tests values on and around the edges of each boundary.
"""
from source.checkout.checkout import checkout


def trolley_with(quantity, price=2.00):
    """Helper: a trolley with one item of the given quantity."""
    return {"P1": {"name": "Bread", "price": price, "quantity": quantity}}


# --- Boundary 1: item quantity (must be at least 1) ---

# BVA1 - just below the boundary: quantity = 0 -> rejected
def test_quantity_zero_rejected():
    result = checkout(trolley_with(0), "U1", {"P1": 10}, True, True, True)
    assert result["message"] == "Invalid quantity for P1"


# BVA2 - on the boundary: quantity = 1 -> accepted
def test_quantity_one_accepted():
    result = checkout(trolley_with(1), "U1", {"P1": 10}, True, True, True)
    assert result["success"] is True


# BVA3 - below the boundary: quantity = -1 -> rejected
def test_quantity_negative_rejected():
    result = checkout(trolley_with(-1), "U1", {"P1": 10}, True, True, True)
    assert result["message"] == "Invalid quantity for P1"


# --- Boundary 2: stock available vs quantity wanted ---

# BVA4 - stock one less than quantity -> rejected
def test_stock_one_less_than_quantity_rejected():
    result = checkout(trolley_with(5), "U1", {"P1": 4}, True, True, True)
    assert result["message"] == "Not enough stock for P1"


# BVA5 - stock exactly equal to quantity -> accepted, stock becomes 0
def test_stock_equal_to_quantity_accepted():
    stock = {"P1": 5}
    result = checkout(trolley_with(5), "U1", stock, True, True, True)
    assert result["success"] is True
    assert stock["P1"] == 0


# BVA6 - stock one more than quantity -> accepted, 1 left
def test_stock_one_more_than_quantity_accepted():
    stock = {"P1": 6}
    result = checkout(trolley_with(5), "U1", stock, True, True, True)
    assert result["success"] is True
    assert stock["P1"] == 1


# --- Boundary 3: total vs budget (total = 2 x £2.00 = £4.00) ---

# BVA7 - budget just below total -> warning
def test_budget_just_below_total_warns():
    result = checkout(trolley_with(2), "U1", {"P1": 10}, True, True, True, budget=3.99)
    assert result["warning"] is not None


# BVA8 - budget exactly equal to total -> no warning
def test_budget_equal_to_total_no_warning():
    result = checkout(trolley_with(2), "U1", {"P1": 10}, True, True, True, budget=4.00)
    assert result["warning"] is None


# BVA9 - budget just above total -> no warning
def test_budget_just_above_total_no_warning():
    result = checkout(trolley_with(2), "U1", {"P1": 10}, True, True, True, budget=4.01)
    assert result["warning"] is None


# BVA10 - budget zero (lowest possible) -> warning
def test_budget_zero_warns():
    result = checkout(trolley_with(1), "U1", {"P1": 10}, True, True, True, budget=0)
    assert result["warning"] is not None