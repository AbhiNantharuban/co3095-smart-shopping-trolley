"""
CHK-01: Checkout from Trolley
Black-box testing - Equivalence Partitioning
Tool: pytest
Author: Hemanth (hdpc1)

Each test picks ONE value from a valid or invalid input partition.
"""
from source.checkout.checkout import checkout


def make_trolley():
    """Helper: a normal valid trolley with one item."""
    return {"P1": {"name": "Milk", "price": 1.20, "quantity": 2}}


# EP1 - valid partition: all inputs valid -> checkout succeeds
def test_valid_checkout_succeeds():
    result = checkout(make_trolley(), "U1", {"P1": 5}, True, True, True)
    assert result["success"] is True
    assert result["message"] == "Checkout complete"


# EP2 - invalid partition: empty trolley
def test_empty_trolley_rejected():
    result = checkout({}, "U1", {"P1": 5}, True, True, True)
    assert result["success"] is False
    assert result["message"] == "Trolley is empty"


# EP3 - invalid partition: shopper not logged in (None)
def test_shopper_none_rejected():
    result = checkout(make_trolley(), None, {"P1": 5}, True, True, True)
    assert result["message"] == "Shopper must be logged in"


# EP4 - invalid partition: shopper not logged in (empty string)
def test_shopper_empty_string_rejected():
    result = checkout(make_trolley(), "", {"P1": 5}, True, True, True)
    assert result["message"] == "Shopper must be logged in"


# EP5 - invalid partition: quantity not positive
def test_zero_quantity_rejected():
    trolley = {"P1": {"name": "Milk", "price": 1.20, "quantity": 0}}
    result = checkout(trolley, "U1", {"P1": 5}, True, True, True)
    assert result["message"] == "Invalid quantity for P1"


# EP6 - invalid partition: not enough stock
def test_out_of_stock_rejected():
    result = checkout(make_trolley(), "U1", {"P1": 1}, True, True, True)
    assert result["message"] == "Not enough stock for P1"


# EP7 - invalid partition: product missing from stock list
def test_unknown_product_rejected():
    result = checkout(make_trolley(), "U1", {}, True, True, True)
    assert result["message"] == "Not enough stock for P1"


# EP8 - invalid partition: weight check failed
def test_weight_check_failed_rejected():
    result = checkout(make_trolley(), "U1", {"P1": 5}, False, True, True)
    assert result["message"] == "Trolley weight check failed"


# EP9 - invalid partition: age not verified
def test_age_not_verified_rejected():
    result = checkout(make_trolley(), "U1", {"P1": 5}, True, False, True)
    assert result["message"] == "Age-restricted items have not been verified"


# EP10 - invalid partition: payment failed
def test_payment_failed_rejected():
    result = checkout(make_trolley(), "U1", {"P1": 5}, True, True, False)
    assert result["message"] == "Payment failed"


# EP11 - valid partition with budget exceeded -> success with warning
def test_over_budget_gives_warning():
    result = checkout(make_trolley(), "U1", {"P1": 5}, True, True, True, budget=1.00)
    assert result["success"] is True
    assert "exceeds your budget" in result["warning"]


# EP12 - valid partition within budget -> no warning
def test_within_budget_no_warning():
    result = checkout(make_trolley(), "U1", {"P1": 5}, True, True, True, budget=10.00)
    assert result["warning"] is None


# EP13 - successful checkout reduces stock and creates a transaction ID
def test_stock_reduced_and_transaction_created():
    stock = {"P1": 5}
    result = checkout(make_trolley(), "U1", stock, True, True, True)
    assert stock["P1"] == 3
    assert result["transaction"]["transaction_id"].startswith("TXN-")
    assert result["transaction"]["total"] == 2.40