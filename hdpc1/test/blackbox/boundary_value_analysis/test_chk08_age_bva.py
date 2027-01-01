# test_chk08_age_bva.py
# CHK-08 - Boundary Value Analysis tests for verify_age
# Boundaries: age 16 and 18 (on the birthday / the day before), age 0, birthday in same month
# Written by Hemanth (hdpc1)
from source.checkout.age_check import verify_age

TODAY = "2027-01-01"


def beer():
    return {"P1": {"name": "Beer", "category": "alcohol"}}


def red_bull():
    return {"P4": {"name": "Red Bull", "category": "energy drink"}}


# 18 boundary
def test_exactly_18_today():
    r = verify_age(beer(), "2009-01-01", TODAY)
    assert r["age"] == 18
    assert r["passed"] == True


def test_one_day_before_18():
    r = verify_age(beer(), "2009-01-02", TODAY)
    assert r["age"] == 17
    assert r["passed"] == False


# 16 boundary
def test_exactly_16_energy_drink():
    r = verify_age(red_bull(), "2011-01-01", TODAY)
    assert r["age"] == 16
    assert r["passed"] == True


def test_one_day_before_16_energy_drink():
    r = verify_age(red_bull(), "2011-01-02", TODAY)
    assert r["age"] == 15
    assert r["passed"] == False


# between 16 and 18 - energy drink ok but alcohol blocked
def test_17_energy_ok_alcohol_blocked():
    trolley = {"P1": {"name": "Beer", "category": "alcohol"},
               "P4": {"name": "Red Bull", "category": "energy drink"}}
    r = verify_age(trolley, "2009-06-15", TODAY)
    assert len(r["blocked_items"]) == 1
    assert r["blocked_items"][0]["product_id"] == "P1"


# age 0 boundary
def test_born_today():
    r = verify_age(beer(), "2027-01-01", TODAY)
    assert r["age"] == 0
    assert r["passed"] == False


def test_born_tomorrow():
    r = verify_age(beer(), "2027-01-02", TODAY)
    assert r["message"] == "Date of birth cannot be in the future"


# birthday in the same month
def test_birthday_same_month_reached():
    r = verify_age(beer(), "2009-06-15", "2027-06-15")
    assert r["age"] == 18


def test_birthday_same_month_not_reached():
    r = verify_age(beer(), "2009-06-16", "2027-06-15")
    assert r["age"] == 17


def test_birthday_was_last_month():
    r = verify_age(beer(), "2008-12-31", TODAY)
    assert r["age"] == 18
    assert r["passed"] == True