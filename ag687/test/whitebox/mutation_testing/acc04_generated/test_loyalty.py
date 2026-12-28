#  This file was automatically generated using Pynguin.

import random as _pynguin_random
import pytest
import weakref as _pynguin_weakref

_pynguin_orig_seed = getattr(
    _pynguin_random.Random.seed, "__pynguin_orig__", _pynguin_random.Random.seed
)
_pynguin_tracked = _pynguin_weakref.WeakSet()


def _pynguin_deterministic_seed(self, x=None):
    if x is None:
        x = 0
    elif type(x).__hash__ is object.__hash__:
        x = f"{type(x).__module__}.{type(x).__name__}"
    _pynguin_orig_seed(self, x)
    _pynguin_tracked.add(self)


_pynguin_deterministic_seed.__pynguin_patched__ = True
_pynguin_deterministic_seed.__pynguin_orig__ = _pynguin_orig_seed
_pynguin_deterministic_seed.__pynguin_instances__ = _pynguin_tracked
_pynguin_random.Random.seed = _pynguin_deterministic_seed
import sys
import source.accounts.loyalty

loyalty_ = sys.modules["source.accounts.loyalty"]


@pytest.fixture(scope="module", autouse=True)
def _pynguin_restore_random():
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


@pytest.fixture(autouse=True)
def _pynguin_seed_random():
    _pynguin_random.Random.seed = _pynguin_deterministic_seed
    _pynguin_random.seed(0)
    _pynguin_instances = getattr(
        _pynguin_random.Random.seed, "__pynguin_instances__", None
    )
    if _pynguin_instances is not None:
        for _inst in list(_pynguin_instances):
            _inst.seed(0)
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


def test_0():
    var_0 = loyalty_.CustomerAccounts()
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))


def test_1():
    var_0 = loyalty_.CustomerAccounts()
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    loyalty_.LoyaltyAccounts(accounts=var_0)


def test_2():
    var_0 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_0)
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }


def test_3():
    loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }


def test_4():
    var_0 = abs
    loyalty_.LoyaltyAccounts(accounts=var_0)
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }


def test_5():
    var_0 = loyalty_.CustomerAccounts()
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_4)
    var_6 = "Invalid unit price."
    loyalty_.LoyaltyAccounts(accounts=var_4)
    loyalty_.LoyaltyAccounts(accounts=var_6)


def test_6():
    var_0 = loyalty_.CustomerAccounts()
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    var_3 = "}g"
    var_4 = "Passwords do not match"
    var_5 = "\t"
    var_6 = var_0.update_customer(
        email=var_4,
        current_password="jz2",
        new_name=var_3,
        new_email=var_5,
        new_phone={"", "Card details are required\n4\nProduct is unavailable."},
    )
    var_1.award_points(email=var_3, transaction=var_6)


def test_7():
    var_0 = loyalty_.CustomerAccounts()
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    loyalty_.LoyaltyAccounts(accounts=var_0)


def test_8():
    loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_1 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_1)
    var_3 = loyalty_.CustomerAccounts()
    var_4 = loyalty_.LoyaltyAccounts(accounts=var_3)
    loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    var_6 = "}g"
    var_7 = "Passwords do not match"
    var_8 = "\t"
    var_9 = var_3.update_customer(
        email=var_7,
        current_password="jz2",
        new_name=var_6,
        new_email=var_8,
        new_phone={"", "Card details are required\n4\nProduct is unavailable."},
    )
    var_4.award_points(email=var_6, transaction=var_9)
    var_11 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_11)
    loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    loyalty_.LoyaltyAccounts(accounts=var_11)
    loyalty_.LoyaltyAccounts(accounts=365)


def test_9():
    var_0 = loyalty_.CustomerAccounts()
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "unit price5Quantity must be a positive integer."
    var_3 = "max_stock4Invalid weight.4Incorrect password. "
    var_4 = "payment_method"
    var_5 = var_0.update_customer(
        email=var_3,
        current_password=-2759,
        new_name=var_2,
        new_email=None,
        new_phone=var_4,
        new_password=True,
    )
    var_1.award_points(email=var_2, transaction=var_5)


def test_10():
    var_0 = loyalty_.CustomerAccounts()
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "unit price5Quantity must be a positive integer."
    var_3 = "max_stock4Invalid weight.4Incorrect password. "
    var_4 = "payment_method"
    var_5 = var_0.update_customer(
        email=var_3,
        current_password=-2759,
        new_name=var_2,
        new_email=None,
        new_phone=var_4,
        new_password=True,
    )
    var_1.award_points(email=var_2, transaction=var_5)
    loyalty_.LoyaltyAccounts(accounts=var_0)


def test_11():
    var_0 = loyalty_.CustomerAccounts()
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    var_3 = "}g"
    var_4 = "Passwords do not match"
    var_5 = "\t"
    var_6 = var_0.update_customer(
        email=var_4,
        current_password="jz2",
        new_name=var_3,
        new_email=var_5,
        new_phone={"", "Card details are required\n4\nProduct is unavailable."},
    )
    var_1.award_points(email=var_3, transaction=var_6)
    loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    var_9 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_9)
    var_11 = "unit price5Quantity must be a positive integer."
    var_12 = "max_stock4Invalid weight.4Incorrect password. "
    var_13 = "payment_method"
    var_9.update_customer(
        email=var_12,
        current_password=-2759,
        new_name=var_11,
        new_email=None,
        new_phone=var_13,
        new_password=True,
    )
    var_17 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_17)
    loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    loyalty_.LoyaltyAccounts(accounts=var_17)
    var_23 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_23)
    var_27 = abs
    loyalty_.LoyaltyAccounts(accounts=var_27)
    var_29 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_29)
    var_31 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_31)
    loyalty_.LoyaltyAccounts(accounts=var_31)
    loyalty_.LoyaltyAccounts(accounts=var_31)


def test_12():
    var_0 = loyalty_.CustomerAccounts()
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    loyalty_.LoyaltyAccounts(accounts=var_0)
    var_5 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_5)
    var_9 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    loyalty_.LoyaltyAccounts(accounts=var_5)
    var_11 = abs
    loyalty_.LoyaltyAccounts(accounts=var_11)
    loyalty_.LoyaltyAccounts(accounts=var_9)


def test_13():
    var_0 = loyalty_.CustomerAccounts()
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    loyalty_.LoyaltyAccounts(accounts=var_0)
    loyalty_.LoyaltyAccounts(accounts=None)


def test_14():
    var_0 = loyalty_.CustomerAccounts()
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    loyalty_.LoyaltyAccounts(accounts=var_0)
    var_6 = abs
    loyalty_.LoyaltyAccounts(accounts=var_6)
    loyalty_.LoyaltyAccounts(accounts=var_0)


def test_15():
    var_0 = loyalty_.CustomerAccounts()
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    var_5 = loyalty_.LoyaltyAccounts(accounts=var_0)
    var_6 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_6)
    var_8 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_8)
    loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    loyalty_.LoyaltyAccounts(accounts=var_8)
    var_14 = abs
    loyalty_.LoyaltyAccounts(accounts=var_14)
    loyalty_.LoyaltyAccounts(accounts=var_8)
    var_17 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_17)
    var_19 = "unit price5Quantity must be a positive integer."
    var_20 = "max_stock4Invalid weight.4Incorrect password. "
    var_21 = "payment_method"
    var_17.update_customer(
        email=var_20,
        current_password=-2759,
        new_name=var_19,
        new_email=None,
        new_phone=var_21,
        new_password=True,
    )
    loyalty_.LoyaltyAccounts(accounts=var_17)
    var_26 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_26)
    loyalty_.LoyaltyAccounts(accounts=var_26)
    var_31 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_31)
    var_33 = "unit price5Quantity must be a positive integer."
    var_34 = "max_stock4Invalid weight.4Incorrect password. "
    var_35 = "payment_method"
    var_31.update_customer(
        email=var_34,
        current_password=-2759,
        new_name=var_33,
        new_email=None,
        new_phone=var_35,
        new_password=True,
    )
    loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    loyalty_.LoyaltyAccounts(accounts=var_5)


def test_16():
    var_0 = loyalty_.CustomerAccounts()
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_4)
    var_6 = "unit price5Quantity must be a positive integer."
    var_7 = "max_stock4Invalid weight.4Incorrect password. "
    var_8 = "payment_method"
    var_4.update_customer(
        email=var_7,
        current_password=-2759,
        new_name=var_6,
        new_email=None,
        new_phone=var_8,
        new_password=True,
    )
    var_12 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_12)
    loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    loyalty_.LoyaltyAccounts(accounts=var_12)
    loyalty_.LoyaltyAccounts(accounts=None)
    var_19 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_19)
    loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    loyalty_.LoyaltyAccounts(accounts=var_19)
    var_25 = abs
    loyalty_.LoyaltyAccounts(accounts=var_25)
    loyalty_.LoyaltyAccounts(accounts=var_19)
    loyalty_.LoyaltyAccounts(accounts=set())


def test_17():
    var_0 = loyalty_.CustomerAccounts()
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    loyalty_.LoyaltyAccounts(accounts=var_0)
    var_6 = loyalty_.LoyaltyAccounts(accounts=None)
    var_7 = abs
    loyalty_.LoyaltyAccounts(accounts=var_7)
    loyalty_.LoyaltyAccounts(accounts=var_6)


def test_18():
    var_0 = loyalty_.CustomerAccounts()
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    loyalty_.LoyaltyAccounts(accounts=var_0)
    var_6 = abs
    loyalty_.LoyaltyAccounts(accounts=var_6)
    loyalty_.LoyaltyAccounts(accounts=var_0)
    var_9 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_9)
    var_13 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_13)
    var_15 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_15)
    loyalty_.LoyaltyAccounts(accounts=var_15)
    loyalty_.LoyaltyAccounts(accounts=var_15)


def test_19():
    loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_1 = loyalty_.CustomerAccounts()
    var_2 = loyalty_.LoyaltyAccounts(accounts=var_1)
    loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    var_4 = "}g"
    var_5 = "Passwords do not match"
    var_6 = "\t"
    var_7 = var_1.update_customer(
        email=var_5,
        current_password="jz2",
        new_name=var_4,
        new_email=var_6,
        new_phone={"", "Card details are required\n4\nProduct is unavailable."},
    )
    var_2.award_points(email=var_4, transaction=var_7)
    var_9 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_9)
    loyalty_.LoyaltyAccounts(accounts=var_9)
    var_14 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_14)
    var_16 = "unit price5Quantity must be a positive integer."
    var_17 = "max_stock4Invalid weight.4Incorrect password. "
    var_18 = "payment_method"
    var_14.update_customer(
        email=var_17,
        current_password=-2759,
        new_name=var_16,
        new_email=None,
        new_phone=var_18,
        new_password=True,
    )
    loyalty_.LoyaltyAccounts(accounts=var_14)
    var_23 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_23)
    loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    loyalty_.LoyaltyAccounts(accounts=var_23)
    var_29 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_29)
    var_31 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_31)
    var_33 = "Invalid unit price."
    loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    loyalty_.LoyaltyAccounts(accounts=var_31)
    loyalty_.LoyaltyAccounts(accounts=None)
    loyalty_.LoyaltyAccounts(accounts=var_33)


@pytest.mark.xfail(strict=True)
def test_20():
    var_0 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_0)
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_4 = loyalty_.CustomerAccounts()
    var_5 = loyalty_.LoyaltyAccounts(accounts=var_4)
    var_6 = "Invalid unit price."
    var_5.award_points(email=var_6, transaction=(-933, -2119))
    loyalty_.LoyaltyAccounts(accounts=var_4)
    var_9 = lambda *args, **kwargs: True
    var_10 = "items.health and beauty"
    var_11 = '-zV"[?`JaF;e!'
    var_12 = "{sL"
    var_4.update_customer(
        email=var_9,
        current_password=var_10,
        new_name=var_10,
        new_email=var_11,
        new_phone=var_12,
        new_password=var_5,
    )


@pytest.mark.xfail(strict=True)
def test_21():
    var_0 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_0)
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_3 = abs
    var_4 = "*_1W"
    var_0.login_customer(email=var_3, password=var_4)


@pytest.mark.xfail(strict=True)
def test_22():
    var_0 = loyalty_.CustomerAccounts()
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_4)
    var_6 = abs
    loyalty_.LoyaltyAccounts(accounts=var_6)
    loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    var_9 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_9)
    var_13 = loyalty_.LoyaltyAccounts(accounts=var_9)
    var_4.login_customer(email=var_13, password=True)


def test_23():
    var_0 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_0)
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = loyalty_.CustomerAccounts()
    var_3 = loyalty_.LoyaltyAccounts(accounts=var_2)
    var_4 = "Invalid unit price."
    var_3.award_points(email=var_4, transaction=(-933, -2119))
    loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    loyalty_.LoyaltyAccounts(accounts=var_2)
    var_8 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_8)
    loyalty_.LoyaltyAccounts(accounts=var_8)
    loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    var_14 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_14)
    var_16 = "unit price5Quantity must be a positive integer."
    var_17 = "max_stock4Invalid weight.4Incorrect password. "
    var_18 = "payment_method"
    var_14.update_customer(
        email=var_17,
        current_password=-2759,
        new_name=var_16,
        new_email=None,
        new_phone=var_18,
        new_password=True,
    )


def test_24():
    var_0 = loyalty_.CustomerAccounts()
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    loyalty_.LoyaltyAccounts(accounts=var_0)
    var_6 = abs
    loyalty_.LoyaltyAccounts(accounts=var_6)


@pytest.mark.xfail(strict=True)
def test_25():
    var_0 = loyalty_.CustomerAccounts()
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    loyalty_.LoyaltyAccounts(accounts=var_0)
    var_6 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_6)
    var_10 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_10)
    var_12 = "unit price5Quantity must be a positive integer."
    var_13 = "max_stock4Invalid weight.4Incorrect password. "
    var_14 = "payment_method"
    var_10.update_customer(
        email=var_13,
        current_password=-2759,
        new_name=var_12,
        new_email=None,
        new_phone=var_14,
        new_password=True,
    )
    var_18 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_18)
    loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    loyalty_.LoyaltyAccounts(accounts=var_18)
    loyalty_.LoyaltyAccounts(accounts=None)
    var_25 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_25)
    var_27 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_27)
    loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    var_30 = "}g"
    var_31 = "Passwords do not match"
    var_32 = "\t"
    var_27.update_customer(
        email=var_31,
        current_password="jz2",
        new_name=var_30,
        new_email=var_32,
        new_phone={"", "Card details are required\n4\nProduct is unavailable."},
    )
    var_36 = "TXN-4' is inactive."
    var_37 = "Cannot change barcode while stock is reserved Card payment accepted"
    var_0.register_customer(
        name=var_36,
        email=var_18,
        phone=var_37,
        password=var_13,
        confirm_password=var_13,
    )


def test_26():
    var_0 = loyalty_.CustomerAccounts()
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    var_3 = "}g"
    var_4 = "Passwords do not match"
    var_5 = "\t"
    var_6 = var_0.update_customer(
        email=var_4,
        current_password="jz2",
        new_name=var_3,
        new_email=var_5,
        new_phone={"", "Card details are required\n4\nProduct is unavailable."},
    )
    var_1.award_points(email=var_3, transaction=var_6)
    var_8 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_8)
    loyalty_.LoyaltyAccounts(accounts=var_8)
    loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    var_14 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_14)
    var_16 = "unit price5Quantity must be a positive integer."
    var_17 = "max_stock4Invalid weight.4Incorrect password. "
    var_18 = "payment_method"
    var_14.update_customer(
        email=var_17,
        current_password=-2759,
        new_name=var_16,
        new_email=None,
        new_phone=var_18,
        new_password=True,
    )
    var_22 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_22)
    loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    loyalty_.LoyaltyAccounts(accounts=var_22)
    var_28 = abs
    loyalty_.LoyaltyAccounts(accounts=var_28)
    loyalty_.LoyaltyAccounts(accounts=var_22)
    var_31 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_31)
    var_33 = abs
    loyalty_.LoyaltyAccounts(accounts=var_33)
    var_35 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_35)
    var_39 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_39)
    loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    loyalty_.LoyaltyAccounts(accounts=var_39)
    loyalty_.LoyaltyAccounts(accounts=None)
    var_46 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_46)
    loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    loyalty_.LoyaltyAccounts(accounts=var_46)


@pytest.mark.xfail(strict=True)
def test_27():
    var_0 = loyalty_.CustomerAccounts()
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "unit price5Quantity must be a positive integer."
    var_3 = "max_stock4Invalid weight.4Incorrect password. "
    var_4 = "payment_method"
    var_5 = var_0.update_customer(
        email=var_3,
        current_password=-2759,
        new_name=var_2,
        new_email=None,
        new_phone=var_4,
        new_password=True,
    )
    var_1.award_points(email=var_2, transaction=var_5)
    loyalty_.LoyaltyAccounts(accounts=var_0)
    var_9 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_9)
    loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    loyalty_.LoyaltyAccounts(accounts=var_9)
    var_15 = abs
    loyalty_.LoyaltyAccounts(accounts=var_15)
    var_17 = "BUL+=hkf"
    var_9.update_customer(
        email=var_15,
        current_password=var_15,
        new_name=var_17,
        new_email=var_3,
        new_phone={-2385.94},
        new_password=None,
    )


def test_28():
    var_0 = loyalty_.CustomerAccounts()
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    loyalty_.LoyaltyAccounts(accounts=var_0)
    var_6 = abs
    loyalty_.LoyaltyAccounts(accounts=var_6)
    loyalty_.LoyaltyAccounts(accounts=var_0)
    var_9 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_9)
    loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    loyalty_.LoyaltyAccounts(accounts=var_9)
    var_15 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_15)
    var_17 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_17)
    var_19 = "unit price5Quantity must be a positive integer."
    var_20 = "max_stock4Invalid weight.4Incorrect password. "
    var_21 = "payment_method"
    var_17.update_customer(
        email=var_20,
        current_password=-2759,
        new_name=var_19,
        new_email=None,
        new_phone=var_21,
        new_password=True,
    )
    var_25 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_25)
    loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    var_28 = "}g"
    var_29 = "Passwords do not match"
    var_30 = "\t"
    var_25.update_customer(
        email=var_29,
        current_password="jz2",
        new_name=var_28,
        new_email=var_30,
        new_phone={"", "Card details are required\n4\nProduct is unavailable."},
    )
    var_33 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_33)
    loyalty_.LoyaltyAccounts(accounts=var_33)
    var_38 = abs
    loyalty_.LoyaltyAccounts(accounts=var_38)
    var_40 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_40)
    var_42 = "unit price5Quantity must be a positive integer."
    var_43 = "max_stock4Invalid weight.4Incorrect password. "
    var_44 = "payment_method"
    var_40.update_customer(
        email=var_43,
        current_password=-2759,
        new_name=var_42,
        new_email=None,
        new_phone=var_44,
        new_password=True,
    )
    loyalty_.LoyaltyAccounts(accounts=var_40)
    var_49 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_49)
    loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")


def test_29():
    loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    loyalty_.CustomerAccounts()
