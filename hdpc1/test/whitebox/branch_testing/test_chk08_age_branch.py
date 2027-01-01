# test_chk08_age_branch.py
# CHK-08 - Branch tests for verify_age
# Each test makes one if-statement go True or False
# Written by Hemanth (hdpc1)
from source.checkout.age_check import verify_age

TODAY = "2027-01-01"


def beer():
    return {"P1": {"name": "Beer", "category": "alcohol"}}


def test_b1_no_restricted_items():
    r = verify_age({"P5": {"name": "Bread", "category": "food"}}, None, TODAY)
    assert r["message"] == "No age-restricted items"


def test_b2_item_missing_category():
    r = verify_age({"P5": {"name": "Bread"}}, None, TODAY)
    assert r["passed"] == True


def test_b3_staff_approved():
    r = verify_age(beer(), "2015-05-05", TODAY, staff_approved=True)
    assert r["message"] == "Approved by staff"


def test_b4_dob_none():
    r = verify_age(beer(), None, TODAY)
    assert r["message"] == "Staff approval needed - date of birth missing"


def test_b5_dob_empty():
    r = verify_age(beer(), "", TODAY)
    assert r["message"] == "Staff approval needed - date of birth missing"


def test_b6_dob_wrong_number_of_parts():
    r = verify_age(beer(), "2009-06", TODAY)
    assert r["message"] == "Date of birth must be in YYYY-MM-DD format"


def test_b7_year_not_digits():
    r = verify_age(beer(), "abcd-06-15", TODAY)
    assert r["message"] == "Date of birth must be in YYYY-MM-DD format"


def test_b8_month_not_digits():
    r = verify_age(beer(), "2009-xx-15", TODAY)
    assert r["message"] == "Date of birth must be in YYYY-MM-DD format"


def test_b9_day_not_digits():
    r = verify_age(beer(), "2009-06-xx", TODAY)
    assert r["message"] == "Date of birth must be in YYYY-MM-DD format"


def test_b10_birthday_month_not_reached():
    r = verify_age(beer(), "2000-06-15", "2027-03-01")
    assert r["age"] == 26


def test_b11_same_month_day_not_reached():
    r = verify_age(beer(), "2000-03-20", "2027-03-10")
    assert r["age"] == 26


def test_b12_same_month_day_reached():
    r = verify_age(beer(), "2000-03-05", "2027-03-10")
    assert r["age"] == 27


def test_b13_birthday_month_passed():
    r = verify_age(beer(), "2000-01-15", "2027-03-10")
    assert r["age"] == 27


def test_b14_age_negative():
    r = verify_age(beer(), "2028-01-01", TODAY)
    assert r["message"] == "Date of birth cannot be in the future"


def test_b15_item_blocked():
    r = verify_age(beer(), "2010-01-01", TODAY)
    assert r["blocked_items"][0]["reason"] == "Beer requires age 18+"


def test_b16_some_blocked_some_allowed():
    trolley = {"P1": {"name": "Beer", "category": "alcohol"},
               "P4": {"name": "Red Bull", "category": "energy drink"}}
    r = verify_age(trolley, "2010-01-01", TODAY)
    assert len(r["blocked_items"]) == 1


def test_b17_blocked_item_with_no_name():
    r = verify_age({"P1": {"category": "alcohol"}}, "2010-01-01", TODAY)
    assert r["blocked_items"][0]["reason"] == "P1 requires age 18+"


def test_b18_nothing_blocked():
    r = verify_age(beer(), "1990-01-01", TODAY)
    assert r["passed"] == True
    assert r["message"] == "Age verified"