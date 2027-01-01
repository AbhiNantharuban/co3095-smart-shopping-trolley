# test_chk08_age_symbolic.py
# CHK-08 - Symbolic execution tests for verify_age
# One test for each path P1 - P8 (see symbolic tree in evidence)
# Written by Hemanth (hdpc1)
from source.checkout.age_check import verify_age

TODAY = "2027-01-01"


def make_trolley():
    return {"P1": {"name": "Beer", "category": "alcohol"},
            "P2": {"name": "Cigarettes", "category": "tobacco"},
            "P3": {"name": "Kitchen Knife", "category": "knife"},
            "P4": {"name": "Red Bull", "category": "energy drink"},
            "P5": {"name": "Bread", "category": "food"}}


def test_p1_no_restricted_items():
    r = verify_age({"P5": {"name": "Bread", "category": "food"}}, None, TODAY)
    assert r["message"] == "No age-restricted items"


def test_p2_staff_approved():
    r = verify_age(make_trolley(), "2015-01-01", TODAY, staff_approved=True)
    assert r["message"] == "Approved by staff"


def test_p3_dob_missing():
    r = verify_age(make_trolley(), None, TODAY)
    assert r["message"] == "Staff approval needed - date of birth missing"


def test_p4_bad_format():
    r = verify_age(make_trolley(), "15/06/2009", TODAY)
    assert r["message"] == "Date of birth must be in YYYY-MM-DD format"


def test_p5_future_dob():
    r = verify_age(make_trolley(), "2030-01-01", TODAY)
    assert r["message"] == "Date of birth cannot be in the future"


def test_p6_under_16():
    r = verify_age(make_trolley(), "2011-06-15", TODAY)
    assert len(r["blocked_items"]) == 4


def test_p7_between_16_and_18():
    trolley = {"P1": {"name": "Beer", "category": "alcohol"},
               "P4": {"name": "Red Bull", "category": "energy drink"}}
    r = verify_age(trolley, "2009-06-15", TODAY)
    assert len(r["blocked_items"]) == 1
    assert r["blocked_items"][0]["product_id"] == "P1"


def test_p8_adult():
    r = verify_age(make_trolley(), "1996-05-10", TODAY)
    assert r["passed"] == True
    assert r["message"] == "Age verified"