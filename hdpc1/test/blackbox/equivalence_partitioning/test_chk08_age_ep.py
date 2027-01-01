# test_chk08_age_ep.py
# CHK-08 - Equivalence Partitioning tests for verify_age
# Written by Hemanth (hdpc1)
from source.checkout.age_check import verify_age

TODAY = "2027-01-01"


def make_trolley():
    return {"P1": {"name": "Beer", "category": "alcohol"},
            "P2": {"name": "Cigarettes", "category": "tobacco"},
            "P3": {"name": "Kitchen Knife", "category": "knife"},
            "P4": {"name": "Red Bull", "category": "energy drink"},
            "P5": {"name": "Bread", "category": "food"}}


# valid partitions
def test_no_restricted_items():
    trolley = {"P5": {"name": "Bread", "category": "food"}}
    r = verify_age(trolley, None, TODAY)
    assert r["passed"] == True
    assert r["message"] == "No age-restricted items"


def test_empty_trolley():
    r = verify_age({}, None, TODAY)
    assert r["passed"] == True


def test_item_with_no_category():
    trolley = {"P9": {"name": "Milk"}}
    r = verify_age(trolley, None, TODAY)
    assert r["message"] == "No age-restricted items"


def test_adult_passes():
    r = verify_age(make_trolley(), "1996-05-10", TODAY)
    assert r["passed"] == True
    assert r["message"] == "Age verified"
    assert r["age"] == 30


def test_staff_approved():
    r = verify_age(make_trolley(), "2015-01-01", TODAY, staff_approved=True)
    assert r["passed"] == True
    assert r["message"] == "Approved by staff"


def test_energy_drink_at_17():
    trolley = {"P4": {"name": "Red Bull", "category": "energy drink"}}
    r = verify_age(trolley, "2009-06-15", TODAY)
    assert r["passed"] == True


# invalid partitions
def test_alcohol_under_18():
    trolley = {"P1": {"name": "Beer", "category": "alcohol"}}
    r = verify_age(trolley, "2009-06-15", TODAY)
    assert r["passed"] == False
    assert r["blocked_items"][0]["product_id"] == "P1"


def test_tobacco_under_18():
    trolley = {"P2": {"name": "Cigarettes", "category": "tobacco"}}
    r = verify_age(trolley, "2009-06-15", TODAY)
    assert r["blocked_items"][0]["reason"] == "Cigarettes requires age 18+"


def test_knife_under_18():
    trolley = {"P3": {"name": "Kitchen Knife", "category": "knife"}}
    r = verify_age(trolley, "2009-06-15", TODAY)
    assert r["message"] == "Some items are age-restricted"


def test_energy_drink_under_16():
    trolley = {"P4": {"name": "Red Bull", "category": "energy drink"}}
    r = verify_age(trolley, "2011-06-15", TODAY)
    assert r["blocked_items"][0]["reason"] == "Red Bull requires age 16+"


def test_all_blocked_with_reasons():
    r = verify_age(make_trolley(), "2011-06-15", TODAY)
    assert len(r["blocked_items"]) == 4
    assert r["blocked_items"][0]["reason"] == "Beer requires age 18+"


def test_date_of_birth_missing():
    r = verify_age(make_trolley(), None, TODAY)
    assert r["message"] == "Staff approval needed - date of birth missing"


def test_date_of_birth_empty():
    r = verify_age(make_trolley(), "", TODAY)
    assert r["message"] == "Staff approval needed - date of birth missing"


def test_wrong_date_format():
    r = verify_age(make_trolley(), "15/06/2009", TODAY)
    assert r["message"] == "Date of birth must be in YYYY-MM-DD format"


def test_date_of_birth_in_future():
    r = verify_age(make_trolley(), "2030-01-01", TODAY)
    assert r["message"] == "Date of birth cannot be in the future"