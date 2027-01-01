# test_chk08_age_random.py
# CHK-08 - Random tests for verify_age
# Fixed seed so the results can be repeated
# Written by Hemanth (hdpc1)
import random
from source.checkout.age_check import verify_age

SEED = 3095
RUNS = 500
TODAY = "2027-01-01"

LIMITS = {"alcohol": 18, "tobacco": 18, "knife": 18, "energy drink": 16}
RESTRICTED = ["alcohol", "tobacco", "knife", "energy drink"]
NORMAL = ["food", "drink", "cleaning", "toys"]


def random_trolley(rng, categories):
    trolley = {}
    for i in range(rng.randint(1, 6)):
        trolley["P" + str(i)] = {"name": "Item" + str(i), "category": rng.choice(categories)}
    return trolley


def test_random_ages():
    rng = random.Random(SEED)
    for _ in range(RUNS):
        trolley = random_trolley(rng, RESTRICTED + NORMAL)
        age = rng.randint(0, 80)
        dob = str(2027 - age) + "-01-01"   # birthday is today so age is exact
        r = verify_age(trolley, dob, TODAY)

        # work out by hand how many should be blocked
        expected = 0
        has_restricted = False
        for pid in trolley:
            cat = trolley[pid]["category"]
            if cat in LIMITS:
                has_restricted = True
                if age < LIMITS[cat]:
                    expected += 1

        assert len(r["blocked_items"]) == expected
        assert r["passed"] == (expected == 0)
        if has_restricted:
            assert r["age"] == age


def test_random_staff_approval():
    rng = random.Random(SEED)
    for _ in range(RUNS):
        trolley = random_trolley(rng, RESTRICTED)
        dob = str(rng.randint(2010, 2026)) + "-01-01"
        r = verify_age(trolley, dob, TODAY, staff_approved=True)
        assert r["passed"] == True
        assert r["message"] == "Approved by staff"


def test_random_no_restricted_items():
    rng = random.Random(SEED)
    for _ in range(RUNS):
        trolley = random_trolley(rng, NORMAL)
        r = verify_age(trolley, None, TODAY)
        assert r["passed"] == True
        assert r["message"] == "No age-restricted items"