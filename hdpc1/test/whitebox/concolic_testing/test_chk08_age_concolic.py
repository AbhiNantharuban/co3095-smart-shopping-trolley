# test_chk08_age_concolic.py
# CHK-08 - Concolic tests for verify_age
# Start with a concrete valid input, then flip one condition each run
#
# Run | Flipped condition                   | Result
# 1   | (start) age 30, full trolley        | age verified
# 2   | age >= 18 -> age 17                 | 18+ items blocked, energy ok
# 3   | age >= 16 -> age 15                 | all restricted items blocked
# 4   | energy drink -> food (age 15)       | only 3 blocked
# 5   | age >= 0 -> age < 0                 | DOB in the future
# 6   | format ok -> bad format             | wrong format
# 7   | DOB given -> None                   | staff approval needed
# 8   | DOB given -> ""                     | staff approval needed
# 9   | not approved -> staff approved      | approved by staff
# 10  | restricted items -> none            | no age-restricted items
# 11  | birthday reached -> not reached     | age goes down by 1
# 12  | same month day reached -> not       | age goes down by 1
# Written by Hemanth (hdpc1)
from source.checkout.age_check import verify_age

TODAY = "2027-01-01"


def make_trolley():
    return {"P1": {"name": "Beer", "category": "alcohol"},
            "P2": {"name": "Cigarettes", "category": "tobacco"},
            "P3": {"name": "Kitchen Knife", "category": "knife"},
            "P4": {"name": "Red Bull", "category": "energy drink"}}


def test_run1_concrete_adult():
    r = verify_age(make_trolley(), "1996-05-10", TODAY)
    assert r["message"] == "Age verified"


def test_run2_age_17():
    r = verify_age(make_trolley(), "2009-06-15", TODAY)
    assert len(r["blocked_items"]) == 3


def test_run3_age_15():
    r = verify_age(make_trolley(), "2011-06-15", TODAY)
    assert len(r["blocked_items"]) == 4


def test_run4_energy_changed_to_food():
    trolley = make_trolley()
    trolley["P4"]["category"] = "food"
    r = verify_age(trolley, "2011-06-15", TODAY)
    assert len(r["blocked_items"]) == 3


def test_run5_future_dob():
    r = verify_age(make_trolley(), "2027-05-01", TODAY)
    assert r["message"] == "Date of birth cannot be in the future"


def test_run6_bad_format():
    r = verify_age(make_trolley(), "10-05-1996x", TODAY)
    assert r["message"] == "Date of birth must be in YYYY-MM-DD format"


def test_run7_dob_none():
    r = verify_age(make_trolley(), None, TODAY)
    assert r["message"] == "Staff approval needed - date of birth missing"


def test_run8_dob_empty():
    r = verify_age(make_trolley(), "", TODAY)
    assert r["message"] == "Staff approval needed - date of birth missing"


def test_run9_staff_approved():
    r = verify_age(make_trolley(), "2011-06-15", TODAY, staff_approved=True)
    assert r["message"] == "Approved by staff"


def test_run10_no_restricted():
    r = verify_age({"P5": {"name": "Bread", "category": "food"}}, "2011-06-15", TODAY)
    assert r["message"] == "No age-restricted items"


def test_run11_birthday_not_reached():
    r = verify_age(make_trolley(), "2009-02-01", TODAY)
    assert r["age"] == 17


def test_run12_same_month_not_reached():
    r = verify_age(make_trolley(), "2009-01-02", TODAY)
    assert r["age"] == 17