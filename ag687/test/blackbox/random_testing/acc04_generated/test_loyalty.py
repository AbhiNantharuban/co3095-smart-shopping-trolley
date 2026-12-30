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
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "Invalid unit price."
    assert var_2 == "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))


def test_1():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "Invalid unit price."
    assert var_2 == "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_4, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_4.accounts).__module__}.{type(var_4.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_4.awarded_transactions == set()


def test_2():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }


def test_3():
    var_0 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_0, loyalty_.LoyaltyAccounts)
    assert var_0.accounts == b"\t\x9b\x051"
    assert var_0.awarded_transactions == set()
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }


def test_4():
    var_0 = abs
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }


def test_5():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "Invalid unit price."
    assert var_2 == "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_4).__module__}.{type(var_4).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_4.customers == {}
    var_5 = loyalty_.LoyaltyAccounts(accounts=var_4)
    assert isinstance(var_5, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_5.accounts).__module__}.{type(var_5.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_5.awarded_transactions == set()
    var_6 = "Invalid unit price."
    assert var_6 == "Invalid unit price."
    var_5.award_points(email=var_6, transaction=(-933, -2119))
    var_8 = loyalty_.LoyaltyAccounts(accounts=var_4)
    assert isinstance(var_8, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_8.accounts).__module__}.{type(var_8.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.awarded_transactions == set()
    var_9 = loyalty_.LoyaltyAccounts(accounts=var_6)
    assert isinstance(var_9, loyalty_.LoyaltyAccounts)
    assert var_9.accounts == "Invalid unit price."
    assert var_9.awarded_transactions == set()


def test_6():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_2, loyalty_.LoyaltyAccounts)
    assert var_2.accounts == b"\t\x9b\x051"
    assert var_2.awarded_transactions == set()
    var_3 = "}g"
    assert var_3 == "}g"
    var_4 = "Passwords do not match"
    assert var_4 == "Passwords do not match"
    var_5 = "\t"
    assert var_5 == "\t"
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
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "Invalid unit price."
    assert var_2 == "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_4, loyalty_.LoyaltyAccounts)
    assert var_4.accounts == b"\t\x9b\x051"
    assert var_4.awarded_transactions == set()
    var_5 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_5, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_5.accounts).__module__}.{type(var_5.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_5.awarded_transactions == set()


def test_8():
    var_0 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_0, loyalty_.LoyaltyAccounts)
    assert var_0.accounts == b"\t\x9b\x051"
    assert var_0.awarded_transactions == set()
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_1 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_1).__module__}.{type(var_1).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.customers == {}
    var_2 = loyalty_.LoyaltyAccounts(accounts=var_1)
    assert isinstance(var_2, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_2.accounts).__module__}.{type(var_2.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_2.awarded_transactions == set()
    var_3 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_3).__module__}.{type(var_3).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_3.customers == {}
    var_4 = loyalty_.LoyaltyAccounts(accounts=var_3)
    assert isinstance(var_4, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_4.accounts).__module__}.{type(var_4.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_4.awarded_transactions == set()
    var_5 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_5, loyalty_.LoyaltyAccounts)
    assert var_5.accounts == b"\t\x9b\x051"
    assert var_5.awarded_transactions == set()
    var_6 = "}g"
    assert var_6 == "}g"
    var_7 = "Passwords do not match"
    assert var_7 == "Passwords do not match"
    var_8 = "\t"
    assert var_8 == "\t"
    var_9 = var_3.update_customer(
        email=var_7,
        current_password="jz2",
        new_name=var_6,
        new_email=var_8,
        new_phone={"", "Card details are required\n4\nProduct is unavailable."},
    )
    var_4.award_points(email=var_6, transaction=var_9)
    var_11 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_11).__module__}.{type(var_11).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_11.customers == {}
    var_12 = loyalty_.LoyaltyAccounts(accounts=var_11)
    assert isinstance(var_12, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_12.accounts).__module__}.{type(var_12.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_12.awarded_transactions == set()
    var_13 = "Invalid unit price."
    assert var_13 == "Invalid unit price."
    var_12.award_points(email=var_13, transaction=(-933, -2119))
    var_15 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_15, loyalty_.LoyaltyAccounts)
    assert var_15.accounts == b"\t\x9b\x051"
    assert var_15.awarded_transactions == set()
    var_16 = loyalty_.LoyaltyAccounts(accounts=var_11)
    assert isinstance(var_16, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_16.accounts).__module__}.{type(var_16.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_16.awarded_transactions == set()
    var_17 = loyalty_.LoyaltyAccounts(accounts=365)
    assert isinstance(var_17, loyalty_.LoyaltyAccounts)
    assert var_17.accounts == 365
    assert var_17.awarded_transactions == set()


def test_9():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "unit price5Quantity must be a positive integer."
    assert var_2 == "unit price5Quantity must be a positive integer."
    var_3 = "max_stock4Invalid weight.4Incorrect password. "
    assert var_3 == "max_stock4Invalid weight.4Incorrect password. "
    var_4 = "payment_method"
    assert var_4 == "payment_method"
    var_5 = var_0.update_customer(
        email=var_3,
        current_password=-2759,
        new_name=var_2,
        new_email=None,
        new_phone=var_4,
        new_password=True,
    )
    var_6 = var_1.award_points(email=var_2, transaction=var_5)
    var_1.award_points(email=var_2, transaction=var_6)


def test_10():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "unit price5Quantity must be a positive integer."
    assert var_2 == "unit price5Quantity must be a positive integer."
    var_3 = "max_stock4Invalid weight.4Incorrect password. "
    assert var_3 == "max_stock4Invalid weight.4Incorrect password. "
    var_4 = "payment_method"
    assert var_4 == "payment_method"
    var_5 = var_0.update_customer(
        email=var_3,
        current_password=-2759,
        new_name=var_2,
        new_email=None,
        new_phone=var_4,
        new_password=True,
    )
    var_6 = var_1.award_points(email=var_2, transaction=var_5)
    var_1.award_points(email=var_2, transaction=var_6)
    var_8 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_8, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_8.accounts).__module__}.{type(var_8.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.awarded_transactions == set()


def test_11():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_2, loyalty_.LoyaltyAccounts)
    assert var_2.accounts == b"\t\x9b\x051"
    assert var_2.awarded_transactions == set()
    var_3 = "}g"
    assert var_3 == "}g"
    var_4 = "Passwords do not match"
    assert var_4 == "Passwords do not match"
    var_5 = "\t"
    assert var_5 == "\t"
    var_6 = var_0.update_customer(
        email=var_4,
        current_password="jz2",
        new_name=var_3,
        new_email=var_5,
        new_phone={"", "Card details are required\n4\nProduct is unavailable."},
    )
    var_1.award_points(email=var_3, transaction=var_6)
    var_8 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_8, loyalty_.LoyaltyAccounts)
    assert var_8.accounts == b"\t\x9b\x051"
    assert var_8.awarded_transactions == set()
    var_9 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_9).__module__}.{type(var_9).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_9.customers == {}
    var_10 = loyalty_.LoyaltyAccounts(accounts=var_9)
    assert isinstance(var_10, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_10.accounts).__module__}.{type(var_10.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_10.awarded_transactions == set()
    var_11 = "unit price5Quantity must be a positive integer."
    assert var_11 == "unit price5Quantity must be a positive integer."
    var_12 = "max_stock4Invalid weight.4Incorrect password. "
    assert var_12 == "max_stock4Invalid weight.4Incorrect password. "
    var_13 = "payment_method"
    assert var_13 == "payment_method"
    var_14 = var_9.update_customer(
        email=var_12,
        current_password=-2759,
        new_name=var_11,
        new_email=None,
        new_phone=var_13,
        new_password=True,
    )
    var_15 = var_10.award_points(email=var_11, transaction=var_14)
    var_10.award_points(email=var_11, transaction=var_15)
    var_17 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_17).__module__}.{type(var_17).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_17.customers == {}
    var_18 = loyalty_.LoyaltyAccounts(accounts=var_17)
    assert isinstance(var_18, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_18.accounts).__module__}.{type(var_18.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_18.awarded_transactions == set()
    var_19 = "Invalid unit price."
    assert var_19 == "Invalid unit price."
    var_18.award_points(email=var_19, transaction=(-933, -2119))
    var_21 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_21, loyalty_.LoyaltyAccounts)
    assert var_21.accounts == b"\t\x9b\x051"
    assert var_21.awarded_transactions == set()
    var_22 = loyalty_.LoyaltyAccounts(accounts=var_17)
    assert isinstance(var_22, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_22.accounts).__module__}.{type(var_22.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_22.awarded_transactions == set()
    var_23 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_23).__module__}.{type(var_23).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_23.customers == {}
    var_24 = loyalty_.LoyaltyAccounts(accounts=var_23)
    assert isinstance(var_24, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_24.accounts).__module__}.{type(var_24.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_24.awarded_transactions == set()
    var_25 = "Invalid unit price."
    assert var_25 == "Invalid unit price."
    var_24.award_points(email=var_25, transaction=(-933, -2119))
    var_27 = abs
    var_28 = loyalty_.LoyaltyAccounts(accounts=var_27)
    assert isinstance(var_28, loyalty_.LoyaltyAccounts)
    assert var_28.awarded_transactions == set()
    var_29 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_29).__module__}.{type(var_29).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_29.customers == {}
    var_30 = loyalty_.LoyaltyAccounts(accounts=var_29)
    assert isinstance(var_30, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_30.accounts).__module__}.{type(var_30.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_30.awarded_transactions == set()
    var_31 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_31).__module__}.{type(var_31).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_31.customers == {}
    var_32 = loyalty_.LoyaltyAccounts(accounts=var_31)
    assert isinstance(var_32, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_32.accounts).__module__}.{type(var_32.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_32.awarded_transactions == set()
    var_33 = "Invalid unit price."
    assert var_33 == "Invalid unit price."
    var_32.award_points(email=var_33, transaction=(-933, -2119))
    var_35 = loyalty_.LoyaltyAccounts(accounts=var_31)
    assert isinstance(var_35, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_35.accounts).__module__}.{type(var_35.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_35.awarded_transactions == set()
    var_36 = loyalty_.LoyaltyAccounts(accounts=var_31)
    assert isinstance(var_36, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_36.accounts).__module__}.{type(var_36.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_36.awarded_transactions == set()


def test_12():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "Invalid unit price."
    assert var_2 == "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_4, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_4.accounts).__module__}.{type(var_4.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_4.awarded_transactions == set()
    var_5 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_5).__module__}.{type(var_5).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_5.customers == {}
    var_6 = loyalty_.LoyaltyAccounts(accounts=var_5)
    assert isinstance(var_6, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_6.accounts).__module__}.{type(var_6.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_6.awarded_transactions == set()
    var_7 = "Invalid unit price."
    assert var_7 == "Invalid unit price."
    var_6.award_points(email=var_7, transaction=(-933, -2119))
    var_9 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_9, loyalty_.LoyaltyAccounts)
    assert var_9.accounts == b"\t\x9b\x051"
    assert var_9.awarded_transactions == set()
    var_10 = loyalty_.LoyaltyAccounts(accounts=var_5)
    assert isinstance(var_10, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_10.accounts).__module__}.{type(var_10.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_10.awarded_transactions == set()
    var_11 = abs
    var_12 = loyalty_.LoyaltyAccounts(accounts=var_11)
    assert isinstance(var_12, loyalty_.LoyaltyAccounts)
    assert var_12.awarded_transactions == set()
    var_13 = loyalty_.LoyaltyAccounts(accounts=var_9)
    assert isinstance(var_13, loyalty_.LoyaltyAccounts)
    assert isinstance(var_13.accounts, loyalty_.LoyaltyAccounts)
    assert var_13.awarded_transactions == set()


def test_13():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "Invalid unit price."
    assert var_2 == "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_4, loyalty_.LoyaltyAccounts)
    assert var_4.accounts == b"\t\x9b\x051"
    assert var_4.awarded_transactions == set()
    var_5 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_5, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_5.accounts).__module__}.{type(var_5.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_5.awarded_transactions == set()
    var_6 = loyalty_.LoyaltyAccounts(accounts=None)
    assert isinstance(var_6, loyalty_.LoyaltyAccounts)
    assert var_6.accounts is None
    assert var_6.awarded_transactions == set()


def test_14():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "Invalid unit price."
    assert var_2 == "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_4, loyalty_.LoyaltyAccounts)
    assert var_4.accounts == b"\t\x9b\x051"
    assert var_4.awarded_transactions == set()
    var_5 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_5, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_5.accounts).__module__}.{type(var_5.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_5.awarded_transactions == set()
    var_6 = abs
    var_7 = loyalty_.LoyaltyAccounts(accounts=var_6)
    assert isinstance(var_7, loyalty_.LoyaltyAccounts)
    assert var_7.awarded_transactions == set()
    var_8 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_8, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_8.accounts).__module__}.{type(var_8.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.awarded_transactions == set()


def test_15():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "Invalid unit price."
    assert var_2 == "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_4, loyalty_.LoyaltyAccounts)
    assert var_4.accounts == b"\t\x9b\x051"
    assert var_4.awarded_transactions == set()
    var_5 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_5, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_5.accounts).__module__}.{type(var_5.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_5.awarded_transactions == set()
    var_6 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_6).__module__}.{type(var_6).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_6.customers == {}
    var_7 = loyalty_.LoyaltyAccounts(accounts=var_6)
    assert isinstance(var_7, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_7.accounts).__module__}.{type(var_7.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_7.awarded_transactions == set()
    var_8 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_8).__module__}.{type(var_8).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.customers == {}
    var_9 = loyalty_.LoyaltyAccounts(accounts=var_8)
    assert isinstance(var_9, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_9.accounts).__module__}.{type(var_9.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_9.awarded_transactions == set()
    var_10 = "Invalid unit price."
    assert var_10 == "Invalid unit price."
    var_9.award_points(email=var_10, transaction=(-933, -2119))
    var_12 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_12, loyalty_.LoyaltyAccounts)
    assert var_12.accounts == b"\t\x9b\x051"
    assert var_12.awarded_transactions == set()
    var_13 = loyalty_.LoyaltyAccounts(accounts=var_8)
    assert isinstance(var_13, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_13.accounts).__module__}.{type(var_13.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_13.awarded_transactions == set()
    var_14 = abs
    var_15 = loyalty_.LoyaltyAccounts(accounts=var_14)
    assert isinstance(var_15, loyalty_.LoyaltyAccounts)
    assert var_15.awarded_transactions == set()
    var_16 = loyalty_.LoyaltyAccounts(accounts=var_8)
    assert isinstance(var_16, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_16.accounts).__module__}.{type(var_16.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_16.awarded_transactions == set()
    var_17 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_17).__module__}.{type(var_17).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_17.customers == {}
    var_18 = loyalty_.LoyaltyAccounts(accounts=var_17)
    assert isinstance(var_18, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_18.accounts).__module__}.{type(var_18.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_18.awarded_transactions == set()
    var_19 = "unit price5Quantity must be a positive integer."
    assert var_19 == "unit price5Quantity must be a positive integer."
    var_20 = "max_stock4Invalid weight.4Incorrect password. "
    assert var_20 == "max_stock4Invalid weight.4Incorrect password. "
    var_21 = "payment_method"
    assert var_21 == "payment_method"
    var_22 = var_17.update_customer(
        email=var_20,
        current_password=-2759,
        new_name=var_19,
        new_email=None,
        new_phone=var_21,
        new_password=True,
    )
    var_23 = var_18.award_points(email=var_19, transaction=var_22)
    var_18.award_points(email=var_19, transaction=var_23)
    var_25 = loyalty_.LoyaltyAccounts(accounts=var_17)
    assert isinstance(var_25, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_25.accounts).__module__}.{type(var_25.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_25.awarded_transactions == set()
    var_26 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_26).__module__}.{type(var_26).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_26.customers == {}
    var_27 = loyalty_.LoyaltyAccounts(accounts=var_26)
    assert isinstance(var_27, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_27.accounts).__module__}.{type(var_27.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_27.awarded_transactions == set()
    var_28 = "Invalid unit price."
    assert var_28 == "Invalid unit price."
    var_27.award_points(email=var_28, transaction=(-933, -2119))
    var_30 = loyalty_.LoyaltyAccounts(accounts=var_26)
    assert isinstance(var_30, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_30.accounts).__module__}.{type(var_30.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_30.awarded_transactions == set()
    var_31 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_31).__module__}.{type(var_31).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_31.customers == {}
    var_32 = loyalty_.LoyaltyAccounts(accounts=var_31)
    assert isinstance(var_32, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_32.accounts).__module__}.{type(var_32.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_32.awarded_transactions == set()
    var_33 = "unit price5Quantity must be a positive integer."
    assert var_33 == "unit price5Quantity must be a positive integer."
    var_34 = "max_stock4Invalid weight.4Incorrect password. "
    assert var_34 == "max_stock4Invalid weight.4Incorrect password. "
    var_35 = "payment_method"
    assert var_35 == "payment_method"
    var_36 = var_31.update_customer(
        email=var_34,
        current_password=-2759,
        new_name=var_33,
        new_email=None,
        new_phone=var_35,
        new_password=True,
    )
    var_37 = var_32.award_points(email=var_33, transaction=var_36)
    var_32.award_points(email=var_33, transaction=var_37)
    var_39 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_39, loyalty_.LoyaltyAccounts)
    assert var_39.accounts == b"\t\x9b\x051"
    assert var_39.awarded_transactions == set()
    var_40 = loyalty_.LoyaltyAccounts(accounts=var_5)
    assert isinstance(var_40, loyalty_.LoyaltyAccounts)
    assert isinstance(var_40.accounts, loyalty_.LoyaltyAccounts)
    assert var_40.awarded_transactions == set()


def test_16():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "Invalid unit price."
    assert var_2 == "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_4).__module__}.{type(var_4).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_4.customers == {}
    var_5 = loyalty_.LoyaltyAccounts(accounts=var_4)
    assert isinstance(var_5, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_5.accounts).__module__}.{type(var_5.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_5.awarded_transactions == set()
    var_6 = "unit price5Quantity must be a positive integer."
    assert var_6 == "unit price5Quantity must be a positive integer."
    var_7 = "max_stock4Invalid weight.4Incorrect password. "
    assert var_7 == "max_stock4Invalid weight.4Incorrect password. "
    var_8 = "payment_method"
    assert var_8 == "payment_method"
    var_9 = var_4.update_customer(
        email=var_7,
        current_password=-2759,
        new_name=var_6,
        new_email=None,
        new_phone=var_8,
        new_password=True,
    )
    var_10 = var_5.award_points(email=var_6, transaction=var_9)
    var_5.award_points(email=var_6, transaction=var_10)
    var_12 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_12).__module__}.{type(var_12).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_12.customers == {}
    var_13 = loyalty_.LoyaltyAccounts(accounts=var_12)
    assert isinstance(var_13, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_13.accounts).__module__}.{type(var_13.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_13.awarded_transactions == set()
    var_14 = "Invalid unit price."
    assert var_14 == "Invalid unit price."
    var_13.award_points(email=var_14, transaction=(-933, -2119))
    var_16 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_16, loyalty_.LoyaltyAccounts)
    assert var_16.accounts == b"\t\x9b\x051"
    assert var_16.awarded_transactions == set()
    var_17 = loyalty_.LoyaltyAccounts(accounts=var_12)
    assert isinstance(var_17, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_17.accounts).__module__}.{type(var_17.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_17.awarded_transactions == set()
    var_18 = loyalty_.LoyaltyAccounts(accounts=None)
    assert isinstance(var_18, loyalty_.LoyaltyAccounts)
    assert var_18.accounts is None
    assert var_18.awarded_transactions == set()
    var_19 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_19).__module__}.{type(var_19).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_19.customers == {}
    var_20 = loyalty_.LoyaltyAccounts(accounts=var_19)
    assert isinstance(var_20, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_20.accounts).__module__}.{type(var_20.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_20.awarded_transactions == set()
    var_21 = "Invalid unit price."
    assert var_21 == "Invalid unit price."
    var_20.award_points(email=var_21, transaction=(-933, -2119))
    var_23 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_23, loyalty_.LoyaltyAccounts)
    assert var_23.accounts == b"\t\x9b\x051"
    assert var_23.awarded_transactions == set()
    var_24 = loyalty_.LoyaltyAccounts(accounts=var_19)
    assert isinstance(var_24, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_24.accounts).__module__}.{type(var_24.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_24.awarded_transactions == set()
    var_25 = abs
    var_26 = loyalty_.LoyaltyAccounts(accounts=var_25)
    assert isinstance(var_26, loyalty_.LoyaltyAccounts)
    assert var_26.awarded_transactions == set()
    var_27 = loyalty_.LoyaltyAccounts(accounts=var_19)
    assert isinstance(var_27, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_27.accounts).__module__}.{type(var_27.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_27.awarded_transactions == set()
    var_28 = loyalty_.LoyaltyAccounts(accounts=set())
    assert isinstance(var_28, loyalty_.LoyaltyAccounts)
    assert var_28.accounts == set()
    assert var_28.awarded_transactions == set()


def test_17():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "Invalid unit price."
    assert var_2 == "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_4, loyalty_.LoyaltyAccounts)
    assert var_4.accounts == b"\t\x9b\x051"
    assert var_4.awarded_transactions == set()
    var_5 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_5, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_5.accounts).__module__}.{type(var_5.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_5.awarded_transactions == set()
    var_6 = loyalty_.LoyaltyAccounts(accounts=None)
    assert isinstance(var_6, loyalty_.LoyaltyAccounts)
    assert var_6.accounts is None
    assert var_6.awarded_transactions == set()
    var_7 = abs
    var_8 = loyalty_.LoyaltyAccounts(accounts=var_7)
    assert isinstance(var_8, loyalty_.LoyaltyAccounts)
    assert var_8.awarded_transactions == set()
    var_9 = loyalty_.LoyaltyAccounts(accounts=var_6)
    assert isinstance(var_9, loyalty_.LoyaltyAccounts)
    assert isinstance(var_9.accounts, loyalty_.LoyaltyAccounts)
    assert var_9.awarded_transactions == set()


def test_18():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "Invalid unit price."
    assert var_2 == "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_4, loyalty_.LoyaltyAccounts)
    assert var_4.accounts == b"\t\x9b\x051"
    assert var_4.awarded_transactions == set()
    var_5 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_5, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_5.accounts).__module__}.{type(var_5.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_5.awarded_transactions == set()
    var_6 = abs
    var_7 = loyalty_.LoyaltyAccounts(accounts=var_6)
    assert isinstance(var_7, loyalty_.LoyaltyAccounts)
    assert var_7.awarded_transactions == set()
    var_8 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_8, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_8.accounts).__module__}.{type(var_8.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.awarded_transactions == set()
    var_9 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_9).__module__}.{type(var_9).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_9.customers == {}
    var_10 = loyalty_.LoyaltyAccounts(accounts=var_9)
    assert isinstance(var_10, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_10.accounts).__module__}.{type(var_10.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_10.awarded_transactions == set()
    var_11 = "Invalid unit price."
    assert var_11 == "Invalid unit price."
    var_10.award_points(email=var_11, transaction=(-933, -2119))
    var_13 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_13).__module__}.{type(var_13).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_13.customers == {}
    var_14 = loyalty_.LoyaltyAccounts(accounts=var_13)
    assert isinstance(var_14, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_14.accounts).__module__}.{type(var_14.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_14.awarded_transactions == set()
    var_15 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_15).__module__}.{type(var_15).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_15.customers == {}
    var_16 = loyalty_.LoyaltyAccounts(accounts=var_15)
    assert isinstance(var_16, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_16.accounts).__module__}.{type(var_16.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_16.awarded_transactions == set()
    var_17 = "Invalid unit price."
    assert var_17 == "Invalid unit price."
    var_16.award_points(email=var_17, transaction=(-933, -2119))
    var_19 = loyalty_.LoyaltyAccounts(accounts=var_15)
    assert isinstance(var_19, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_19.accounts).__module__}.{type(var_19.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_19.awarded_transactions == set()
    var_20 = loyalty_.LoyaltyAccounts(accounts=var_15)
    assert isinstance(var_20, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_20.accounts).__module__}.{type(var_20.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_20.awarded_transactions == set()


def test_19():
    var_0 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_0, loyalty_.LoyaltyAccounts)
    assert var_0.accounts == b"\t\x9b\x051"
    assert var_0.awarded_transactions == set()
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_1 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_1).__module__}.{type(var_1).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.customers == {}
    var_2 = loyalty_.LoyaltyAccounts(accounts=var_1)
    assert isinstance(var_2, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_2.accounts).__module__}.{type(var_2.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_2.awarded_transactions == set()
    var_3 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_3, loyalty_.LoyaltyAccounts)
    assert var_3.accounts == b"\t\x9b\x051"
    assert var_3.awarded_transactions == set()
    var_4 = "}g"
    assert var_4 == "}g"
    var_5 = "Passwords do not match"
    assert var_5 == "Passwords do not match"
    var_6 = "\t"
    assert var_6 == "\t"
    var_7 = var_1.update_customer(
        email=var_5,
        current_password="jz2",
        new_name=var_4,
        new_email=var_6,
        new_phone={"", "Card details are required\n4\nProduct is unavailable."},
    )
    var_2.award_points(email=var_4, transaction=var_7)
    var_9 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_9).__module__}.{type(var_9).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_9.customers == {}
    var_10 = loyalty_.LoyaltyAccounts(accounts=var_9)
    assert isinstance(var_10, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_10.accounts).__module__}.{type(var_10.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_10.awarded_transactions == set()
    var_11 = "Invalid unit price."
    assert var_11 == "Invalid unit price."
    var_10.award_points(email=var_11, transaction=(-933, -2119))
    var_13 = loyalty_.LoyaltyAccounts(accounts=var_9)
    assert isinstance(var_13, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_13.accounts).__module__}.{type(var_13.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_13.awarded_transactions == set()
    var_14 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_14).__module__}.{type(var_14).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_14.customers == {}
    var_15 = loyalty_.LoyaltyAccounts(accounts=var_14)
    assert isinstance(var_15, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_15.accounts).__module__}.{type(var_15.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_15.awarded_transactions == set()
    var_16 = "unit price5Quantity must be a positive integer."
    assert var_16 == "unit price5Quantity must be a positive integer."
    var_17 = "max_stock4Invalid weight.4Incorrect password. "
    assert var_17 == "max_stock4Invalid weight.4Incorrect password. "
    var_18 = "payment_method"
    assert var_18 == "payment_method"
    var_19 = var_14.update_customer(
        email=var_17,
        current_password=-2759,
        new_name=var_16,
        new_email=None,
        new_phone=var_18,
        new_password=True,
    )
    var_20 = var_15.award_points(email=var_16, transaction=var_19)
    var_15.award_points(email=var_16, transaction=var_20)
    var_22 = loyalty_.LoyaltyAccounts(accounts=var_14)
    assert isinstance(var_22, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_22.accounts).__module__}.{type(var_22.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_22.awarded_transactions == set()
    var_23 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_23).__module__}.{type(var_23).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_23.customers == {}
    var_24 = loyalty_.LoyaltyAccounts(accounts=var_23)
    assert isinstance(var_24, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_24.accounts).__module__}.{type(var_24.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_24.awarded_transactions == set()
    var_25 = "Invalid unit price."
    assert var_25 == "Invalid unit price."
    var_24.award_points(email=var_25, transaction=(-933, -2119))
    var_27 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_27, loyalty_.LoyaltyAccounts)
    assert var_27.accounts == b"\t\x9b\x051"
    assert var_27.awarded_transactions == set()
    var_28 = loyalty_.LoyaltyAccounts(accounts=var_23)
    assert isinstance(var_28, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_28.accounts).__module__}.{type(var_28.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_28.awarded_transactions == set()
    var_29 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_29).__module__}.{type(var_29).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_29.customers == {}
    var_30 = loyalty_.LoyaltyAccounts(accounts=var_29)
    assert isinstance(var_30, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_30.accounts).__module__}.{type(var_30.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_30.awarded_transactions == set()
    var_31 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_31).__module__}.{type(var_31).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_31.customers == {}
    var_32 = loyalty_.LoyaltyAccounts(accounts=var_31)
    assert isinstance(var_32, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_32.accounts).__module__}.{type(var_32.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_32.awarded_transactions == set()
    var_33 = "Invalid unit price."
    assert var_33 == "Invalid unit price."
    var_32.award_points(email=var_33, transaction=(-933, -2119))
    var_35 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_35, loyalty_.LoyaltyAccounts)
    assert var_35.accounts == b"\t\x9b\x051"
    assert var_35.awarded_transactions == set()
    var_36 = loyalty_.LoyaltyAccounts(accounts=var_31)
    assert isinstance(var_36, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_36.accounts).__module__}.{type(var_36.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_36.awarded_transactions == set()
    var_37 = loyalty_.LoyaltyAccounts(accounts=None)
    assert isinstance(var_37, loyalty_.LoyaltyAccounts)
    assert var_37.accounts is None
    assert var_37.awarded_transactions == set()
    var_38 = loyalty_.LoyaltyAccounts(accounts=var_33)
    assert isinstance(var_38, loyalty_.LoyaltyAccounts)
    assert var_38.accounts == "Invalid unit price."
    assert var_38.awarded_transactions == set()


def test_20():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "unit price5Quantity must be a positive integer."
    assert var_2 == "unit price5Quantity must be a positive integer."
    var_3 = "max_stock4Invalid weight.4Incorrect password. "
    assert var_3 == "max_stock4Invalid weight.4Incorrect password. "
    var_4 = "payment_method"
    assert var_4 == "payment_method"
    var_5 = var_0.update_customer(
        email=var_3,
        current_password=-2759,
        new_name=var_2,
        new_email=None,
        new_phone=var_4,
        new_password=True,
    )
    var_6 = var_1.award_points(email=var_2, transaction=var_5)
    var_1.award_points(email=var_2, transaction=var_6)
    var_8 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_8, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_8.accounts).__module__}.{type(var_8.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.awarded_transactions == set()
    var_9 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_9).__module__}.{type(var_9).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_9.customers == {}
    var_10 = loyalty_.LoyaltyAccounts(accounts=var_9)
    assert isinstance(var_10, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_10.accounts).__module__}.{type(var_10.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_10.awarded_transactions == set()
    var_11 = "Invalid unit price."
    assert var_11 == "Invalid unit price."
    var_10.award_points(email=var_11, transaction=(-933, -2119))
    var_13 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_13, loyalty_.LoyaltyAccounts)
    assert var_13.accounts == b"\t\x9b\x051"
    assert var_13.awarded_transactions == set()
    var_14 = loyalty_.LoyaltyAccounts(accounts=var_9)
    assert isinstance(var_14, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_14.accounts).__module__}.{type(var_14.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_14.awarded_transactions == set()
    var_15 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_15).__module__}.{type(var_15).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_15.customers == {}
    var_16 = loyalty_.LoyaltyAccounts(accounts=var_15)
    assert isinstance(var_16, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_16.accounts).__module__}.{type(var_16.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_16.awarded_transactions == set()
    var_17 = "Invalid unit price."
    assert var_17 == "Invalid unit price."
    var_16.award_points(email=var_17, transaction=(-933, -2119))
    var_19 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_19).__module__}.{type(var_19).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_19.customers == {}
    var_20 = loyalty_.LoyaltyAccounts(accounts=var_19)
    assert isinstance(var_20, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_20.accounts).__module__}.{type(var_20.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_20.awarded_transactions == set()
    var_21 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_21).__module__}.{type(var_21).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_21.customers == {}
    var_22 = loyalty_.LoyaltyAccounts(accounts=var_21)
    assert isinstance(var_22, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_22.accounts).__module__}.{type(var_22.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_22.awarded_transactions == set()
    var_23 = "Invalid unit price."
    assert var_23 == "Invalid unit price."
    var_22.award_points(email=var_23, transaction=(-933, -2119))
    var_25 = loyalty_.LoyaltyAccounts(accounts=var_21)
    assert isinstance(var_25, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_25.accounts).__module__}.{type(var_25.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_25.awarded_transactions == set()
    var_26 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_26, loyalty_.LoyaltyAccounts)
    assert var_26.accounts == b"\t\x9b\x051"
    assert var_26.awarded_transactions == set()
    var_27 = loyalty_.LoyaltyAccounts(accounts=var_11)
    assert isinstance(var_27, loyalty_.LoyaltyAccounts)
    assert var_27.accounts == "Invalid unit price."
    assert var_27.awarded_transactions == set()


def test_21():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_2, loyalty_.LoyaltyAccounts)
    assert var_2.accounts == b"\t\x9b\x051"
    assert var_2.awarded_transactions == set()
    var_3 = "}g"
    assert var_3 == "}g"
    var_4 = "Passwords do not match"
    assert var_4 == "Passwords do not match"
    var_5 = "\t"
    assert var_5 == "\t"
    var_6 = var_0.update_customer(
        email=var_4,
        current_password="jz2",
        new_name=var_3,
        new_email=var_5,
        new_phone={"", "Card details are required\n4\nProduct is unavailable."},
    )
    var_1.award_points(email=var_3, transaction=var_6)
    var_8 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_8).__module__}.{type(var_8).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.customers == {}
    var_9 = loyalty_.LoyaltyAccounts(accounts=var_8)
    assert isinstance(var_9, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_9.accounts).__module__}.{type(var_9.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_9.awarded_transactions == set()
    var_10 = abs
    var_11 = loyalty_.LoyaltyAccounts(accounts=var_10)
    assert isinstance(var_11, loyalty_.LoyaltyAccounts)
    assert var_11.awarded_transactions == set()
    var_12 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_12).__module__}.{type(var_12).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_12.customers == {}
    var_13 = loyalty_.LoyaltyAccounts(accounts=var_12)
    assert isinstance(var_13, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_13.accounts).__module__}.{type(var_13.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_13.awarded_transactions == set()
    var_14 = "Invalid unit price."
    assert var_14 == "Invalid unit price."
    var_13.award_points(email=var_14, transaction=(-933, -2119))
    var_16 = loyalty_.LoyaltyAccounts(accounts=var_4)
    assert isinstance(var_16, loyalty_.LoyaltyAccounts)
    assert var_16.accounts == "Passwords do not match"
    assert var_16.awarded_transactions == set()


def test_22():
    var_0 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_0, loyalty_.LoyaltyAccounts)
    assert var_0.accounts == b"\t\x9b\x051"
    assert var_0.awarded_transactions == set()
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_1 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_1).__module__}.{type(var_1).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.customers == {}
    var_2 = loyalty_.LoyaltyAccounts(accounts=var_1)
    assert isinstance(var_2, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_2.accounts).__module__}.{type(var_2.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_2.awarded_transactions == set()
    var_3 = "unit price5Quantity must be a positive integer."
    assert var_3 == "unit price5Quantity must be a positive integer."
    var_4 = "max_stock4Invalid weight.4Incorrect password. "
    assert var_4 == "max_stock4Invalid weight.4Incorrect password. "
    var_5 = "payment_method"
    assert var_5 == "payment_method"
    var_6 = var_1.update_customer(
        email=var_4,
        current_password=-2759,
        new_name=var_3,
        new_email=None,
        new_phone=var_5,
        new_password=True,
    )
    var_7 = var_2.award_points(email=var_3, transaction=var_6)
    var_2.award_points(email=var_3, transaction=var_7)
    var_9 = loyalty_.LoyaltyAccounts(accounts=var_1)
    assert isinstance(var_9, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_9.accounts).__module__}.{type(var_9.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_9.awarded_transactions == set()
    var_10 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_10).__module__}.{type(var_10).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_10.customers == {}
    var_11 = loyalty_.LoyaltyAccounts(accounts=var_10)
    assert isinstance(var_11, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_11.accounts).__module__}.{type(var_11.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_11.awarded_transactions == set()
    var_12 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_12, loyalty_.LoyaltyAccounts)
    assert var_12.accounts == b"\t\x9b\x051"
    assert var_12.awarded_transactions == set()
    var_13 = "}g"
    assert var_13 == "}g"
    var_14 = "Passwords do not match"
    assert var_14 == "Passwords do not match"
    var_15 = "\t"
    assert var_15 == "\t"
    var_16 = var_10.update_customer(
        email=var_14,
        current_password="jz2",
        new_name=var_13,
        new_email=var_15,
        new_phone={"", "Card details are required\n4\nProduct is unavailable."},
    )
    var_11.award_points(email=var_13, transaction=var_16)
    var_18 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_18).__module__}.{type(var_18).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_18.customers == {}
    var_19 = loyalty_.LoyaltyAccounts(accounts=var_18)
    assert isinstance(var_19, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_19.accounts).__module__}.{type(var_19.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_19.awarded_transactions == set()
    var_20 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_20).__module__}.{type(var_20).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_20.customers == {}
    var_21 = loyalty_.LoyaltyAccounts(accounts=var_20)
    assert isinstance(var_21, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_21.accounts).__module__}.{type(var_21.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_21.awarded_transactions == set()
    var_22 = "Invalid unit price."
    assert var_22 == "Invalid unit price."
    var_21.award_points(email=var_22, transaction=(-933, -2119))
    var_24 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_24, loyalty_.LoyaltyAccounts)
    assert var_24.accounts == b"\t\x9b\x051"
    assert var_24.awarded_transactions == set()
    var_25 = loyalty_.LoyaltyAccounts(accounts=var_20)
    assert isinstance(var_25, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_25.accounts).__module__}.{type(var_25.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_25.awarded_transactions == set()
    var_26 = loyalty_.LoyaltyAccounts(accounts=None)
    assert isinstance(var_26, loyalty_.LoyaltyAccounts)
    assert var_26.accounts is None
    assert var_26.awarded_transactions == set()
    var_27 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_27).__module__}.{type(var_27).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_27.customers == {}
    var_28 = loyalty_.LoyaltyAccounts(accounts=var_27)
    assert isinstance(var_28, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_28.accounts).__module__}.{type(var_28.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_28.awarded_transactions == set()
    var_29 = "Invalid unit price."
    assert var_29 == "Invalid unit price."
    var_28.award_points(email=var_29, transaction=(-933, -2119))
    var_31 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_31, loyalty_.LoyaltyAccounts)
    assert var_31.accounts == b"\t\x9b\x051"
    assert var_31.awarded_transactions == set()
    var_32 = loyalty_.LoyaltyAccounts(accounts=var_27)
    assert isinstance(var_32, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_32.accounts).__module__}.{type(var_32.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_32.awarded_transactions == set()
    var_33 = abs
    var_34 = loyalty_.LoyaltyAccounts(accounts=var_33)
    assert isinstance(var_34, loyalty_.LoyaltyAccounts)
    assert var_34.awarded_transactions == set()
    var_35 = loyalty_.LoyaltyAccounts(accounts=var_27)
    assert isinstance(var_35, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_35.accounts).__module__}.{type(var_35.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_35.awarded_transactions == set()
    var_36 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_36).__module__}.{type(var_36).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_36.customers == {}
    var_37 = loyalty_.LoyaltyAccounts(accounts=var_36)
    assert isinstance(var_37, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_37.accounts).__module__}.{type(var_37.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_37.awarded_transactions == set()
    var_38 = "unit price5Quantity must be a positive integer."
    assert var_38 == "unit price5Quantity must be a positive integer."
    var_39 = "max_stock4Invalid weight.4Incorrect password. "
    assert var_39 == "max_stock4Invalid weight.4Incorrect password. "
    var_40 = "payment_method"
    assert var_40 == "payment_method"
    var_41 = var_36.update_customer(
        email=var_39,
        current_password=-2759,
        new_name=var_38,
        new_email=None,
        new_phone=var_40,
        new_password=True,
    )
    var_42 = var_37.award_points(email=var_38, transaction=var_41)
    var_37.award_points(email=var_38, transaction=var_42)
    var_44 = loyalty_.LoyaltyAccounts(accounts={False, 22, 1551.82})
    assert isinstance(var_44, loyalty_.LoyaltyAccounts)
    assert var_44.accounts == {False, 22, 1551.82}
    assert var_44.awarded_transactions == set()


def test_23():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "Invalid unit price."
    assert var_2 == "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_4, loyalty_.LoyaltyAccounts)
    assert var_4.accounts == b"\t\x9b\x051"
    assert var_4.awarded_transactions == set()
    var_5 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_5, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_5.accounts).__module__}.{type(var_5.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_5.awarded_transactions == set()
    var_6 = abs
    var_7 = loyalty_.LoyaltyAccounts(accounts=var_6)
    assert isinstance(var_7, loyalty_.LoyaltyAccounts)
    assert var_7.awarded_transactions == set()
    var_8 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_8, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_8.accounts).__module__}.{type(var_8.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.awarded_transactions == set()
    var_9 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_9).__module__}.{type(var_9).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_9.customers == {}
    var_10 = loyalty_.LoyaltyAccounts(accounts=var_9)
    assert isinstance(var_10, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_10.accounts).__module__}.{type(var_10.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_10.awarded_transactions == set()
    var_11 = "Invalid unit price."
    assert var_11 == "Invalid unit price."
    var_10.award_points(email=var_11, transaction=(-933, -2119))
    var_13 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_13, loyalty_.LoyaltyAccounts)
    assert var_13.accounts == b"\t\x9b\x051"
    assert var_13.awarded_transactions == set()
    var_14 = loyalty_.LoyaltyAccounts(accounts=var_9)
    assert isinstance(var_14, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_14.accounts).__module__}.{type(var_14.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_14.awarded_transactions == set()
    var_15 = loyalty_.LoyaltyAccounts(accounts=None)
    assert isinstance(var_15, loyalty_.LoyaltyAccounts)
    assert var_15.accounts is None
    assert var_15.awarded_transactions == set()
    var_16 = abs
    var_17 = loyalty_.LoyaltyAccounts(accounts=var_16)
    assert isinstance(var_17, loyalty_.LoyaltyAccounts)
    assert var_17.awarded_transactions == set()
    var_18 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_18, loyalty_.LoyaltyAccounts)
    assert var_18.accounts == b"\t\x9b\x051"
    assert var_18.awarded_transactions == set()
    var_19 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_19).__module__}.{type(var_19).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_19.customers == {}
    var_20 = loyalty_.LoyaltyAccounts(accounts=var_19)
    assert isinstance(var_20, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_20.accounts).__module__}.{type(var_20.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_20.awarded_transactions == set()


def test_24():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "Invalid unit price."
    assert var_2 == "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_4, loyalty_.LoyaltyAccounts)
    assert var_4.accounts == b"\t\x9b\x051"
    assert var_4.awarded_transactions == set()
    var_5 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_5, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_5.accounts).__module__}.{type(var_5.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_5.awarded_transactions == set()
    var_6 = loyalty_.LoyaltyAccounts(accounts=None)
    assert isinstance(var_6, loyalty_.LoyaltyAccounts)
    assert var_6.accounts is None
    assert var_6.awarded_transactions == set()
    var_7 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_7, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_7.accounts).__module__}.{type(var_7.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_7.awarded_transactions == set()


def test_25():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "Invalid unit price."
    assert var_2 == "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_4, loyalty_.LoyaltyAccounts)
    assert var_4.accounts == b"\t\x9b\x051"
    assert var_4.awarded_transactions == set()
    var_5 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_5, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_5.accounts).__module__}.{type(var_5.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_5.awarded_transactions == set()
    var_6 = loyalty_.LoyaltyAccounts(accounts=None)
    assert isinstance(var_6, loyalty_.LoyaltyAccounts)
    assert var_6.accounts is None
    assert var_6.awarded_transactions == set()
    var_7 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_7, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_7.accounts).__module__}.{type(var_7.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_7.awarded_transactions == set()
    var_8 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_8).__module__}.{type(var_8).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.customers == {}
    var_9 = loyalty_.LoyaltyAccounts(accounts=var_8)
    assert isinstance(var_9, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_9.accounts).__module__}.{type(var_9.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_9.awarded_transactions == set()
    var_10 = "Invalid unit price."
    assert var_10 == "Invalid unit price."
    var_9.award_points(email=var_10, transaction=(-933, -2119))
    var_12 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_12, loyalty_.LoyaltyAccounts)
    assert var_12.accounts == b"\t\x9b\x051"
    assert var_12.awarded_transactions == set()
    var_13 = loyalty_.LoyaltyAccounts(accounts=var_8)
    assert isinstance(var_13, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_13.accounts).__module__}.{type(var_13.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_13.awarded_transactions == set()
    var_14 = abs
    var_15 = loyalty_.LoyaltyAccounts(accounts=var_14)
    assert isinstance(var_15, loyalty_.LoyaltyAccounts)
    assert var_15.awarded_transactions == set()
    var_16 = loyalty_.LoyaltyAccounts(accounts=var_8)
    assert isinstance(var_16, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_16.accounts).__module__}.{type(var_16.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_16.awarded_transactions == set()
    var_17 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_17).__module__}.{type(var_17).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_17.customers == {}
    var_18 = loyalty_.LoyaltyAccounts(accounts=var_17)
    assert isinstance(var_18, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_18.accounts).__module__}.{type(var_18.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_18.awarded_transactions == set()
    var_19 = "Invalid unit price."
    assert var_19 == "Invalid unit price."
    var_18.award_points(email=var_19, transaction=(-933, -2119))
    var_21 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_21, loyalty_.LoyaltyAccounts)
    assert var_21.accounts == b"\t\x9b\x051"
    assert var_21.awarded_transactions == set()
    var_22 = loyalty_.LoyaltyAccounts(accounts=var_17)
    assert isinstance(var_22, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_22.accounts).__module__}.{type(var_22.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_22.awarded_transactions == set()
    var_23 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_23).__module__}.{type(var_23).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_23.customers == {}
    var_24 = loyalty_.LoyaltyAccounts(accounts=var_23)
    assert isinstance(var_24, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_24.accounts).__module__}.{type(var_24.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_24.awarded_transactions == set()
    var_25 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_25).__module__}.{type(var_25).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_25.customers == {}
    var_26 = loyalty_.LoyaltyAccounts(accounts=var_25)
    assert isinstance(var_26, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_26.accounts).__module__}.{type(var_26.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_26.awarded_transactions == set()
    var_27 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_27, loyalty_.LoyaltyAccounts)
    assert var_27.accounts == b"\t\x9b\x051"
    assert var_27.awarded_transactions == set()
    var_28 = "}g"
    assert var_28 == "}g"
    var_29 = "Passwords do not match"
    assert var_29 == "Passwords do not match"
    var_30 = "\t"
    assert var_30 == "\t"
    var_31 = var_25.update_customer(
        email=var_29,
        current_password="jz2",
        new_name=var_28,
        new_email=var_30,
        new_phone={"", "Card details are required\n4\nProduct is unavailable."},
    )
    var_26.award_points(email=var_28, transaction=var_31)
    var_33 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_33).__module__}.{type(var_33).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_33.customers == {}
    var_34 = loyalty_.LoyaltyAccounts(accounts=var_33)
    assert isinstance(var_34, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_34.accounts).__module__}.{type(var_34.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_34.awarded_transactions == set()
    var_35 = "Invalid unit price."
    assert var_35 == "Invalid unit price."
    var_34.award_points(email=var_35, transaction=(-933, -2119))
    var_37 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_37, loyalty_.LoyaltyAccounts)
    assert var_37.accounts == b"\t\x9b\x051"
    assert var_37.awarded_transactions == set()
    var_38 = loyalty_.LoyaltyAccounts(accounts=var_33)
    assert isinstance(var_38, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_38.accounts).__module__}.{type(var_38.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_38.awarded_transactions == set()
    var_39 = loyalty_.LoyaltyAccounts(accounts=None)
    assert isinstance(var_39, loyalty_.LoyaltyAccounts)
    assert var_39.accounts is None
    assert var_39.awarded_transactions == set()
    var_40 = abs
    var_41 = loyalty_.LoyaltyAccounts(accounts=var_40)
    assert isinstance(var_41, loyalty_.LoyaltyAccounts)
    assert var_41.awarded_transactions == set()
    var_42 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_42).__module__}.{type(var_42).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_42.customers == {}
    var_43 = loyalty_.LoyaltyAccounts(accounts=var_42)
    assert isinstance(var_43, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_43.accounts).__module__}.{type(var_43.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_43.awarded_transactions == set()
    var_44 = "Invalid unit price."
    assert var_44 == "Invalid unit price."
    var_43.award_points(email=var_44, transaction=(-933, -2119))
    var_46 = loyalty_.LoyaltyAccounts(accounts=var_16)
    assert isinstance(var_46, loyalty_.LoyaltyAccounts)
    assert isinstance(var_46.accounts, loyalty_.LoyaltyAccounts)
    assert var_46.awarded_transactions == set()


def test_26():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "Invalid unit price."
    assert var_2 == "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_4, loyalty_.LoyaltyAccounts)
    assert var_4.accounts == b"\t\x9b\x051"
    assert var_4.awarded_transactions == set()
    var_5 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_5, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_5.accounts).__module__}.{type(var_5.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_5.awarded_transactions == set()
    var_6 = loyalty_.LoyaltyAccounts(accounts=None)
    assert isinstance(var_6, loyalty_.LoyaltyAccounts)
    assert var_6.accounts is None
    assert var_6.awarded_transactions == set()
    var_7 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_7, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_7.accounts).__module__}.{type(var_7.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_7.awarded_transactions == set()
    var_8 = abs
    var_9 = loyalty_.LoyaltyAccounts(accounts=var_8)
    assert isinstance(var_9, loyalty_.LoyaltyAccounts)
    assert var_9.awarded_transactions == set()
    var_10 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_10).__module__}.{type(var_10).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_10.customers == {}
    var_11 = loyalty_.LoyaltyAccounts(accounts=var_10)
    assert isinstance(var_11, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_11.accounts).__module__}.{type(var_11.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_11.awarded_transactions == set()
    var_12 = "Invalid unit price."
    assert var_12 == "Invalid unit price."
    var_11.award_points(email=var_12, transaction=(-933, -2119))
    var_14 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_14, loyalty_.LoyaltyAccounts)
    assert var_14.accounts == b"\t\x9b\x051"
    assert var_14.awarded_transactions == set()
    var_15 = loyalty_.LoyaltyAccounts(accounts=var_10)
    assert isinstance(var_15, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_15.accounts).__module__}.{type(var_15.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_15.awarded_transactions == set()
    var_16 = abs
    var_17 = loyalty_.LoyaltyAccounts(accounts=var_16)
    assert isinstance(var_17, loyalty_.LoyaltyAccounts)
    assert var_17.awarded_transactions == set()
    var_18 = loyalty_.LoyaltyAccounts(accounts=var_10)
    assert isinstance(var_18, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_18.accounts).__module__}.{type(var_18.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_18.awarded_transactions == set()
    var_19 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_19).__module__}.{type(var_19).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_19.customers == {}
    var_20 = loyalty_.LoyaltyAccounts(accounts=var_19)
    assert isinstance(var_20, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_20.accounts).__module__}.{type(var_20.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_20.awarded_transactions == set()
    var_21 = "unit price5Quantity must be a positive integer."
    assert var_21 == "unit price5Quantity must be a positive integer."
    var_22 = "max_stock4Invalid weight.4Incorrect password. "
    assert var_22 == "max_stock4Invalid weight.4Incorrect password. "
    var_23 = "payment_method"
    assert var_23 == "payment_method"
    var_24 = var_19.update_customer(
        email=var_22,
        current_password=-2759,
        new_name=var_21,
        new_email=None,
        new_phone=var_23,
        new_password=True,
    )
    var_25 = var_20.award_points(email=var_21, transaction=var_24)
    var_20.award_points(email=var_21, transaction=var_25)
    var_27 = loyalty_.LoyaltyAccounts(accounts=var_19)
    assert isinstance(var_27, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_27.accounts).__module__}.{type(var_27.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_27.awarded_transactions == set()
    var_28 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_28).__module__}.{type(var_28).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_28.customers == {}
    var_29 = loyalty_.LoyaltyAccounts(accounts=var_28)
    assert isinstance(var_29, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_29.accounts).__module__}.{type(var_29.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_29.awarded_transactions == set()
    var_30 = "unit price5Quantity must be a positive integer."
    assert var_30 == "unit price5Quantity must be a positive integer."
    var_31 = "max_stock4Invalid weight.4Incorrect password. "
    assert var_31 == "max_stock4Invalid weight.4Incorrect password. "
    var_32 = "payment_method"
    assert var_32 == "payment_method"
    var_33 = var_28.update_customer(
        email=var_31,
        current_password=-2759,
        new_name=var_30,
        new_email=None,
        new_phone=var_32,
        new_password=True,
    )
    var_34 = var_29.award_points(email=var_30, transaction=var_33)
    var_29.award_points(email=var_30, transaction=var_34)
    var_36 = "Duplicate barcode in removal request..email.phone"
    assert var_36 == "Duplicate barcode in removal request..email.phone"
    var_5.award_points(email=var_36, transaction=var_8)


def test_27():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_2, loyalty_.LoyaltyAccounts)
    assert var_2.accounts == b"\t\x9b\x051"
    assert var_2.awarded_transactions == set()
    var_3 = "}g"
    assert var_3 == "}g"
    var_4 = "Passwords do not match"
    assert var_4 == "Passwords do not match"
    var_5 = "\t"
    assert var_5 == "\t"
    var_6 = var_0.update_customer(
        email=var_4,
        current_password="jz2",
        new_name=var_3,
        new_email=var_5,
        new_phone={"", "Card details are required\n4\nProduct is unavailable."},
    )
    var_1.award_points(email=var_3, transaction=var_6)
    var_8 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_8).__module__}.{type(var_8).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.customers == {}
    var_9 = loyalty_.LoyaltyAccounts(accounts=var_8)
    assert isinstance(var_9, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_9.accounts).__module__}.{type(var_9.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_9.awarded_transactions == set()
    var_10 = "Invalid unit price."
    assert var_10 == "Invalid unit price."
    var_9.award_points(email=var_10, transaction=(-933, -2119))
    var_12 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_12).__module__}.{type(var_12).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_12.customers == {}
    var_13 = loyalty_.LoyaltyAccounts(accounts=var_12)
    assert isinstance(var_13, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_13.accounts).__module__}.{type(var_13.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_13.awarded_transactions == set()
    var_14 = "Invalid unit price."
    assert var_14 == "Invalid unit price."
    var_13.award_points(email=var_14, transaction=(-933, -2119))
    var_16 = loyalty_.LoyaltyAccounts(accounts=var_12)
    assert isinstance(var_16, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_16.accounts).__module__}.{type(var_16.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_16.awarded_transactions == set()
    var_17 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_17).__module__}.{type(var_17).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_17.customers == {}
    var_18 = loyalty_.LoyaltyAccounts(accounts=var_17)
    assert isinstance(var_18, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_18.accounts).__module__}.{type(var_18.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_18.awarded_transactions == set()
    var_19 = "Invalid unit price."
    assert var_19 == "Invalid unit price."
    var_18.award_points(email=var_19, transaction=(-933, -2119))
    var_21 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_21, loyalty_.LoyaltyAccounts)
    assert var_21.accounts == b"\t\x9b\x051"
    assert var_21.awarded_transactions == set()
    var_22 = loyalty_.LoyaltyAccounts(accounts=var_17)
    assert isinstance(var_22, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_22.accounts).__module__}.{type(var_22.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_22.awarded_transactions == set()
    var_23 = loyalty_.LoyaltyAccounts(accounts=None)
    assert isinstance(var_23, loyalty_.LoyaltyAccounts)
    assert var_23.accounts is None
    assert var_23.awarded_transactions == set()
    var_24 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_24).__module__}.{type(var_24).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_24.customers == {}
    var_25 = loyalty_.LoyaltyAccounts(accounts=var_24)
    assert isinstance(var_25, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_25.accounts).__module__}.{type(var_25.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_25.awarded_transactions == set()
    var_26 = "Invalid unit price."
    assert var_26 == "Invalid unit price."
    var_25.award_points(email=var_26, transaction=(-933, -2119))
    var_28 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_28, loyalty_.LoyaltyAccounts)
    assert var_28.accounts == b"\t\x9b\x051"
    assert var_28.awarded_transactions == set()
    var_29 = loyalty_.LoyaltyAccounts(accounts=var_24)
    assert isinstance(var_29, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_29.accounts).__module__}.{type(var_29.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_29.awarded_transactions == set()
    var_30 = abs
    var_31 = loyalty_.LoyaltyAccounts(accounts=var_30)
    assert isinstance(var_31, loyalty_.LoyaltyAccounts)
    assert var_31.awarded_transactions == set()
    var_32 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_32).__module__}.{type(var_32).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_32.customers == {}
    var_33 = loyalty_.LoyaltyAccounts(accounts=var_32)
    assert isinstance(var_33, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_33.accounts).__module__}.{type(var_33.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_33.awarded_transactions == set()
    var_34 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_34).__module__}.{type(var_34).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_34.customers == {}
    var_35 = loyalty_.LoyaltyAccounts(accounts=var_34)
    assert isinstance(var_35, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_35.accounts).__module__}.{type(var_35.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_35.awarded_transactions == set()
    var_36 = "unit price5Quantity must be a positive integer."
    assert var_36 == "unit price5Quantity must be a positive integer."
    var_37 = "max_stock4Invalid weight.4Incorrect password. "
    assert var_37 == "max_stock4Invalid weight.4Incorrect password. "
    var_38 = "payment_method"
    assert var_38 == "payment_method"
    var_39 = var_34.update_customer(
        email=var_37,
        current_password=-2759,
        new_name=var_36,
        new_email=None,
        new_phone=var_38,
        new_password=True,
    )
    var_40 = var_35.award_points(email=var_36, transaction=var_39)
    var_35.award_points(email=var_36, transaction=var_40)
    var_42 = loyalty_.LoyaltyAccounts(accounts=var_40)
    assert isinstance(var_42, loyalty_.LoyaltyAccounts)
    assert var_42.accounts == (False, "Customer account not found")
    assert var_42.awarded_transactions == set()


def test_28():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "Invalid unit price."
    assert var_2 == "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_4, loyalty_.LoyaltyAccounts)
    assert var_4.accounts == b"\t\x9b\x051"
    assert var_4.awarded_transactions == set()
    var_5 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_5, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_5.accounts).__module__}.{type(var_5.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_5.awarded_transactions == set()
    var_6 = abs
    var_7 = loyalty_.LoyaltyAccounts(accounts=var_6)
    assert isinstance(var_7, loyalty_.LoyaltyAccounts)
    assert var_7.awarded_transactions == set()
    var_8 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_8, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_8.accounts).__module__}.{type(var_8.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.awarded_transactions == set()
    var_9 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_9).__module__}.{type(var_9).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_9.customers == {}
    var_10 = loyalty_.LoyaltyAccounts(accounts=var_9)
    assert isinstance(var_10, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_10.accounts).__module__}.{type(var_10.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_10.awarded_transactions == set()
    var_11 = "Invalid unit price."
    assert var_11 == "Invalid unit price."
    var_10.award_points(email=var_11, transaction=(-933, -2119))
    var_13 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_13, loyalty_.LoyaltyAccounts)
    assert var_13.accounts == b"\t\x9b\x051"
    assert var_13.awarded_transactions == set()
    var_14 = loyalty_.LoyaltyAccounts(accounts=var_9)
    assert isinstance(var_14, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_14.accounts).__module__}.{type(var_14.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_14.awarded_transactions == set()
    var_15 = loyalty_.LoyaltyAccounts(accounts=None)
    assert isinstance(var_15, loyalty_.LoyaltyAccounts)
    assert var_15.accounts is None
    assert var_15.awarded_transactions == set()
    var_16 = loyalty_.LoyaltyAccounts(accounts=var_9)
    assert isinstance(var_16, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_16.accounts).__module__}.{type(var_16.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_16.awarded_transactions == set()
    var_17 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_17).__module__}.{type(var_17).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_17.customers == {}
    var_18 = loyalty_.LoyaltyAccounts(accounts=var_17)
    assert isinstance(var_18, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_18.accounts).__module__}.{type(var_18.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_18.awarded_transactions == set()
    var_19 = "Invalid unit price."
    assert var_19 == "Invalid unit price."
    var_18.award_points(email=var_19, transaction=(-933, -2119))
    var_21 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_21, loyalty_.LoyaltyAccounts)
    assert var_21.accounts == b"\t\x9b\x051"
    assert var_21.awarded_transactions == set()
    var_22 = loyalty_.LoyaltyAccounts(accounts=var_17)
    assert isinstance(var_22, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_22.accounts).__module__}.{type(var_22.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_22.awarded_transactions == set()
    var_23 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_23).__module__}.{type(var_23).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_23.customers == {}
    var_24 = loyalty_.LoyaltyAccounts(accounts=var_23)
    assert isinstance(var_24, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_24.accounts).__module__}.{type(var_24.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_24.awarded_transactions == set()
    var_25 = "Invalid unit price."
    assert var_25 == "Invalid unit price."
    var_24.award_points(email=var_25, transaction=(-933, -2119))
    var_27 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_27, loyalty_.LoyaltyAccounts)
    assert var_27.accounts == b"\t\x9b\x051"
    assert var_27.awarded_transactions == set()
    var_28 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_28).__module__}.{type(var_28).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_28.customers == {}
    var_29 = loyalty_.LoyaltyAccounts(accounts=var_28)
    assert isinstance(var_29, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_29.accounts).__module__}.{type(var_29.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_29.awarded_transactions == set()
    var_30 = "Invalid unit price."
    assert var_30 == "Invalid unit price."
    var_29.award_points(email=var_30, transaction=(-933, -2119))
    var_32 = loyalty_.LoyaltyAccounts(accounts=var_28)
    assert isinstance(var_32, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_32.accounts).__module__}.{type(var_32.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_32.awarded_transactions == set()
    var_33 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_33).__module__}.{type(var_33).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_33.customers == {}
    var_34 = loyalty_.LoyaltyAccounts(accounts=var_33)
    assert isinstance(var_34, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_34.accounts).__module__}.{type(var_34.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_34.awarded_transactions == set()
    var_35 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_35, loyalty_.LoyaltyAccounts)
    assert var_35.accounts == b"\t\x9b\x051"
    assert var_35.awarded_transactions == set()
    var_36 = "}g"
    assert var_36 == "}g"
    var_37 = "Passwords do not match"
    assert var_37 == "Passwords do not match"
    var_38 = "\t"
    assert var_38 == "\t"
    var_39 = var_33.update_customer(
        email=var_37,
        current_password="jz2",
        new_name=var_36,
        new_email=var_38,
        new_phone={"", "Card details are required\n4\nProduct is unavailable."},
    )
    var_34.award_points(email=var_36, transaction=var_39)
    var_41 = loyalty_.LoyaltyAccounts(accounts=var_6)
    assert isinstance(var_41, loyalty_.LoyaltyAccounts)
    assert var_41.awarded_transactions == set()


def test_29():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_2, loyalty_.LoyaltyAccounts)
    assert var_2.accounts == b"\t\x9b\x051"
    assert var_2.awarded_transactions == set()
    var_3 = "}g"
    assert var_3 == "}g"
    var_4 = "Passwords do not match"
    assert var_4 == "Passwords do not match"
    var_5 = "\t"
    assert var_5 == "\t"
    var_6 = var_0.update_customer(
        email=var_4,
        current_password="jz2",
        new_name=var_3,
        new_email=var_5,
        new_phone={"", "Card details are required\n4\nProduct is unavailable."},
    )
    var_1.award_points(email=var_3, transaction=var_6)
    var_8 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_8).__module__}.{type(var_8).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.customers == {}
    var_9 = loyalty_.LoyaltyAccounts(accounts=var_8)
    assert isinstance(var_9, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_9.accounts).__module__}.{type(var_9.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_9.awarded_transactions == set()
    var_10 = "Invalid unit price."
    assert var_10 == "Invalid unit price."
    var_9.award_points(email=var_10, transaction=(-933, -2119))
    var_12 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_12, loyalty_.LoyaltyAccounts)
    assert var_12.accounts == b"\t\x9b\x051"
    assert var_12.awarded_transactions == set()
    var_13 = loyalty_.LoyaltyAccounts(accounts=var_8)
    assert isinstance(var_13, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_13.accounts).__module__}.{type(var_13.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_13.awarded_transactions == set()
    var_14 = loyalty_.LoyaltyAccounts(accounts=None)
    assert isinstance(var_14, loyalty_.LoyaltyAccounts)
    assert var_14.accounts is None
    assert var_14.awarded_transactions == set()
    var_15 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_15).__module__}.{type(var_15).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_15.customers == {}
    var_16 = loyalty_.LoyaltyAccounts(accounts=var_15)
    assert isinstance(var_16, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_16.accounts).__module__}.{type(var_16.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_16.awarded_transactions == set()
    var_17 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_17).__module__}.{type(var_17).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_17.customers == {}
    var_18 = loyalty_.LoyaltyAccounts(accounts=var_17)
    assert isinstance(var_18, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_18.accounts).__module__}.{type(var_18.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_18.awarded_transactions == set()
    var_19 = "Invalid unit price."
    assert var_19 == "Invalid unit price."
    var_18.award_points(email=var_19, transaction=(-933, -2119))
    var_21 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_21, loyalty_.LoyaltyAccounts)
    assert var_21.accounts == b"\t\x9b\x051"
    assert var_21.awarded_transactions == set()
    var_22 = loyalty_.LoyaltyAccounts(accounts=var_17)
    assert isinstance(var_22, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_22.accounts).__module__}.{type(var_22.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_22.awarded_transactions == set()
    var_23 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_23).__module__}.{type(var_23).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_23.customers == {}
    var_24 = loyalty_.LoyaltyAccounts(accounts=var_23)
    assert isinstance(var_24, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_24.accounts).__module__}.{type(var_24.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_24.awarded_transactions == set()
    var_25 = "Invalid unit price."
    assert var_25 == "Invalid unit price."
    var_24.award_points(email=var_25, transaction=(-933, -2119))
    var_27 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_27).__module__}.{type(var_27).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_27.customers == {}
    var_28 = loyalty_.LoyaltyAccounts(accounts=var_27)
    assert isinstance(var_28, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_28.accounts).__module__}.{type(var_28.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_28.awarded_transactions == set()
    var_29 = "Invalid unit price."
    assert var_29 == "Invalid unit price."
    var_28.award_points(email=var_29, transaction=(-933, -2119))
    var_31 = loyalty_.LoyaltyAccounts(accounts=var_27)
    assert isinstance(var_31, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_31.accounts).__module__}.{type(var_31.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_31.awarded_transactions == set()
    var_32 = abs
    var_33 = loyalty_.LoyaltyAccounts(accounts=var_32)
    assert isinstance(var_33, loyalty_.LoyaltyAccounts)
    assert var_33.awarded_transactions == set()
    var_34 = "pricing_type"
    assert var_34 == "pricing_type"
    var_1.award_points(email=var_34, transaction=[-1670.15, False])


def test_30():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "Invalid unit price."
    assert var_2 == "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_4, loyalty_.LoyaltyAccounts)
    assert var_4.accounts == b"\t\x9b\x051"
    assert var_4.awarded_transactions == set()
    var_5 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_5, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_5.accounts).__module__}.{type(var_5.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_5.awarded_transactions == set()
    var_6 = abs
    var_7 = loyalty_.LoyaltyAccounts(accounts=var_6)
    assert isinstance(var_7, loyalty_.LoyaltyAccounts)
    assert var_7.awarded_transactions == set()
    var_8 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_8, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_8.accounts).__module__}.{type(var_8.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.awarded_transactions == set()
    var_9 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_9).__module__}.{type(var_9).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_9.customers == {}
    var_10 = loyalty_.LoyaltyAccounts(accounts=var_9)
    assert isinstance(var_10, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_10.accounts).__module__}.{type(var_10.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_10.awarded_transactions == set()
    var_11 = "Invalid unit price."
    assert var_11 == "Invalid unit price."
    var_10.award_points(email=var_11, transaction=(-933, -2119))
    var_13 = loyalty_.LoyaltyAccounts(accounts=var_9)
    assert isinstance(var_13, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_13.accounts).__module__}.{type(var_13.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_13.awarded_transactions == set()
    var_14 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_14).__module__}.{type(var_14).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_14.customers == {}
    var_15 = loyalty_.LoyaltyAccounts(accounts=var_14)
    assert isinstance(var_15, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_15.accounts).__module__}.{type(var_15.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_15.awarded_transactions == set()
    var_16 = "Invalid unit price."
    assert var_16 == "Invalid unit price."
    var_15.award_points(email=var_16, transaction=(-933, -2119))
    var_18 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_18, loyalty_.LoyaltyAccounts)
    assert var_18.accounts == b"\t\x9b\x051"
    assert var_18.awarded_transactions == set()
    var_19 = loyalty_.LoyaltyAccounts(accounts=var_14)
    assert isinstance(var_19, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_19.accounts).__module__}.{type(var_19.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_19.awarded_transactions == set()
    var_20 = abs
    var_21 = loyalty_.LoyaltyAccounts(accounts=var_20)
    assert isinstance(var_21, loyalty_.LoyaltyAccounts)
    assert var_21.awarded_transactions == set()
    var_22 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_22).__module__}.{type(var_22).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_22.customers == {}
    var_23 = loyalty_.LoyaltyAccounts(accounts=var_22)
    assert isinstance(var_23, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_23.accounts).__module__}.{type(var_23.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_23.awarded_transactions == set()
    var_24 = "INY$DQQc^ji0"
    assert var_24 == "INY$DQQc^ji0"
    var_10.award_points(
        email=var_24,
        transaction="Invalid delivery referencewPoints already awarded for transactionwFixed price is required for FIXED_BUNDLE promotions.wProduct is unavailable.",
    )


def test_31():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_2).__module__}.{type(var_2).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_2.customers == {}
    var_3 = loyalty_.LoyaltyAccounts(accounts=var_2)
    assert isinstance(var_3, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_3.accounts).__module__}.{type(var_3.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_3.awarded_transactions == set()
    var_4 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_4, loyalty_.LoyaltyAccounts)
    assert var_4.accounts == b"\t\x9b\x051"
    assert var_4.awarded_transactions == set()
    var_5 = "}g"
    assert var_5 == "}g"
    var_6 = "Passwords do not match"
    assert var_6 == "Passwords do not match"
    var_7 = "\t"
    assert var_7 == "\t"
    var_8 = var_2.update_customer(
        email=var_6,
        current_password="jz2",
        new_name=var_5,
        new_email=var_7,
        new_phone={"", "Card details are required\n4\nProduct is unavailable."},
    )
    var_3.award_points(email=var_5, transaction=var_8)
    var_10 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_10).__module__}.{type(var_10).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_10.customers == {}
    var_11 = loyalty_.LoyaltyAccounts(accounts=var_10)
    assert isinstance(var_11, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_11.accounts).__module__}.{type(var_11.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_11.awarded_transactions == set()
    var_12 = "Invalid unit price."
    assert var_12 == "Invalid unit price."
    var_11.award_points(email=var_12, transaction=(-933, -2119))
    var_14 = loyalty_.LoyaltyAccounts(accounts=var_10)
    assert isinstance(var_14, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_14.accounts).__module__}.{type(var_14.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_14.awarded_transactions == set()
    var_15 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_15).__module__}.{type(var_15).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_15.customers == {}
    var_16 = loyalty_.LoyaltyAccounts(accounts=var_15)
    assert isinstance(var_16, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_16.accounts).__module__}.{type(var_16.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_16.awarded_transactions == set()
    var_17 = "Invalid unit price."
    assert var_17 == "Invalid unit price."
    var_16.award_points(email=var_17, transaction=(-933, -2119))
    var_19 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_19, loyalty_.LoyaltyAccounts)
    assert var_19.accounts == b"\t\x9b\x051"
    assert var_19.awarded_transactions == set()
    var_20 = loyalty_.LoyaltyAccounts(accounts=var_15)
    assert isinstance(var_20, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_20.accounts).__module__}.{type(var_20.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_20.awarded_transactions == set()
    var_21 = loyalty_.LoyaltyAccounts(accounts=None)
    assert isinstance(var_21, loyalty_.LoyaltyAccounts)
    assert var_21.accounts is None
    assert var_21.awarded_transactions == set()
    var_22 = loyalty_.LoyaltyAccounts(accounts=var_15)
    assert isinstance(var_22, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_22.accounts).__module__}.{type(var_22.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_22.awarded_transactions == set()
    var_23 = loyalty_.LoyaltyAccounts(accounts=var_2)
    assert isinstance(var_23, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_23.accounts).__module__}.{type(var_23.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_23.awarded_transactions == set()


def test_32():
    var_0 = loyalty_.LoyaltyAccounts(accounts=())
    assert isinstance(var_0, loyalty_.LoyaltyAccounts)
    assert var_0.accounts == ()
    assert var_0.awarded_transactions == set()
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }


def test_33():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "unit price5Quantity must be a positive integer."
    assert var_2 == "unit price5Quantity must be a positive integer."
    var_3 = "max_stock4Invalid weight.4Incorrect password. "
    assert var_3 == "max_stock4Invalid weight.4Incorrect password. "
    var_4 = "payment_method"
    assert var_4 == "payment_method"
    var_5 = var_0.update_customer(
        email=var_3,
        current_password=-2759,
        new_name=var_2,
        new_email=None,
        new_phone=var_4,
        new_password=True,
    )
    var_6 = var_1.award_points(email=var_2, transaction=var_5)
    var_1.award_points(email=var_2, transaction=var_6)
    var_8 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_8, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_8.accounts).__module__}.{type(var_8.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.awarded_transactions == set()
    var_9 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_9).__module__}.{type(var_9).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_9.customers == {}
    var_10 = loyalty_.LoyaltyAccounts(accounts=var_9)
    assert isinstance(var_10, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_10.accounts).__module__}.{type(var_10.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_10.awarded_transactions == set()
    var_11 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_11, loyalty_.LoyaltyAccounts)
    assert var_11.accounts == b"\t\x9b\x051"
    assert var_11.awarded_transactions == set()
    var_12 = "}g"
    assert var_12 == "}g"
    var_13 = "Passwords do not match"
    assert var_13 == "Passwords do not match"
    var_14 = "\t"
    assert var_14 == "\t"
    var_15 = var_9.update_customer(
        email=var_13,
        current_password="jz2",
        new_name=var_12,
        new_email=var_14,
        new_phone={"", "Card details are required\n4\nProduct is unavailable."},
    )
    var_10.award_points(email=var_12, transaction=var_15)
    var_17 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_17).__module__}.{type(var_17).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_17.customers == {}
    var_18 = loyalty_.LoyaltyAccounts(accounts=var_17)
    assert isinstance(var_18, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_18.accounts).__module__}.{type(var_18.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_18.awarded_transactions == set()
    var_19 = "Invalid unit price."
    assert var_19 == "Invalid unit price."
    var_18.award_points(email=var_19, transaction=(-933, -2119))
    var_21 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_21, loyalty_.LoyaltyAccounts)
    assert var_21.accounts == b"\t\x9b\x051"
    assert var_21.awarded_transactions == set()
    var_22 = loyalty_.LoyaltyAccounts(accounts=var_17)
    assert isinstance(var_22, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_22.accounts).__module__}.{type(var_22.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_22.awarded_transactions == set()
    var_23 = loyalty_.LoyaltyAccounts(accounts=None)
    assert isinstance(var_23, loyalty_.LoyaltyAccounts)
    assert var_23.accounts is None
    assert var_23.awarded_transactions == set()
    var_24 = loyalty_.LoyaltyAccounts(accounts=var_17)
    assert isinstance(var_24, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_24.accounts).__module__}.{type(var_24.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_24.awarded_transactions == set()
    var_25 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_25).__module__}.{type(var_25).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_25.customers == {}
    var_26 = loyalty_.LoyaltyAccounts(accounts=var_25)
    assert isinstance(var_26, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_26.accounts).__module__}.{type(var_26.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_26.awarded_transactions == set()
    var_27 = "Invalid unit price."
    assert var_27 == "Invalid unit price."
    var_26.award_points(email=var_27, transaction=(-933, -2119))
    var_29 = loyalty_.LoyaltyAccounts(accounts=var_25)
    assert isinstance(var_29, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_29.accounts).__module__}.{type(var_29.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_29.awarded_transactions == set()
    var_30 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_30).__module__}.{type(var_30).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_30.customers == {}
    var_31 = loyalty_.LoyaltyAccounts(accounts=var_30)
    assert isinstance(var_31, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_31.accounts).__module__}.{type(var_31.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_31.awarded_transactions == set()
    var_32 = "Invalid unit price."
    assert var_32 == "Invalid unit price."
    var_31.award_points(email=var_32, transaction=(-933, -2119))
    var_34 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_34, loyalty_.LoyaltyAccounts)
    assert var_34.accounts == b"\t\x9b\x051"
    assert var_34.awarded_transactions == set()
    var_35 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_35).__module__}.{type(var_35).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_35.customers == {}
    var_36 = loyalty_.LoyaltyAccounts(accounts=var_35)
    assert isinstance(var_36, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_36.accounts).__module__}.{type(var_36.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_36.awarded_transactions == set()
    var_37 = "Invalid unit price."
    assert var_37 == "Invalid unit price."
    var_36.award_points(email=var_37, transaction=(-933, -2119))
    var_39 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_39, loyalty_.LoyaltyAccounts)
    assert var_39.accounts == b"\t\x9b\x051"
    assert var_39.awarded_transactions == set()
    var_40 = loyalty_.LoyaltyAccounts(accounts=var_35)
    assert isinstance(var_40, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_40.accounts).__module__}.{type(var_40.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_40.awarded_transactions == set()
    var_41 = loyalty_.LoyaltyAccounts(accounts=None)
    assert isinstance(var_41, loyalty_.LoyaltyAccounts)
    assert var_41.accounts is None
    assert var_41.awarded_transactions == set()
    var_42 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_42, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_42.accounts).__module__}.{type(var_42.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_42.awarded_transactions == set()


def test_34():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "Invalid unit price."
    assert var_2 == "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_4, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_4.accounts).__module__}.{type(var_4.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_4.awarded_transactions == set()
    var_5 = abs
    var_6 = loyalty_.LoyaltyAccounts(accounts=var_5)
    assert isinstance(var_6, loyalty_.LoyaltyAccounts)
    assert var_6.awarded_transactions == set()
    var_7 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_7, loyalty_.LoyaltyAccounts)
    assert var_7.accounts == b"\t\x9b\x051"
    assert var_7.awarded_transactions == set()
    var_8 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_8).__module__}.{type(var_8).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.customers == {}
    var_9 = loyalty_.LoyaltyAccounts(accounts=var_8)
    assert isinstance(var_9, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_9.accounts).__module__}.{type(var_9.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_9.awarded_transactions == set()
    var_10 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_10, loyalty_.LoyaltyAccounts)
    assert var_10.accounts == b"\t\x9b\x051"
    assert var_10.awarded_transactions == set()
    var_11 = "}g"
    assert var_11 == "}g"
    var_12 = "Passwords do not match"
    assert var_12 == "Passwords do not match"
    var_13 = "\t"
    assert var_13 == "\t"
    var_14 = var_8.update_customer(
        email=var_12,
        current_password="jz2",
        new_name=var_11,
        new_email=var_13,
        new_phone={"", "Card details are required\n4\nProduct is unavailable."},
    )
    var_9.award_points(email=var_11, transaction=var_14)
    var_16 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_16).__module__}.{type(var_16).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_16.customers == {}
    var_17 = loyalty_.LoyaltyAccounts(accounts=var_16)
    assert isinstance(var_17, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_17.accounts).__module__}.{type(var_17.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_17.awarded_transactions == set()
    var_18 = loyalty_.LoyaltyAccounts(accounts=())
    assert isinstance(var_18, loyalty_.LoyaltyAccounts)
    assert var_18.accounts == ()
    assert var_18.awarded_transactions == set()
    var_19 = loyalty_.LoyaltyAccounts(accounts=var_5)
    assert isinstance(var_19, loyalty_.LoyaltyAccounts)
    assert var_19.awarded_transactions == set()


def test_35():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "Invalid unit price."
    assert var_2 == "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_4, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_4.accounts).__module__}.{type(var_4.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_4.awarded_transactions == set()
    var_5 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_5).__module__}.{type(var_5).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_5.customers == {}
    var_6 = loyalty_.LoyaltyAccounts(accounts=var_5)
    assert isinstance(var_6, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_6.accounts).__module__}.{type(var_6.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_6.awarded_transactions == set()
    var_7 = "Invalid unit price."
    assert var_7 == "Invalid unit price."
    var_6.award_points(email=var_7, transaction=(-933, -2119))
    var_9 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_9, loyalty_.LoyaltyAccounts)
    assert var_9.accounts == b"\t\x9b\x051"
    assert var_9.awarded_transactions == set()
    var_10 = loyalty_.LoyaltyAccounts(accounts=var_5)
    assert isinstance(var_10, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_10.accounts).__module__}.{type(var_10.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_10.awarded_transactions == set()
    var_11 = loyalty_.LoyaltyAccounts(accounts=None)
    assert isinstance(var_11, loyalty_.LoyaltyAccounts)
    assert var_11.accounts is None
    assert var_11.awarded_transactions == set()
    var_12 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_12, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_12.accounts).__module__}.{type(var_12.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_12.awarded_transactions == set()


def test_36():
    var_0 = loyalty_.LoyaltyAccounts(accounts={})
    assert isinstance(var_0, loyalty_.LoyaltyAccounts)
    assert var_0.accounts == {}
    assert var_0.awarded_transactions == set()
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }


def test_37():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_2, loyalty_.LoyaltyAccounts)
    assert var_2.accounts == b"\t\x9b\x051"
    assert var_2.awarded_transactions == set()
    var_3 = "}g"
    assert var_3 == "}g"
    var_4 = "Passwords do not match"
    assert var_4 == "Passwords do not match"
    var_5 = "\t"
    assert var_5 == "\t"
    var_6 = var_0.update_customer(
        email=var_4,
        current_password="jz2",
        new_name=var_3,
        new_email=var_5,
        new_phone={"", "Card details are required\n4\nProduct is unavailable."},
    )
    var_1.award_points(email=var_3, transaction=var_6)
    var_8 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_8).__module__}.{type(var_8).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.customers == {}
    var_9 = loyalty_.LoyaltyAccounts(accounts=var_8)
    assert isinstance(var_9, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_9.accounts).__module__}.{type(var_9.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_9.awarded_transactions == set()
    var_10 = "Invalid unit price."
    assert var_10 == "Invalid unit price."
    var_9.award_points(email=var_10, transaction=(-933, -2119))
    var_12 = repr
    var_13 = loyalty_.LoyaltyAccounts(accounts=var_12)
    assert isinstance(var_13, loyalty_.LoyaltyAccounts)
    assert var_13.awarded_transactions == set()


def test_38():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "unit price5Quantity must be a positive integer."
    assert var_2 == "unit price5Quantity must be a positive integer."
    var_3 = "max_stock4Invalid weight.4Incorrect password. "
    assert var_3 == "max_stock4Invalid weight.4Incorrect password. "
    var_4 = "payment_method"
    assert var_4 == "payment_method"
    var_5 = var_0.update_customer(
        email=var_3,
        current_password=-2759,
        new_name=var_2,
        new_email=None,
        new_phone=var_4,
        new_password=True,
    )
    var_6 = var_1.award_points(email=var_2, transaction=var_5)
    var_1.award_points(email=var_2, transaction=var_6)
    var_8 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_8, loyalty_.LoyaltyAccounts)
    assert var_8.accounts == b"\t\x9b\x051"
    assert var_8.awarded_transactions == set()
    var_9 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_9).__module__}.{type(var_9).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_9.customers == {}
    var_10 = loyalty_.LoyaltyAccounts(accounts=var_9)
    assert isinstance(var_10, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_10.accounts).__module__}.{type(var_10.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_10.awarded_transactions == set()
    var_11 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_11).__module__}.{type(var_11).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_11.customers == {}
    var_12 = loyalty_.LoyaltyAccounts(accounts=var_11)
    assert isinstance(var_12, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_12.accounts).__module__}.{type(var_12.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_12.awarded_transactions == set()
    var_13 = "Invalid unit price."
    assert var_13 == "Invalid unit price."
    var_12.award_points(email=var_13, transaction=(-933, -2119))
    var_15 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_15, loyalty_.LoyaltyAccounts)
    assert var_15.accounts == b"\t\x9b\x051"
    assert var_15.awarded_transactions == set()
    var_16 = loyalty_.LoyaltyAccounts(accounts=var_11)
    assert isinstance(var_16, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_16.accounts).__module__}.{type(var_16.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_16.awarded_transactions == set()
    var_17 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_17).__module__}.{type(var_17).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_17.customers == {}
    var_18 = loyalty_.LoyaltyAccounts(accounts=var_17)
    assert isinstance(var_18, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_18.accounts).__module__}.{type(var_18.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_18.awarded_transactions == set()
    var_19 = "Invalid unit price."
    assert var_19 == "Invalid unit price."
    var_18.award_points(email=var_19, transaction=(-933, -2119))
    var_21 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_21).__module__}.{type(var_21).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_21.customers == {}
    var_22 = loyalty_.LoyaltyAccounts(accounts=var_21)
    assert isinstance(var_22, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_22.accounts).__module__}.{type(var_22.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_22.awarded_transactions == set()
    var_23 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_23, loyalty_.LoyaltyAccounts)
    assert var_23.accounts == b"\t\x9b\x051"
    assert var_23.awarded_transactions == set()
    var_24 = "}g"
    assert var_24 == "}g"
    var_25 = "Passwords do not match"
    assert var_25 == "Passwords do not match"
    var_26 = "\t"
    assert var_26 == "\t"
    var_27 = var_21.update_customer(
        email=var_25,
        current_password="jz2",
        new_name=var_24,
        new_email=var_26,
        new_phone={"", "Card details are required\n4\nProduct is unavailable."},
    )
    var_22.award_points(email=var_24, transaction=var_27)
    var_29 = loyalty_.LoyaltyAccounts(accounts=var_21)
    assert isinstance(var_29, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_29.accounts).__module__}.{type(var_29.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_29.awarded_transactions == set()


def test_39():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "Invalid unit price."
    assert var_2 == "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_4, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_4.accounts).__module__}.{type(var_4.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_4.awarded_transactions == set()
    var_5 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_5).__module__}.{type(var_5).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_5.customers == {}
    var_6 = loyalty_.LoyaltyAccounts(accounts=var_5)
    assert isinstance(var_6, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_6.accounts).__module__}.{type(var_6.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_6.awarded_transactions == set()
    var_7 = "Invalid unit price."
    assert var_7 == "Invalid unit price."
    var_6.award_points(email=var_7, transaction=(-933, -2119))
    var_9 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_9, loyalty_.LoyaltyAccounts)
    assert var_9.accounts == b"\t\x9b\x051"
    assert var_9.awarded_transactions == set()
    var_10 = loyalty_.LoyaltyAccounts(accounts=var_5)
    assert isinstance(var_10, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_10.accounts).__module__}.{type(var_10.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_10.awarded_transactions == set()
    var_11 = loyalty_.LoyaltyAccounts(accounts=None)
    assert isinstance(var_11, loyalty_.LoyaltyAccounts)
    assert var_11.accounts is None
    assert var_11.awarded_transactions == set()
    var_12 = loyalty_.LoyaltyAccounts(accounts=var_5)
    assert isinstance(var_12, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_12.accounts).__module__}.{type(var_12.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_12.awarded_transactions == set()
    var_13 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_13).__module__}.{type(var_13).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_13.customers == {}
    var_14 = loyalty_.LoyaltyAccounts(accounts=var_13)
    assert isinstance(var_14, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_14.accounts).__module__}.{type(var_14.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_14.awarded_transactions == set()
    var_15 = "Invalid unit price."
    assert var_15 == "Invalid unit price."
    var_14.award_points(email=var_15, transaction=(-933, -2119))
    var_17 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_17, loyalty_.LoyaltyAccounts)
    assert var_17.accounts == b"\t\x9b\x051"
    assert var_17.awarded_transactions == set()
    var_18 = "MN\t#Ht."
    assert var_18 == "MN\t#Ht."
    var_1.award_points(email=var_18, transaction=var_2)


def test_40():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "unit price5Quantity must be a positive integer."
    assert var_2 == "unit price5Quantity must be a positive integer."
    var_3 = "max_stock4Invalid weight.4Incorrect password. "
    assert var_3 == "max_stock4Invalid weight.4Incorrect password. "
    var_4 = "payment_method"
    assert var_4 == "payment_method"
    var_5 = var_0.update_customer(
        email=var_3,
        current_password=-2759,
        new_name=var_2,
        new_email=None,
        new_phone=var_4,
        new_password=True,
    )
    var_6 = var_1.award_points(email=var_2, transaction=var_5)
    var_1.award_points(email=var_2, transaction=var_6)
    var_8 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_8, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_8.accounts).__module__}.{type(var_8.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.awarded_transactions == set()
    var_9 = var_0.login_customer(email=var_2, password=-3724.85)
    var_8.award_points(email=b"\x08\xa1ECb\x1dXJ", transaction=var_9)


def test_41():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "Invalid unit price."
    assert var_2 == "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_4, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_4.accounts).__module__}.{type(var_4.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_4.awarded_transactions == set()
    var_5 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_5).__module__}.{type(var_5).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_5.customers == {}
    var_6 = loyalty_.LoyaltyAccounts(accounts=var_5)
    assert isinstance(var_6, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_6.accounts).__module__}.{type(var_6.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_6.awarded_transactions == set()
    var_7 = "Invalid unit price."
    assert var_7 == "Invalid unit price."
    var_6.award_points(email=var_7, transaction=(-933, -2119))
    var_9 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_9, loyalty_.LoyaltyAccounts)
    assert var_9.accounts == b"\t\x9b\x051"
    assert var_9.awarded_transactions == set()
    var_10 = loyalty_.LoyaltyAccounts(accounts=var_5)
    assert isinstance(var_10, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_10.accounts).__module__}.{type(var_10.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_10.awarded_transactions == set()
    var_11 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_11).__module__}.{type(var_11).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_11.customers == {}
    var_12 = loyalty_.LoyaltyAccounts(accounts=var_11)
    assert isinstance(var_12, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_12.accounts).__module__}.{type(var_12.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_12.awarded_transactions == set()
    var_13 = "unit price5Quantity must be a positive integer."
    assert var_13 == "unit price5Quantity must be a positive integer."
    var_14 = "max_stock4Invalid weight.4Incorrect password. "
    assert var_14 == "max_stock4Invalid weight.4Incorrect password. "
    var_15 = "payment_method"
    assert var_15 == "payment_method"
    var_16 = var_11.update_customer(
        email=var_14,
        current_password=-2759,
        new_name=var_13,
        new_email=None,
        new_phone=var_15,
        new_password=True,
    )
    var_17 = var_12.award_points(email=var_13, transaction=var_16)
    var_12.award_points(email=var_13, transaction=var_17)
    var_19 = loyalty_.LoyaltyAccounts(accounts=var_11)
    assert isinstance(var_19, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_19.accounts).__module__}.{type(var_19.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_19.awarded_transactions == set()
    var_20 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_20).__module__}.{type(var_20).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_20.customers == {}
    var_21 = loyalty_.LoyaltyAccounts(accounts=var_20)
    assert isinstance(var_21, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_21.accounts).__module__}.{type(var_21.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_21.awarded_transactions == set()
    var_22 = "Invalid unit price."
    assert var_22 == "Invalid unit price."
    var_21.award_points(email=var_22, transaction=(-933, -2119))
    var_24 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_24, loyalty_.LoyaltyAccounts)
    assert var_24.accounts == b"\t\x9b\x051"
    assert var_24.awarded_transactions == set()
    var_25 = loyalty_.LoyaltyAccounts(accounts=var_20)
    assert isinstance(var_25, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_25.accounts).__module__}.{type(var_25.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_25.awarded_transactions == set()
    var_26 = loyalty_.LoyaltyAccounts(accounts=None)
    assert isinstance(var_26, loyalty_.LoyaltyAccounts)
    assert var_26.accounts is None
    assert var_26.awarded_transactions == set()
    var_27 = loyalty_.LoyaltyAccounts(accounts=var_20)
    assert isinstance(var_27, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_27.accounts).__module__}.{type(var_27.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_27.awarded_transactions == set()
    var_28 = loyalty_.LoyaltyAccounts(accounts=())
    assert isinstance(var_28, loyalty_.LoyaltyAccounts)
    assert var_28.accounts == ()
    assert var_28.awarded_transactions == set()
    var_29 = loyalty_.LoyaltyAccounts(accounts={})
    assert isinstance(var_29, loyalty_.LoyaltyAccounts)
    assert var_29.accounts == {}
    assert var_29.awarded_transactions == set()
    var_30 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_30).__module__}.{type(var_30).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_30.customers == {}
    var_31 = loyalty_.LoyaltyAccounts(accounts=var_30)
    assert isinstance(var_31, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_31.accounts).__module__}.{type(var_31.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_31.awarded_transactions == set()
    var_32 = "Invalid unit price."
    assert var_32 == "Invalid unit price."
    var_31.award_points(email=var_32, transaction=(-933, -2119))
    var_34 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_34, loyalty_.LoyaltyAccounts)
    assert var_34.accounts == b"\t\x9b\x051"
    assert var_34.awarded_transactions == set()
    var_35 = loyalty_.LoyaltyAccounts(accounts=var_30)
    assert isinstance(var_35, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_35.accounts).__module__}.{type(var_35.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_35.awarded_transactions == set()
    var_36 = abs
    var_37 = loyalty_.LoyaltyAccounts(accounts=var_36)
    assert isinstance(var_37, loyalty_.LoyaltyAccounts)
    assert var_37.awarded_transactions == set()
    var_38 = loyalty_.LoyaltyAccounts(accounts=var_30)
    assert isinstance(var_38, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_38.accounts).__module__}.{type(var_38.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_38.awarded_transactions == set()
    var_39 = "Checkout complete"
    assert var_39 == "Checkout complete"
    var_38.award_points(email=var_39, transaction=var_36)


def test_42():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "unit price5Quantity must be a positive integer."
    assert var_2 == "unit price5Quantity must be a positive integer."
    var_3 = "max_stock4Invalid weight.4Incorrect password. "
    assert var_3 == "max_stock4Invalid weight.4Incorrect password. "
    var_4 = "payment_method"
    assert var_4 == "payment_method"
    var_5 = var_0.update_customer(
        email=var_3,
        current_password=-2759,
        new_name=var_2,
        new_email=None,
        new_phone=var_4,
        new_password=True,
    )
    var_6 = var_1.award_points(email=var_2, transaction=var_5)
    var_1.award_points(email=var_2, transaction=var_6)
    var_8 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_8).__module__}.{type(var_8).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.customers == {}
    var_9 = loyalty_.LoyaltyAccounts(accounts=var_8)
    assert isinstance(var_9, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_9.accounts).__module__}.{type(var_9.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_9.awarded_transactions == set()
    var_10 = "Invalid unit price."
    assert var_10 == "Invalid unit price."
    var_9.award_points(email=var_10, transaction=(-933, -2119))
    var_12 = loyalty_.LoyaltyAccounts(accounts=var_8)
    assert isinstance(var_12, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_12.accounts).__module__}.{type(var_12.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_12.awarded_transactions == set()


def test_43():
    var_0 = abs
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = loyalty_.LoyaltyAccounts(accounts={})
    assert isinstance(var_2, loyalty_.LoyaltyAccounts)
    assert var_2.accounts == {}
    assert var_2.awarded_transactions == set()
    var_3 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_3).__module__}.{type(var_3).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_3.customers == {}
    var_4 = loyalty_.LoyaltyAccounts(accounts=var_3)
    assert isinstance(var_4, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_4.accounts).__module__}.{type(var_4.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_4.awarded_transactions == set()
    var_5 = "Invalid unit price."
    assert var_5 == "Invalid unit price."
    var_4.award_points(email=var_5, transaction=(-933, -2119))
    var_7 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_7, loyalty_.LoyaltyAccounts)
    assert var_7.accounts == b"\t\x9b\x051"
    assert var_7.awarded_transactions == set()
    var_8 = loyalty_.LoyaltyAccounts(accounts=var_3)
    assert isinstance(var_8, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_8.accounts).__module__}.{type(var_8.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.awarded_transactions == set()
    var_9 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_9).__module__}.{type(var_9).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_9.customers == {}
    var_10 = loyalty_.LoyaltyAccounts(accounts=var_9)
    assert isinstance(var_10, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_10.accounts).__module__}.{type(var_10.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_10.awarded_transactions == set()
    var_11 = "Invalid unit price."
    assert var_11 == "Invalid unit price."
    var_10.award_points(email=var_11, transaction=(-933, -2119))
    var_13 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_13, loyalty_.LoyaltyAccounts)
    assert var_13.accounts == b"\t\x9b\x051"
    assert var_13.awarded_transactions == set()
    var_14 = loyalty_.LoyaltyAccounts(accounts=var_9)
    assert isinstance(var_14, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_14.accounts).__module__}.{type(var_14.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_14.awarded_transactions == set()
    var_15 = loyalty_.LoyaltyAccounts(accounts=None)
    assert isinstance(var_15, loyalty_.LoyaltyAccounts)
    assert var_15.accounts is None
    assert var_15.awarded_transactions == set()
    var_16 = loyalty_.LoyaltyAccounts(accounts=var_9)
    assert isinstance(var_16, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_16.accounts).__module__}.{type(var_16.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_16.awarded_transactions == set()
    var_17 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_17).__module__}.{type(var_17).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_17.customers == {}
    var_18 = loyalty_.LoyaltyAccounts(accounts=var_17)
    assert isinstance(var_18, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_18.accounts).__module__}.{type(var_18.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_18.awarded_transactions == set()
    var_19 = "unit price5Quantity must be a positive integer."
    assert var_19 == "unit price5Quantity must be a positive integer."
    var_20 = "max_stock4Invalid weight.4Incorrect password. "
    assert var_20 == "max_stock4Invalid weight.4Incorrect password. "
    var_21 = "payment_method"
    assert var_21 == "payment_method"
    var_22 = var_17.update_customer(
        email=var_20,
        current_password=-2759,
        new_name=var_19,
        new_email=None,
        new_phone=var_21,
        new_password=True,
    )
    var_23 = var_18.award_points(email=var_19, transaction=var_22)
    var_18.award_points(email=var_19, transaction=var_23)
    var_25 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_25).__module__}.{type(var_25).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_25.customers == {}
    var_26 = loyalty_.LoyaltyAccounts(accounts=var_25)
    assert isinstance(var_26, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_26.accounts).__module__}.{type(var_26.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_26.awarded_transactions == set()
    var_27 = "Invalid unit price."
    assert var_27 == "Invalid unit price."
    var_26.award_points(email=var_27, transaction=(-933, -2119))
    var_29 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_29).__module__}.{type(var_29).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_29.customers == {}
    var_30 = loyalty_.LoyaltyAccounts(accounts=var_29)
    assert isinstance(var_30, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_30.accounts).__module__}.{type(var_30.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_30.awarded_transactions == set()
    var_31 = loyalty_.LoyaltyAccounts(accounts=var_17)
    assert isinstance(var_31, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_31.accounts).__module__}.{type(var_31.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_31.awarded_transactions == set()


def test_44():
    var_0 = loyalty_.LoyaltyAccounts(accounts=())
    assert isinstance(var_0, loyalty_.LoyaltyAccounts)
    assert var_0.accounts == ()
    assert var_0.awarded_transactions == set()
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_1 = abs
    var_2 = loyalty_.LoyaltyAccounts(accounts=var_1)
    assert isinstance(var_2, loyalty_.LoyaltyAccounts)
    assert var_2.awarded_transactions == set()
    var_3 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_3).__module__}.{type(var_3).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_3.customers == {}
    var_4 = loyalty_.LoyaltyAccounts(accounts=var_3)
    assert isinstance(var_4, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_4.accounts).__module__}.{type(var_4.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_4.awarded_transactions == set()
    var_5 = loyalty_.LoyaltyAccounts(accounts=var_1)
    assert isinstance(var_5, loyalty_.LoyaltyAccounts)
    assert var_5.awarded_transactions == set()


def test_45():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "Invalid unit price."
    assert var_2 == "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_4, loyalty_.LoyaltyAccounts)
    assert var_4.accounts == b"\t\x9b\x051"
    assert var_4.awarded_transactions == set()
    var_5 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_5, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_5.accounts).__module__}.{type(var_5.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_5.awarded_transactions == set()
    var_6 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_6, loyalty_.LoyaltyAccounts)
    assert var_6.accounts == b"\t\x9b\x051"
    assert var_6.awarded_transactions == set()
    var_7 = abs
    var_8 = loyalty_.LoyaltyAccounts(accounts=var_7)
    assert isinstance(var_8, loyalty_.LoyaltyAccounts)
    assert var_8.awarded_transactions == set()
    var_9 = loyalty_.LoyaltyAccounts(accounts="xTCW@&6~ow")
    assert isinstance(var_9, loyalty_.LoyaltyAccounts)
    assert var_9.accounts == "xTCW@&6~ow"
    assert var_9.awarded_transactions == set()


def test_46():
    var_0 = loyalty_.LoyaltyAccounts(accounts=None)
    assert isinstance(var_0, loyalty_.LoyaltyAccounts)
    assert var_0.accounts is None
    assert var_0.awarded_transactions == set()
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }


def test_47():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_2).__module__}.{type(var_2).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_2.customers == {}
    var_3 = loyalty_.LoyaltyAccounts(accounts=var_2)
    assert isinstance(var_3, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_3.accounts).__module__}.{type(var_3.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_3.awarded_transactions == set()
    var_4 = "Invalid unit price."
    assert var_4 == "Invalid unit price."
    var_3.award_points(email=var_4, transaction=(-933, -2119))
    var_6 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_6, loyalty_.LoyaltyAccounts)
    assert var_6.accounts == b"\t\x9b\x051"
    assert var_6.awarded_transactions == set()
    var_7 = loyalty_.LoyaltyAccounts(accounts=var_2)
    assert isinstance(var_7, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_7.accounts).__module__}.{type(var_7.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_7.awarded_transactions == set()
    var_8 = abs
    var_9 = loyalty_.LoyaltyAccounts(accounts=var_8)
    assert isinstance(var_9, loyalty_.LoyaltyAccounts)
    assert var_9.awarded_transactions == set()
    var_10 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_10).__module__}.{type(var_10).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_10.customers == {}
    var_11 = loyalty_.LoyaltyAccounts(accounts=var_10)
    assert isinstance(var_11, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_11.accounts).__module__}.{type(var_11.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_11.awarded_transactions == set()
    var_12 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_12, loyalty_.LoyaltyAccounts)
    assert var_12.accounts == b"\t\x9b\x051"
    assert var_12.awarded_transactions == set()
    var_13 = "}g"
    assert var_13 == "}g"
    var_14 = "Passwords do not match"
    assert var_14 == "Passwords do not match"
    var_15 = "\t"
    assert var_15 == "\t"
    var_16 = var_10.update_customer(
        email=var_14,
        current_password="jz2",
        new_name=var_13,
        new_email=var_15,
        new_phone={"", "Card details are required\n4\nProduct is unavailable."},
    )
    var_11.award_points(email=var_13, transaction=var_16)
    var_18 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_18).__module__}.{type(var_18).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_18.customers == {}
    var_19 = loyalty_.LoyaltyAccounts(accounts=var_18)
    assert isinstance(var_19, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_19.accounts).__module__}.{type(var_19.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_19.awarded_transactions == set()
    var_20 = "Invalid unit price."
    assert var_20 == "Invalid unit price."
    var_19.award_points(email=var_20, transaction=(-933, -2119))
    var_22 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_22, loyalty_.LoyaltyAccounts)
    assert var_22.accounts == b"\t\x9b\x051"
    assert var_22.awarded_transactions == set()
    var_23 = loyalty_.LoyaltyAccounts(accounts=var_18)
    assert isinstance(var_23, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_23.accounts).__module__}.{type(var_23.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_23.awarded_transactions == set()
    var_24 = abs
    var_25 = loyalty_.LoyaltyAccounts(accounts=var_24)
    assert isinstance(var_25, loyalty_.LoyaltyAccounts)
    assert var_25.awarded_transactions == set()
    var_26 = loyalty_.LoyaltyAccounts(accounts=var_18)
    assert isinstance(var_26, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_26.accounts).__module__}.{type(var_26.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_26.awarded_transactions == set()
    var_27 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_27).__module__}.{type(var_27).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_27.customers == {}
    var_28 = loyalty_.LoyaltyAccounts(accounts=var_27)
    assert isinstance(var_28, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_28.accounts).__module__}.{type(var_28.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_28.awarded_transactions == set()
    var_29 = "Invalid unit price."
    assert var_29 == "Invalid unit price."
    var_28.award_points(email=var_29, transaction=(-933, -2119))
    var_31 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_31, loyalty_.LoyaltyAccounts)
    assert var_31.accounts == b"\t\x9b\x051"
    assert var_31.awarded_transactions == set()
    var_32 = loyalty_.LoyaltyAccounts(accounts=var_27)
    assert isinstance(var_32, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_32.accounts).__module__}.{type(var_32.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_32.awarded_transactions == set()
    var_33 = loyalty_.LoyaltyAccounts(accounts=None)
    assert isinstance(var_33, loyalty_.LoyaltyAccounts)
    assert var_33.accounts is None
    assert var_33.awarded_transactions == set()
    var_34 = loyalty_.LoyaltyAccounts(accounts=var_27)
    assert isinstance(var_34, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_34.accounts).__module__}.{type(var_34.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_34.awarded_transactions == set()
    var_35 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_35).__module__}.{type(var_35).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_35.customers == {}
    var_36 = loyalty_.LoyaltyAccounts(accounts=var_35)
    assert isinstance(var_36, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_36.accounts).__module__}.{type(var_36.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_36.awarded_transactions == set()
    var_37 = "Invalid unit price."
    assert var_37 == "Invalid unit price."
    var_36.award_points(email=var_37, transaction=(-933, -2119))
    var_39 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_39, loyalty_.LoyaltyAccounts)
    assert var_39.accounts == b"\t\x9b\x051"
    assert var_39.awarded_transactions == set()
    var_40 = loyalty_.LoyaltyAccounts(accounts=var_35)
    assert isinstance(var_40, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_40.accounts).__module__}.{type(var_40.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_40.awarded_transactions == set()
    var_41 = loyalty_.LoyaltyAccounts(accounts=None)
    assert isinstance(var_41, loyalty_.LoyaltyAccounts)
    assert var_41.accounts is None
    assert var_41.awarded_transactions == set()
    var_42 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_42, loyalty_.LoyaltyAccounts)
    assert var_42.accounts == b"\t\x9b\x051"
    assert var_42.awarded_transactions == set()
    var_43 = loyalty_.LoyaltyAccounts(accounts=var_2)
    assert isinstance(var_43, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_43.accounts).__module__}.{type(var_43.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_43.awarded_transactions == set()


def test_48():
    var_0 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_0, loyalty_.LoyaltyAccounts)
    assert var_0.accounts == b"\t\x9b\x051"
    assert var_0.awarded_transactions == set()
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_1 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_1).__module__}.{type(var_1).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.customers == {}
    var_2 = loyalty_.LoyaltyAccounts(accounts=var_1)
    assert isinstance(var_2, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_2.accounts).__module__}.{type(var_2.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_2.awarded_transactions == set()
    var_3 = "Invalid unit price."
    assert var_3 == "Invalid unit price."
    var_2.award_points(email=var_3, transaction=(-933, -2119))
    var_5 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_5, loyalty_.LoyaltyAccounts)
    assert var_5.accounts == b"\t\x9b\x051"
    assert var_5.awarded_transactions == set()
    var_6 = loyalty_.LoyaltyAccounts(accounts=var_1)
    assert isinstance(var_6, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_6.accounts).__module__}.{type(var_6.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_6.awarded_transactions == set()
    var_7 = loyalty_.LoyaltyAccounts(
        accounts=[
            "Invalid product price.5No items selected for return5card",
            -2534,
            "b,YAy",
        ]
    )
    assert isinstance(var_7, loyalty_.LoyaltyAccounts)
    assert var_7.accounts == [
        "Invalid product price.5No items selected for return5card",
        -2534,
        "b,YAy",
    ]
    assert var_7.awarded_transactions == set()


def test_49():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "Invalid unit price."
    assert var_2 == "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_4, loyalty_.LoyaltyAccounts)
    assert var_4.accounts == b"\t\x9b\x051"
    assert var_4.awarded_transactions == set()
    var_5 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_5, loyalty_.LoyaltyAccounts)
    assert var_5.accounts == b"\t\x9b\x051"
    assert var_5.awarded_transactions == set()
    var_6 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_6).__module__}.{type(var_6).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_6.customers == {}
    var_7 = loyalty_.LoyaltyAccounts(accounts=var_6)
    assert isinstance(var_7, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_7.accounts).__module__}.{type(var_7.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_7.awarded_transactions == set()
    var_8 = "Invalid unit price."
    assert var_8 == "Invalid unit price."
    var_7.award_points(email=var_8, transaction=(-933, -2119))
    var_10 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_10, loyalty_.LoyaltyAccounts)
    assert var_10.accounts == b"\t\x9b\x051"
    assert var_10.awarded_transactions == set()
    var_11 = loyalty_.LoyaltyAccounts(accounts=var_6)
    assert isinstance(var_11, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_11.accounts).__module__}.{type(var_11.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_11.awarded_transactions == set()
    var_12 = loyalty_.LoyaltyAccounts(
        accounts=[
            "Invalid product price.5No items selected for return5card",
            -2534,
            "b,YAy",
        ]
    )
    assert isinstance(var_12, loyalty_.LoyaltyAccounts)
    assert var_12.accounts == [
        "Invalid product price.5No items selected for return5card",
        -2534,
        "b,YAy",
    ]
    assert var_12.awarded_transactions == set()
    var_13 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_13).__module__}.{type(var_13).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_13.customers == {}
    var_14 = loyalty_.LoyaltyAccounts(accounts=var_13)
    assert isinstance(var_14, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_14.accounts).__module__}.{type(var_14.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_14.awarded_transactions == set()
    var_15 = "Invalid unit price."
    assert var_15 == "Invalid unit price."
    var_14.award_points(email=var_15, transaction=(-933, -2119))
    var_17 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_17, loyalty_.LoyaltyAccounts)
    assert var_17.accounts == b"\t\x9b\x051"
    assert var_17.awarded_transactions == set()
    var_18 = loyalty_.LoyaltyAccounts(accounts=var_13)
    assert isinstance(var_18, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_18.accounts).__module__}.{type(var_18.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_18.awarded_transactions == set()
    var_19 = loyalty_.LoyaltyAccounts(accounts=None)
    assert isinstance(var_19, loyalty_.LoyaltyAccounts)
    assert var_19.accounts is None
    assert var_19.awarded_transactions == set()
    var_20 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_20).__module__}.{type(var_20).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_20.customers == {}
    var_21 = loyalty_.LoyaltyAccounts(accounts=var_20)
    assert isinstance(var_21, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_21.accounts).__module__}.{type(var_21.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_21.awarded_transactions == set()
    var_22 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_22, loyalty_.LoyaltyAccounts)
    assert var_22.accounts == b"\t\x9b\x051"
    assert var_22.awarded_transactions == set()
    var_23 = "}g"
    assert var_23 == "}g"
    var_24 = "Passwords do not match"
    assert var_24 == "Passwords do not match"
    var_25 = "\t"
    assert var_25 == "\t"
    var_26 = var_20.update_customer(
        email=var_24,
        current_password="jz2",
        new_name=var_23,
        new_email=var_25,
        new_phone={"", "Card details are required\n4\nProduct is unavailable."},
    )
    var_21.award_points(email=var_23, transaction=var_26)
    var_28 = loyalty_.LoyaltyAccounts(accounts=())
    assert isinstance(var_28, loyalty_.LoyaltyAccounts)
    assert var_28.accounts == ()
    assert var_28.awarded_transactions == set()
    var_29 = abs
    var_30 = loyalty_.LoyaltyAccounts(accounts=var_29)
    assert isinstance(var_30, loyalty_.LoyaltyAccounts)
    assert var_30.awarded_transactions == set()
    var_31 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_31).__module__}.{type(var_31).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_31.customers == {}
    var_32 = loyalty_.LoyaltyAccounts(accounts=var_31)
    assert isinstance(var_32, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_32.accounts).__module__}.{type(var_32.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_32.awarded_transactions == set()
    var_33 = loyalty_.LoyaltyAccounts(accounts=var_29)
    assert isinstance(var_33, loyalty_.LoyaltyAccounts)
    assert var_33.awarded_transactions == set()
    var_34 = loyalty_.LoyaltyAccounts(accounts=())
    assert isinstance(var_34, loyalty_.LoyaltyAccounts)
    assert var_34.accounts == ()
    assert var_34.awarded_transactions == set()
    var_35 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_35).__module__}.{type(var_35).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_35.customers == {}
    var_36 = loyalty_.LoyaltyAccounts(accounts=var_35)
    assert isinstance(var_36, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_36.accounts).__module__}.{type(var_36.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_36.awarded_transactions == set()
    var_37 = loyalty_.LoyaltyAccounts(accounts=var_26)
    assert isinstance(var_37, loyalty_.LoyaltyAccounts)
    assert var_37.accounts == (False, "Customer account not found")
    assert var_37.awarded_transactions == set()


def test_50():
    var_0 = loyalty_.LoyaltyAccounts(accounts=None)
    assert isinstance(var_0, loyalty_.LoyaltyAccounts)
    assert var_0.accounts is None
    assert var_0.awarded_transactions == set()
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_1 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_1).__module__}.{type(var_1).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.customers == {}
    var_2 = loyalty_.LoyaltyAccounts(accounts=var_1)
    assert isinstance(var_2, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_2.accounts).__module__}.{type(var_2.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_2.awarded_transactions == set()
    var_3 = "Invalid unit price."
    assert var_3 == "Invalid unit price."
    var_2.award_points(email=var_3, transaction=(-933, -2119))
    var_5 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_5, loyalty_.LoyaltyAccounts)
    assert var_5.accounts == b"\t\x9b\x051"
    assert var_5.awarded_transactions == set()
    var_6 = loyalty_.LoyaltyAccounts(accounts=var_1)
    assert isinstance(var_6, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_6.accounts).__module__}.{type(var_6.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_6.awarded_transactions == set()
    var_7 = loyalty_.LoyaltyAccounts(accounts=None)
    assert isinstance(var_7, loyalty_.LoyaltyAccounts)
    assert var_7.accounts is None
    assert var_7.awarded_transactions == set()
    var_8 = loyalty_.LoyaltyAccounts(accounts=var_1)
    assert isinstance(var_8, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_8.accounts).__module__}.{type(var_8.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.awarded_transactions == set()
    var_9 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_9).__module__}.{type(var_9).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_9.customers == {}
    var_10 = loyalty_.LoyaltyAccounts(accounts=var_9)
    assert isinstance(var_10, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_10.accounts).__module__}.{type(var_10.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_10.awarded_transactions == set()
    var_11 = "Invalid unit price."
    assert var_11 == "Invalid unit price."
    var_10.award_points(email=var_11, transaction=(-933, -2119))
    var_13 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_13, loyalty_.LoyaltyAccounts)
    assert var_13.accounts == b"\t\x9b\x051"
    assert var_13.awarded_transactions == set()
    var_14 = loyalty_.LoyaltyAccounts(accounts=var_9)
    assert isinstance(var_14, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_14.accounts).__module__}.{type(var_14.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_14.awarded_transactions == set()
    var_15 = abs
    var_16 = loyalty_.LoyaltyAccounts(accounts=var_15)
    assert isinstance(var_16, loyalty_.LoyaltyAccounts)
    assert var_16.awarded_transactions == set()
    var_17 = loyalty_.LoyaltyAccounts(accounts=var_9)
    assert isinstance(var_17, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_17.accounts).__module__}.{type(var_17.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_17.awarded_transactions == set()
    var_18 = loyalty_.LoyaltyAccounts(accounts=())
    assert isinstance(var_18, loyalty_.LoyaltyAccounts)
    assert var_18.accounts == ()
    assert var_18.awarded_transactions == set()
    var_19 = loyalty_.LoyaltyAccounts(accounts={})
    assert isinstance(var_19, loyalty_.LoyaltyAccounts)
    assert var_19.accounts == {}
    assert var_19.awarded_transactions == set()
    var_20 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_20, loyalty_.LoyaltyAccounts)
    assert var_20.accounts == b"\t\x9b\x051"
    assert var_20.awarded_transactions == set()
    var_21 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_21).__module__}.{type(var_21).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_21.customers == {}
    var_22 = loyalty_.LoyaltyAccounts(accounts=var_21)
    assert isinstance(var_22, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_22.accounts).__module__}.{type(var_22.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_22.awarded_transactions == set()
    var_23 = "Invalid unit price."
    assert var_23 == "Invalid unit price."
    var_22.award_points(email=var_23, transaction=(-933, -2119))
    var_25 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_25, loyalty_.LoyaltyAccounts)
    assert var_25.accounts == b"\t\x9b\x051"
    assert var_25.awarded_transactions == set()
    var_26 = loyalty_.LoyaltyAccounts(accounts=var_21)
    assert isinstance(var_26, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_26.accounts).__module__}.{type(var_26.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_26.awarded_transactions == set()
    var_27 = loyalty_.LoyaltyAccounts(
        accounts=[
            "Invalid product price.5No items selected for return5card",
            -2534,
            "b,YAy",
        ]
    )
    assert isinstance(var_27, loyalty_.LoyaltyAccounts)
    assert var_27.accounts == [
        "Invalid product price.5No items selected for return5card",
        -2534,
        "b,YAy",
    ]
    assert var_27.awarded_transactions == set()
    var_28 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_28).__module__}.{type(var_28).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_28.customers == {}
    var_29 = loyalty_.LoyaltyAccounts(accounts=var_28)
    assert isinstance(var_29, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_29.accounts).__module__}.{type(var_29.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_29.awarded_transactions == set()
    var_30 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_30).__module__}.{type(var_30).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_30.customers == {}
    var_31 = loyalty_.LoyaltyAccounts(accounts=var_30)
    assert isinstance(var_31, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_31.accounts).__module__}.{type(var_31.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_31.awarded_transactions == set()
    var_32 = "Invalid unit price."
    assert var_32 == "Invalid unit price."
    var_31.award_points(email=var_32, transaction=(-933, -2119))
    var_34 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_34).__module__}.{type(var_34).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_34.customers == {}
    var_35 = loyalty_.LoyaltyAccounts(accounts=var_34)
    assert isinstance(var_35, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_35.accounts).__module__}.{type(var_35.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_35.awarded_transactions == set()
    var_36 = "unit price5Quantity must be a positive integer."
    assert var_36 == "unit price5Quantity must be a positive integer."
    var_37 = "max_stock4Invalid weight.4Incorrect password. "
    assert var_37 == "max_stock4Invalid weight.4Incorrect password. "
    var_38 = "payment_method"
    assert var_38 == "payment_method"
    var_39 = var_34.update_customer(
        email=var_37,
        current_password=-2759,
        new_name=var_36,
        new_email=None,
        new_phone=var_38,
        new_password=True,
    )
    var_40 = var_35.award_points(email=var_36, transaction=var_39)
    var_35.award_points(email=var_36, transaction=var_40)
    var_42 = loyalty_.LoyaltyAccounts(accounts=())
    assert isinstance(var_42, loyalty_.LoyaltyAccounts)
    assert var_42.accounts == ()
    assert var_42.awarded_transactions == set()
    var_43 = abs
    var_44 = loyalty_.LoyaltyAccounts(accounts=var_43)
    assert isinstance(var_44, loyalty_.LoyaltyAccounts)
    assert var_44.awarded_transactions == set()
    var_45 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_45).__module__}.{type(var_45).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_45.customers == {}
    var_46 = loyalty_.LoyaltyAccounts(accounts=var_45)
    assert isinstance(var_46, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_46.accounts).__module__}.{type(var_46.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_46.awarded_transactions == set()
    var_47 = loyalty_.LoyaltyAccounts(accounts=var_43)
    assert isinstance(var_47, loyalty_.LoyaltyAccounts)
    assert var_47.awarded_transactions == set()
    var_48 = loyalty_.LoyaltyAccounts(accounts=var_34)
    assert isinstance(var_48, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_48.accounts).__module__}.{type(var_48.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_48.awarded_transactions == set()


def test_51():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "Invalid unit price."
    assert var_2 == "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_4, loyalty_.LoyaltyAccounts)
    assert var_4.accounts == b"\t\x9b\x051"
    assert var_4.awarded_transactions == set()
    var_5 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_5, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_5.accounts).__module__}.{type(var_5.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_5.awarded_transactions == set()
    var_6 = loyalty_.LoyaltyAccounts(accounts=None)
    assert isinstance(var_6, loyalty_.LoyaltyAccounts)
    assert var_6.accounts is None
    assert var_6.awarded_transactions == set()
    var_7 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_7, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_7.accounts).__module__}.{type(var_7.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_7.awarded_transactions == set()
    var_8 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_8).__module__}.{type(var_8).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.customers == {}
    var_9 = loyalty_.LoyaltyAccounts(accounts=var_8)
    assert isinstance(var_9, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_9.accounts).__module__}.{type(var_9.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_9.awarded_transactions == set()
    var_10 = "unit price5Quantity must be a positive integer."
    assert var_10 == "unit price5Quantity must be a positive integer."
    var_11 = "max_stock4Invalid weight.4Incorrect password. "
    assert var_11 == "max_stock4Invalid weight.4Incorrect password. "
    var_12 = "payment_method"
    assert var_12 == "payment_method"
    var_13 = var_8.update_customer(
        email=var_11,
        current_password=-2759,
        new_name=var_10,
        new_email=None,
        new_phone=var_12,
        new_password=True,
    )
    var_14 = var_9.award_points(email=var_10, transaction=var_13)
    var_9.award_points(email=var_10, transaction=var_14)
    var_16 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_16, loyalty_.LoyaltyAccounts)
    assert var_16.accounts == b"\t\x9b\x051"
    assert var_16.awarded_transactions == set()
    var_17 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_17).__module__}.{type(var_17).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_17.customers == {}
    var_18 = loyalty_.LoyaltyAccounts(accounts=var_17)
    assert isinstance(var_18, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_18.accounts).__module__}.{type(var_18.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_18.awarded_transactions == set()
    var_19 = "Invalid unit price."
    assert var_19 == "Invalid unit price."
    var_18.award_points(email=var_19, transaction=(-933, -2119))
    var_21 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_21, loyalty_.LoyaltyAccounts)
    assert var_21.accounts == b"\t\x9b\x051"
    assert var_21.awarded_transactions == set()
    var_22 = loyalty_.LoyaltyAccounts(accounts=var_17)
    assert isinstance(var_22, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_22.accounts).__module__}.{type(var_22.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_22.awarded_transactions == set()
    var_23 = loyalty_.LoyaltyAccounts(
        accounts=[
            "Invalid product price.5No items selected for return5card",
            -2534,
            "b,YAy",
        ]
    )
    assert isinstance(var_23, loyalty_.LoyaltyAccounts)
    assert var_23.accounts == [
        "Invalid product price.5No items selected for return5card",
        -2534,
        "b,YAy",
    ]
    assert var_23.awarded_transactions == set()
    var_24 = loyalty_.LoyaltyAccounts(accounts=())
    assert isinstance(var_24, loyalty_.LoyaltyAccounts)
    assert var_24.accounts == ()
    assert var_24.awarded_transactions == set()
    var_25 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_25).__module__}.{type(var_25).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_25.customers == {}
    var_26 = loyalty_.LoyaltyAccounts(accounts=var_25)
    assert isinstance(var_26, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_26.accounts).__module__}.{type(var_26.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_26.awarded_transactions == set()
    var_27 = "Invalid unit price."
    assert var_27 == "Invalid unit price."
    var_26.award_points(email=var_27, transaction=(-933, -2119))
    var_29 = loyalty_.LoyaltyAccounts(accounts=var_25)
    assert isinstance(var_29, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_29.accounts).__module__}.{type(var_29.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_29.awarded_transactions == set()
    var_30 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_30).__module__}.{type(var_30).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_30.customers == {}
    var_31 = loyalty_.LoyaltyAccounts(accounts=var_30)
    assert isinstance(var_31, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_31.accounts).__module__}.{type(var_31.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_31.awarded_transactions == set()
    var_32 = "unit price5Quantity must be a positive integer."
    assert var_32 == "unit price5Quantity must be a positive integer."
    var_33 = "max_stock4Invalid weight.4Incorrect password. "
    assert var_33 == "max_stock4Invalid weight.4Incorrect password. "
    var_34 = "payment_method"
    assert var_34 == "payment_method"
    var_35 = var_30.update_customer(
        email=var_33,
        current_password=-2759,
        new_name=var_32,
        new_email=None,
        new_phone=var_34,
        new_password=True,
    )
    var_36 = var_31.award_points(email=var_32, transaction=var_35)
    var_31.award_points(email=var_32, transaction=var_36)
    var_38 = loyalty_.LoyaltyAccounts(accounts=var_30)
    assert isinstance(var_38, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_38.accounts).__module__}.{type(var_38.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_38.awarded_transactions == set()
    var_39 = loyalty_.LoyaltyAccounts(accounts=None)
    assert isinstance(var_39, loyalty_.LoyaltyAccounts)
    assert var_39.accounts is None
    assert var_39.awarded_transactions == set()
    var_40 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_40, loyalty_.LoyaltyAccounts)
    assert var_40.accounts == b"\t\x9b\x051"
    assert var_40.awarded_transactions == set()
    var_41 = abs
    var_42 = loyalty_.LoyaltyAccounts(accounts=var_41)
    assert isinstance(var_42, loyalty_.LoyaltyAccounts)
    assert var_42.awarded_transactions == set()
    var_43 = loyalty_.LoyaltyAccounts(accounts=var_26)
    assert isinstance(var_43, loyalty_.LoyaltyAccounts)
    assert isinstance(var_43.accounts, loyalty_.LoyaltyAccounts)
    assert var_43.awarded_transactions == set()


def test_52():
    var_0 = loyalty_.LoyaltyAccounts(accounts=set())
    assert isinstance(var_0, loyalty_.LoyaltyAccounts)
    assert var_0.accounts == set()
    assert var_0.awarded_transactions == set()
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }


def test_53():
    var_0 = abs
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = loyalty_.LoyaltyAccounts(accounts=set())
    assert isinstance(var_2, loyalty_.LoyaltyAccounts)
    assert var_2.accounts == set()
    assert var_2.awarded_transactions == set()
    var_3 = loyalty_.LoyaltyAccounts(accounts=None)
    assert isinstance(var_3, loyalty_.LoyaltyAccounts)
    assert var_3.accounts is None
    assert var_3.awarded_transactions == set()
    var_4 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_4).__module__}.{type(var_4).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_4.customers == {}
    var_5 = loyalty_.LoyaltyAccounts(accounts=var_4)
    assert isinstance(var_5, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_5.accounts).__module__}.{type(var_5.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_5.awarded_transactions == set()
    var_6 = "unit price5Quantity must be a positive integer."
    assert var_6 == "unit price5Quantity must be a positive integer."
    var_7 = "max_stock4Invalid weight.4Incorrect password. "
    assert var_7 == "max_stock4Invalid weight.4Incorrect password. "
    var_8 = "payment_method"
    assert var_8 == "payment_method"
    var_9 = var_4.update_customer(
        email=var_7,
        current_password=-2759,
        new_name=var_6,
        new_email=None,
        new_phone=var_8,
        new_password=True,
    )
    var_10 = var_5.award_points(email=var_6, transaction=var_9)
    var_5.award_points(email=var_6, transaction=var_10)
    var_12 = loyalty_.LoyaltyAccounts(accounts=var_4)
    assert isinstance(var_12, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_12.accounts).__module__}.{type(var_12.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_12.awarded_transactions == set()
    var_13 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_13).__module__}.{type(var_13).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_13.customers == {}
    var_14 = loyalty_.LoyaltyAccounts(accounts=var_13)
    assert isinstance(var_14, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_14.accounts).__module__}.{type(var_14.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_14.awarded_transactions == set()
    var_15 = "Invalid unit price."
    assert var_15 == "Invalid unit price."
    var_14.award_points(email=var_15, transaction=(-933, -2119))
    var_17 = loyalty_.LoyaltyAccounts(accounts=())
    assert isinstance(var_17, loyalty_.LoyaltyAccounts)
    assert var_17.accounts == ()
    assert var_17.awarded_transactions == set()
    var_18 = abs
    var_19 = loyalty_.LoyaltyAccounts(accounts=var_18)
    assert isinstance(var_19, loyalty_.LoyaltyAccounts)
    assert var_19.awarded_transactions == set()
    var_20 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_20).__module__}.{type(var_20).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_20.customers == {}
    var_21 = loyalty_.LoyaltyAccounts(accounts=var_20)
    assert isinstance(var_21, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_21.accounts).__module__}.{type(var_21.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_21.awarded_transactions == set()
    var_22 = loyalty_.LoyaltyAccounts(accounts=var_18)
    assert isinstance(var_22, loyalty_.LoyaltyAccounts)
    assert var_22.awarded_transactions == set()
    var_23 = loyalty_.LoyaltyAccounts(accounts=var_18)
    assert isinstance(var_23, loyalty_.LoyaltyAccounts)
    assert var_23.awarded_transactions == set()


def test_54():
    var_0 = loyalty_.LoyaltyAccounts(accounts=())
    assert isinstance(var_0, loyalty_.LoyaltyAccounts)
    assert var_0.accounts == ()
    assert var_0.awarded_transactions == set()
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_1 = loyalty_.LoyaltyAccounts(accounts=set())
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert var_1.accounts == set()
    assert var_1.awarded_transactions == set()
    var_2 = abs
    var_3 = loyalty_.LoyaltyAccounts(accounts=var_2)
    assert isinstance(var_3, loyalty_.LoyaltyAccounts)
    assert var_3.awarded_transactions == set()
    var_4 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_4, loyalty_.LoyaltyAccounts)
    assert var_4.accounts == b"\t\x9b\x051"
    assert var_4.awarded_transactions == set()
    var_5 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_5).__module__}.{type(var_5).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_5.customers == {}
    var_6 = loyalty_.LoyaltyAccounts(accounts=var_5)
    assert isinstance(var_6, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_6.accounts).__module__}.{type(var_6.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_6.awarded_transactions == set()
    var_7 = "Invalid unit price."
    assert var_7 == "Invalid unit price."
    var_6.award_points(email=var_7, transaction=(-933, -2119))
    var_9 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_9, loyalty_.LoyaltyAccounts)
    assert var_9.accounts == b"\t\x9b\x051"
    assert var_9.awarded_transactions == set()
    var_10 = loyalty_.LoyaltyAccounts(accounts=var_5)
    assert isinstance(var_10, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_10.accounts).__module__}.{type(var_10.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_10.awarded_transactions == set()
    var_11 = loyalty_.LoyaltyAccounts(
        accounts=[
            "Invalid product price.5No items selected for return5card",
            -2534,
            "b,YAy",
        ]
    )
    assert isinstance(var_11, loyalty_.LoyaltyAccounts)
    assert var_11.accounts == [
        "Invalid product price.5No items selected for return5card",
        -2534,
        "b,YAy",
    ]
    assert var_11.awarded_transactions == set()
    var_12 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_12).__module__}.{type(var_12).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_12.customers == {}
    var_13 = loyalty_.LoyaltyAccounts(accounts=var_12)
    assert isinstance(var_13, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_13.accounts).__module__}.{type(var_13.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_13.awarded_transactions == set()
    var_14 = "Invalid unit price."
    assert var_14 == "Invalid unit price."
    var_13.award_points(email=var_14, transaction=(-933, -2119))
    var_16 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_16, loyalty_.LoyaltyAccounts)
    assert var_16.accounts == b"\t\x9b\x051"
    assert var_16.awarded_transactions == set()
    var_17 = loyalty_.LoyaltyAccounts(accounts=var_12)
    assert isinstance(var_17, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_17.accounts).__module__}.{type(var_17.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_17.awarded_transactions == set()
    var_18 = loyalty_.LoyaltyAccounts(accounts=None)
    assert isinstance(var_18, loyalty_.LoyaltyAccounts)
    assert var_18.accounts is None
    assert var_18.awarded_transactions == set()
    var_19 = loyalty_.LoyaltyAccounts(accounts=var_12)
    assert isinstance(var_19, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_19.accounts).__module__}.{type(var_19.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_19.awarded_transactions == set()
    var_20 = loyalty_.LoyaltyAccounts(accounts=var_5)
    assert isinstance(var_20, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_20.accounts).__module__}.{type(var_20.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_20.awarded_transactions == set()


def test_55():
    var_0 = loyalty_.LoyaltyAccounts(accounts=())
    assert isinstance(var_0, loyalty_.LoyaltyAccounts)
    assert var_0.accounts == ()
    assert var_0.awarded_transactions == set()
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_1 = abs
    var_2 = loyalty_.LoyaltyAccounts(accounts=var_1)
    assert isinstance(var_2, loyalty_.LoyaltyAccounts)
    assert var_2.awarded_transactions == set()
    var_3 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_3).__module__}.{type(var_3).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_3.customers == {}
    var_4 = loyalty_.LoyaltyAccounts(accounts=var_3)
    assert isinstance(var_4, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_4.accounts).__module__}.{type(var_4.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_4.awarded_transactions == set()
    var_5 = loyalty_.LoyaltyAccounts(accounts=var_1)
    assert isinstance(var_5, loyalty_.LoyaltyAccounts)
    assert var_5.awarded_transactions == set()
    var_6 = loyalty_.LoyaltyAccounts(accounts=None)
    assert isinstance(var_6, loyalty_.LoyaltyAccounts)
    assert var_6.accounts is None
    assert var_6.awarded_transactions == set()
    var_7 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_7).__module__}.{type(var_7).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_7.customers == {}
    var_8 = loyalty_.LoyaltyAccounts(accounts=var_7)
    assert isinstance(var_8, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_8.accounts).__module__}.{type(var_8.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.awarded_transactions == set()
    var_9 = loyalty_.LoyaltyAccounts(accounts=var_7)
    assert isinstance(var_9, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_9.accounts).__module__}.{type(var_9.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_9.awarded_transactions == set()


def test_56():
    var_0 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_0, loyalty_.LoyaltyAccounts)
    assert var_0.accounts == b"\t\x9b\x051"
    assert var_0.awarded_transactions == set()
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_1 = loyalty_.LoyaltyAccounts(accounts=b"\x0fXUA\xa3hc\xe7\x05\xfbK\xa7=6\xc6")
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert var_1.accounts == b"\x0fXUA\xa3hc\xe7\x05\xfbK\xa7=6\xc6"
    assert var_1.awarded_transactions == set()


@pytest.mark.xfail(strict=True)
def test_57():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "Invalid unit price."
    assert var_2 == "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_4).__module__}.{type(var_4).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_4.customers == {}
    var_5 = loyalty_.LoyaltyAccounts(accounts=var_4)
    assert isinstance(var_5, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_5.accounts).__module__}.{type(var_5.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_5.awarded_transactions == set()
    var_6 = "Invalid unit price."
    assert var_6 == "Invalid unit price."
    var_5.award_points(email=var_6, transaction=(-933, -2119))
    var_8 = loyalty_.LoyaltyAccounts(accounts=var_4)
    assert isinstance(var_8, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_8.accounts).__module__}.{type(var_8.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.awarded_transactions == set()
    var_9 = lambda *args, **kwargs: True
    var_10 = "items.health and beauty"
    assert var_10 == "items.health and beauty"
    var_11 = '-zV"[?`JaF;e!'
    assert var_11 == '-zV"[?`JaF;e!'
    var_12 = "{sL"
    assert var_12 == "{sL"
    var_4.update_customer(
        email=var_9,
        current_password=var_10,
        new_name=var_10,
        new_email=var_11,
        new_phone=var_12,
        new_password=var_5,
    )


@pytest.mark.xfail(strict=True)
def test_58():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "]"
    assert var_2 == "]"
    var_3 = abs
    var_4 = "*_1W"
    assert var_4 == "*_1W"
    var_0.login_customer(email=var_3, password=var_4)


@pytest.mark.xfail(strict=True)
def test_59():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "Invalid unit price."
    assert var_2 == "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_4).__module__}.{type(var_4).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_4.customers == {}
    var_5 = loyalty_.LoyaltyAccounts(accounts=var_4)
    assert isinstance(var_5, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_5.accounts).__module__}.{type(var_5.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_5.awarded_transactions == set()
    var_6 = abs
    var_7 = loyalty_.LoyaltyAccounts(accounts=var_6)
    assert isinstance(var_7, loyalty_.LoyaltyAccounts)
    assert var_7.awarded_transactions == set()
    var_8 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_8, loyalty_.LoyaltyAccounts)
    assert var_8.accounts == b"\t\x9b\x051"
    assert var_8.awarded_transactions == set()
    var_9 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_9).__module__}.{type(var_9).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_9.customers == {}
    var_10 = loyalty_.LoyaltyAccounts(accounts=var_9)
    assert isinstance(var_10, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_10.accounts).__module__}.{type(var_10.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_10.awarded_transactions == set()
    var_11 = "Invalid unit price."
    assert var_11 == "Invalid unit price."
    var_10.award_points(email=var_11, transaction=(-933, -2119))
    var_13 = loyalty_.LoyaltyAccounts(accounts=var_9)
    assert isinstance(var_13, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_13.accounts).__module__}.{type(var_13.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_13.awarded_transactions == set()
    var_14 = "0/"
    assert var_14 == "0/"
    var_4.login_customer(email=var_13, password=True)


@pytest.mark.xfail(strict=True)
def test_60():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_2).__module__}.{type(var_2).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_2.customers == {}
    var_3 = loyalty_.LoyaltyAccounts(accounts=var_2)
    assert isinstance(var_3, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_3.accounts).__module__}.{type(var_3.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_3.awarded_transactions == set()
    var_4 = "Invalid unit price."
    assert var_4 == "Invalid unit price."
    var_3.award_points(email=var_4, transaction=(-933, -2119))
    var_6 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_6, loyalty_.LoyaltyAccounts)
    assert var_6.accounts == b"\t\x9b\x051"
    assert var_6.awarded_transactions == set()
    var_7 = loyalty_.LoyaltyAccounts(accounts=var_2)
    assert isinstance(var_7, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_7.accounts).__module__}.{type(var_7.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_7.awarded_transactions == set()
    var_8 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_8).__module__}.{type(var_8).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.customers == {}
    var_9 = loyalty_.LoyaltyAccounts(accounts=var_8)
    assert isinstance(var_9, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_9.accounts).__module__}.{type(var_9.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_9.awarded_transactions == set()
    var_10 = "Invalid unit price."
    assert var_10 == "Invalid unit price."
    var_9.award_points(email=var_10, transaction=(-933, -2119))
    var_12 = loyalty_.LoyaltyAccounts(accounts=var_8)
    assert isinstance(var_12, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_12.accounts).__module__}.{type(var_12.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_12.awarded_transactions == set()
    var_13 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_13, loyalty_.LoyaltyAccounts)
    assert var_13.accounts == b"\t\x9b\x051"
    assert var_13.awarded_transactions == set()
    var_14 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_14).__module__}.{type(var_14).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_14.customers == {}
    var_15 = loyalty_.LoyaltyAccounts(accounts=var_14)
    assert isinstance(var_15, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_15.accounts).__module__}.{type(var_15.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_15.awarded_transactions == set()
    var_16 = "unit price5Quantity must be a positive integer."
    assert var_16 == "unit price5Quantity must be a positive integer."
    var_17 = "max_stock4Invalid weight.4Incorrect password. "
    assert var_17 == "max_stock4Invalid weight.4Incorrect password. "
    var_18 = "payment_method"
    assert var_18 == "payment_method"
    var_19 = var_14.update_customer(
        email=var_17,
        current_password=-2759,
        new_name=var_16,
        new_email=None,
        new_phone=var_18,
        new_password=True,
    )
    var_20 = var_15.award_points(email=var_16, transaction=var_19)
    var_15.award_points(email=var_16, transaction=var_20)
    var_22 = "B'/RZN"
    assert var_22 == "B'/RZN"
    var_23 = "Invalid batch identifier"
    assert var_23 == "Invalid batch identifier"
    var_6.award_points(email=var_23, transaction=-3132)


@pytest.mark.xfail(strict=True)
def test_61():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "Invalid unit price."
    assert var_2 == "Invalid unit price."
    var_3 = var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_4, loyalty_.LoyaltyAccounts)
    assert var_4.accounts == b"\t\x9b\x051"
    assert var_4.awarded_transactions == set()
    var_5 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_5, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_5.accounts).__module__}.{type(var_5.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_5.awarded_transactions == set()
    var_6 = abs
    var_7 = loyalty_.LoyaltyAccounts(accounts=var_6)
    assert isinstance(var_7, loyalty_.LoyaltyAccounts)
    assert var_7.awarded_transactions == set()
    var_1.award_points(email=var_3, transaction=True)


@pytest.mark.xfail(strict=True)
def test_62():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "Invalid unit price."
    assert var_2 == "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_4, loyalty_.LoyaltyAccounts)
    assert var_4.accounts == b"\t\x9b\x051"
    assert var_4.awarded_transactions == set()
    var_5 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_5, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_5.accounts).__module__}.{type(var_5.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_5.awarded_transactions == set()
    var_6 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_6).__module__}.{type(var_6).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_6.customers == {}
    var_7 = loyalty_.LoyaltyAccounts(accounts=var_6)
    assert isinstance(var_7, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_7.accounts).__module__}.{type(var_7.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_7.awarded_transactions == set()
    var_8 = "Invalid unit price."
    assert var_8 == "Invalid unit price."
    var_7.award_points(email=var_8, transaction=(-933, -2119))
    var_10 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_10).__module__}.{type(var_10).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_10.customers == {}
    var_11 = loyalty_.LoyaltyAccounts(accounts=var_10)
    assert isinstance(var_11, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_11.accounts).__module__}.{type(var_11.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_11.awarded_transactions == set()
    var_12 = "unit price5Quantity must be a positive integer."
    assert var_12 == "unit price5Quantity must be a positive integer."
    var_13 = "max_stock4Invalid weight.4Incorrect password. "
    assert var_13 == "max_stock4Invalid weight.4Incorrect password. "
    var_14 = "payment_method"
    assert var_14 == "payment_method"
    var_15 = var_10.update_customer(
        email=var_13,
        current_password=-2759,
        new_name=var_12,
        new_email=None,
        new_phone=var_14,
        new_password=True,
    )
    var_16 = var_11.award_points(email=var_12, transaction=var_15)
    var_11.award_points(email=var_12, transaction=var_16)
    var_18 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_18).__module__}.{type(var_18).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_18.customers == {}
    var_19 = loyalty_.LoyaltyAccounts(accounts=var_18)
    assert isinstance(var_19, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_19.accounts).__module__}.{type(var_19.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_19.awarded_transactions == set()
    var_20 = "Invalid unit price."
    assert var_20 == "Invalid unit price."
    var_19.award_points(email=var_20, transaction=(-933, -2119))
    var_22 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_22, loyalty_.LoyaltyAccounts)
    assert var_22.accounts == b"\t\x9b\x051"
    assert var_22.awarded_transactions == set()
    var_23 = loyalty_.LoyaltyAccounts(accounts=var_18)
    assert isinstance(var_23, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_23.accounts).__module__}.{type(var_23.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_23.awarded_transactions == set()
    var_24 = loyalty_.LoyaltyAccounts(accounts=None)
    assert isinstance(var_24, loyalty_.LoyaltyAccounts)
    assert var_24.accounts is None
    assert var_24.awarded_transactions == set()
    var_25 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_25).__module__}.{type(var_25).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_25.customers == {}
    var_26 = loyalty_.LoyaltyAccounts(accounts=var_25)
    assert isinstance(var_26, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_26.accounts).__module__}.{type(var_26.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_26.awarded_transactions == set()
    var_27 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_27).__module__}.{type(var_27).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_27.customers == {}
    var_28 = loyalty_.LoyaltyAccounts(accounts=var_27)
    assert isinstance(var_28, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_28.accounts).__module__}.{type(var_28.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_28.awarded_transactions == set()
    var_29 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_29, loyalty_.LoyaltyAccounts)
    assert var_29.accounts == b"\t\x9b\x051"
    assert var_29.awarded_transactions == set()
    var_30 = "}g"
    assert var_30 == "}g"
    var_31 = "Passwords do not match"
    assert var_31 == "Passwords do not match"
    var_32 = "\t"
    assert var_32 == "\t"
    var_33 = var_27.update_customer(
        email=var_31,
        current_password="jz2",
        new_name=var_30,
        new_email=var_32,
        new_phone={"", "Card details are required\n4\nProduct is unavailable."},
    )
    var_28.award_points(email=var_30, transaction=var_33)
    var_36 = "TXN-4' is inactive."
    assert var_36 == "TXN-4' is inactive."
    var_37 = "Cannot change barcode while stock is reserved Card payment accepted"
    assert (
        var_37 == "Cannot change barcode while stock is reserved Card payment accepted"
    )
    var_0.register_customer(
        name=var_36,
        email=var_18,
        phone=var_37,
        password=var_13,
        confirm_password=var_13,
    )


@pytest.mark.xfail(strict=True)
def test_63():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_2, loyalty_.LoyaltyAccounts)
    assert var_2.accounts == b"\t\x9b\x051"
    assert var_2.awarded_transactions == set()
    var_3 = "}g"
    assert var_3 == "}g"
    var_4 = "Passwords do not match"
    assert var_4 == "Passwords do not match"
    var_5 = "\t"
    assert var_5 == "\t"
    var_6 = var_0.update_customer(
        email=var_4,
        current_password="jz2",
        new_name=var_3,
        new_email=var_5,
        new_phone={"", "Card details are required\n4\nProduct is unavailable."},
    )
    var_1.award_points(email=var_3, transaction=var_6)
    var_8 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_8).__module__}.{type(var_8).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.customers == {}
    var_9 = loyalty_.LoyaltyAccounts(accounts=var_8)
    assert isinstance(var_9, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_9.accounts).__module__}.{type(var_9.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_9.awarded_transactions == set()
    var_10 = "Invalid unit price."
    assert var_10 == "Invalid unit price."
    var_9.award_points(email=var_10, transaction=(-933, -2119))
    var_12 = loyalty_.LoyaltyAccounts(accounts=var_8)
    assert isinstance(var_12, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_12.accounts).__module__}.{type(var_12.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_12.awarded_transactions == set()
    var_13 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_13, loyalty_.LoyaltyAccounts)
    assert var_13.accounts == b"\t\x9b\x051"
    assert var_13.awarded_transactions == set()
    var_14 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_14).__module__}.{type(var_14).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_14.customers == {}
    var_15 = loyalty_.LoyaltyAccounts(accounts=var_14)
    assert isinstance(var_15, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_15.accounts).__module__}.{type(var_15.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_15.awarded_transactions == set()
    var_16 = "unit price5Quantity must be a positive integer."
    assert var_16 == "unit price5Quantity must be a positive integer."
    var_17 = "max_stock4Invalid weight.4Incorrect password. "
    assert var_17 == "max_stock4Invalid weight.4Incorrect password. "
    var_18 = "payment_method"
    assert var_18 == "payment_method"
    var_19 = var_14.update_customer(
        email=var_17,
        current_password=-2759,
        new_name=var_16,
        new_email=None,
        new_phone=var_18,
        new_password=True,
    )
    var_20 = var_15.award_points(email=var_16, transaction=var_19)
    var_15.award_points(email=var_16, transaction=var_20)
    var_22 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_22).__module__}.{type(var_22).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_22.customers == {}
    var_23 = loyalty_.LoyaltyAccounts(accounts=var_22)
    assert isinstance(var_23, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_23.accounts).__module__}.{type(var_23.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_23.awarded_transactions == set()
    var_24 = "Invalid unit price."
    assert var_24 == "Invalid unit price."
    var_23.award_points(email=var_24, transaction=(-933, -2119))
    var_26 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_26, loyalty_.LoyaltyAccounts)
    assert var_26.accounts == b"\t\x9b\x051"
    assert var_26.awarded_transactions == set()
    var_27 = loyalty_.LoyaltyAccounts(accounts=var_22)
    assert isinstance(var_27, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_27.accounts).__module__}.{type(var_27.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_27.awarded_transactions == set()
    var_28 = abs
    var_29 = loyalty_.LoyaltyAccounts(accounts=var_28)
    assert isinstance(var_29, loyalty_.LoyaltyAccounts)
    assert var_29.awarded_transactions == set()
    var_30 = loyalty_.LoyaltyAccounts(accounts=var_22)
    assert isinstance(var_30, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_30.accounts).__module__}.{type(var_30.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_30.awarded_transactions == set()
    var_31 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_31).__module__}.{type(var_31).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_31.customers == {}
    var_32 = loyalty_.LoyaltyAccounts(accounts=var_31)
    assert isinstance(var_32, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_32.accounts).__module__}.{type(var_32.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_32.awarded_transactions == set()
    var_33 = abs
    var_34 = loyalty_.LoyaltyAccounts(accounts=var_33)
    assert isinstance(var_34, loyalty_.LoyaltyAccounts)
    assert var_34.awarded_transactions == set()
    var_35 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_35).__module__}.{type(var_35).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_35.customers == {}
    var_36 = loyalty_.LoyaltyAccounts(accounts=var_35)
    assert isinstance(var_36, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_36.accounts).__module__}.{type(var_36.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_36.awarded_transactions == set()
    var_37 = "Invalid unit price."
    assert var_37 == "Invalid unit price."
    var_36.award_points(email=var_37, transaction=(-933, -2119))
    var_39 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_39).__module__}.{type(var_39).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_39.customers == {}
    var_40 = loyalty_.LoyaltyAccounts(accounts=var_39)
    assert isinstance(var_40, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_40.accounts).__module__}.{type(var_40.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_40.awarded_transactions == set()
    var_41 = "Invalid unit price."
    assert var_41 == "Invalid unit price."
    var_40.award_points(email=var_41, transaction=(-933, -2119))
    var_43 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_43, loyalty_.LoyaltyAccounts)
    assert var_43.accounts == b"\t\x9b\x051"
    assert var_43.awarded_transactions == set()
    var_44 = loyalty_.LoyaltyAccounts(accounts=var_39)
    assert isinstance(var_44, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_44.accounts).__module__}.{type(var_44.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_44.awarded_transactions == set()
    var_45 = loyalty_.LoyaltyAccounts(accounts=None)
    assert isinstance(var_45, loyalty_.LoyaltyAccounts)
    assert var_45.accounts is None
    assert var_45.awarded_transactions == set()
    var_46 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_46).__module__}.{type(var_46).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_46.customers == {}
    var_47 = loyalty_.LoyaltyAccounts(accounts=var_46)
    assert isinstance(var_47, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_47.accounts).__module__}.{type(var_47.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_47.awarded_transactions == set()
    var_48 = "Invalid unit price."
    assert var_48 == "Invalid unit price."
    var_47.award_points(email=var_48, transaction=(-933, -2119))
    var_50 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_50, loyalty_.LoyaltyAccounts)
    assert var_50.accounts == b"\t\x9b\x051"
    assert var_50.awarded_transactions == set()
    var_51 = loyalty_.LoyaltyAccounts(accounts=var_46)
    assert isinstance(var_51, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_51.accounts).__module__}.{type(var_51.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_51.awarded_transactions == set()
    var_1.award_points(email=var_30, transaction=var_28)


@pytest.mark.xfail(strict=True)
def test_64():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "unit price5Quantity must be a positive integer."
    assert var_2 == "unit price5Quantity must be a positive integer."
    var_3 = "max_stock4Invalid weight.4Incorrect password. "
    assert var_3 == "max_stock4Invalid weight.4Incorrect password. "
    var_4 = "payment_method"
    assert var_4 == "payment_method"
    var_5 = var_0.update_customer(
        email=var_3,
        current_password=-2759,
        new_name=var_2,
        new_email=None,
        new_phone=var_4,
        new_password=True,
    )
    var_6 = var_1.award_points(email=var_2, transaction=var_5)
    var_1.award_points(email=var_2, transaction=var_6)
    var_8 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_8, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_8.accounts).__module__}.{type(var_8.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.awarded_transactions == set()
    var_9 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_9).__module__}.{type(var_9).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_9.customers == {}
    var_10 = loyalty_.LoyaltyAccounts(accounts=var_9)
    assert isinstance(var_10, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_10.accounts).__module__}.{type(var_10.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_10.awarded_transactions == set()
    var_11 = "Invalid unit price."
    assert var_11 == "Invalid unit price."
    var_10.award_points(email=var_11, transaction=(-933, -2119))
    var_13 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_13, loyalty_.LoyaltyAccounts)
    assert var_13.accounts == b"\t\x9b\x051"
    assert var_13.awarded_transactions == set()
    var_14 = loyalty_.LoyaltyAccounts(accounts=var_9)
    assert isinstance(var_14, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_14.accounts).__module__}.{type(var_14.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_14.awarded_transactions == set()
    var_15 = abs
    var_16 = loyalty_.LoyaltyAccounts(accounts=var_15)
    assert isinstance(var_16, loyalty_.LoyaltyAccounts)
    assert var_16.awarded_transactions == set()
    var_17 = "BUL+=hkf"
    assert var_17 == "BUL+=hkf"
    var_9.update_customer(
        email=var_15,
        current_password=var_15,
        new_name=var_17,
        new_email=var_3,
        new_phone={-2385.94},
        new_password=None,
    )


@pytest.mark.xfail(strict=True)
def test_65():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "Invalid unit price."
    assert var_2 == "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_4, loyalty_.LoyaltyAccounts)
    assert var_4.accounts == b"\t\x9b\x051"
    assert var_4.awarded_transactions == set()
    var_5 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_5, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_5.accounts).__module__}.{type(var_5.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_5.awarded_transactions == set()
    var_6 = abs
    var_7 = loyalty_.LoyaltyAccounts(accounts=var_6)
    assert isinstance(var_7, loyalty_.LoyaltyAccounts)
    assert var_7.awarded_transactions == set()
    var_8 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_8, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_8.accounts).__module__}.{type(var_8.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.awarded_transactions == set()
    var_9 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_9).__module__}.{type(var_9).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_9.customers == {}
    var_10 = loyalty_.LoyaltyAccounts(accounts=var_9)
    assert isinstance(var_10, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_10.accounts).__module__}.{type(var_10.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_10.awarded_transactions == set()
    var_11 = "Invalid unit price."
    assert var_11 == "Invalid unit price."
    var_10.award_points(email=var_11, transaction=(-933, -2119))
    var_13 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_13, loyalty_.LoyaltyAccounts)
    assert var_13.accounts == b"\t\x9b\x051"
    assert var_13.awarded_transactions == set()
    var_14 = loyalty_.LoyaltyAccounts(accounts=var_9)
    assert isinstance(var_14, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_14.accounts).__module__}.{type(var_14.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_14.awarded_transactions == set()
    var_15 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_15).__module__}.{type(var_15).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_15.customers == {}
    var_16 = loyalty_.LoyaltyAccounts(accounts=var_15)
    assert isinstance(var_16, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_16.accounts).__module__}.{type(var_16.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_16.awarded_transactions == set()
    var_17 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_17).__module__}.{type(var_17).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_17.customers == {}
    var_18 = loyalty_.LoyaltyAccounts(accounts=var_17)
    assert isinstance(var_18, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_18.accounts).__module__}.{type(var_18.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_18.awarded_transactions == set()
    var_19 = "unit price5Quantity must be a positive integer."
    assert var_19 == "unit price5Quantity must be a positive integer."
    var_20 = "max_stock4Invalid weight.4Incorrect password. "
    assert var_20 == "max_stock4Invalid weight.4Incorrect password. "
    var_21 = "payment_method"
    assert var_21 == "payment_method"
    var_22 = var_17.update_customer(
        email=var_20,
        current_password=-2759,
        new_name=var_19,
        new_email=None,
        new_phone=var_21,
        new_password=True,
    )
    var_23 = var_18.award_points(email=var_19, transaction=var_22)
    var_18.award_points(email=var_19, transaction=var_23)
    var_25 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_25).__module__}.{type(var_25).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_25.customers == {}
    var_26 = loyalty_.LoyaltyAccounts(accounts=var_25)
    assert isinstance(var_26, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_26.accounts).__module__}.{type(var_26.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_26.awarded_transactions == set()
    var_27 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_27, loyalty_.LoyaltyAccounts)
    assert var_27.accounts == b"\t\x9b\x051"
    assert var_27.awarded_transactions == set()
    var_28 = "}g"
    assert var_28 == "}g"
    var_29 = "Passwords do not match"
    assert var_29 == "Passwords do not match"
    var_30 = "\t"
    assert var_30 == "\t"
    var_31 = var_25.update_customer(
        email=var_29,
        current_password="jz2",
        new_name=var_28,
        new_email=var_30,
        new_phone={"", "Card details are required\n4\nProduct is unavailable."},
    )
    var_26.award_points(email=var_28, transaction=var_31)
    var_33 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_33).__module__}.{type(var_33).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_33.customers == {}
    var_34 = loyalty_.LoyaltyAccounts(accounts=var_33)
    assert isinstance(var_34, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_34.accounts).__module__}.{type(var_34.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_34.awarded_transactions == set()
    var_35 = "Invalid unit price."
    assert var_35 == "Invalid unit price."
    var_34.award_points(email=var_35, transaction=(-933, -2119))
    var_37 = loyalty_.LoyaltyAccounts(accounts=var_33)
    assert isinstance(var_37, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_37.accounts).__module__}.{type(var_37.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_37.awarded_transactions == set()
    var_38 = abs
    var_39 = loyalty_.LoyaltyAccounts(accounts=var_38)
    assert isinstance(var_39, loyalty_.LoyaltyAccounts)
    assert var_39.awarded_transactions == set()
    var_40 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_40).__module__}.{type(var_40).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_40.customers == {}
    var_41 = loyalty_.LoyaltyAccounts(accounts=var_40)
    assert isinstance(var_41, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_41.accounts).__module__}.{type(var_41.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_41.awarded_transactions == set()
    var_42 = "unit price5Quantity must be a positive integer."
    assert var_42 == "unit price5Quantity must be a positive integer."
    var_43 = "max_stock4Invalid weight.4Incorrect password. "
    assert var_43 == "max_stock4Invalid weight.4Incorrect password. "
    var_44 = "payment_method"
    assert var_44 == "payment_method"
    var_45 = var_40.update_customer(
        email=var_43,
        current_password=-2759,
        new_name=var_42,
        new_email=None,
        new_phone=var_44,
        new_password=True,
    )
    var_46 = var_41.award_points(email=var_42, transaction=var_45)
    var_41.award_points(email=var_42, transaction=var_46)
    var_48 = loyalty_.LoyaltyAccounts(accounts=var_40)
    assert isinstance(var_48, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_48.accounts).__module__}.{type(var_48.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_48.awarded_transactions == set()
    var_49 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_49).__module__}.{type(var_49).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_49.customers == {}
    var_50 = loyalty_.LoyaltyAccounts(accounts=var_49)
    assert isinstance(var_50, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_50.accounts).__module__}.{type(var_50.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_50.awarded_transactions == set()
    var_51 = "Invalid unit price."
    assert var_51 == "Invalid unit price."
    var_50.award_points(email=var_51, transaction=(-933, -2119))
    var_53 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_53, loyalty_.LoyaltyAccounts)
    assert var_53.accounts == b"\t\x9b\x051"
    assert var_53.awarded_transactions == set()
    var_10.award_points(email={"refund_amount": 0}, transaction=())


@pytest.mark.xfail(strict=True)
def test_66():
    var_0 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_0, loyalty_.LoyaltyAccounts)
    assert var_0.accounts == b"\t\x9b\x051"
    assert var_0.awarded_transactions == set()
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_1 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_1).__module__}.{type(var_1).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.customers == {}
    var_1.login_customer(email=var_1, password=b"\x19\xd3\xc3'i\xe2\xeb6")


@pytest.mark.xfail(strict=True)
def test_67():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "unit price5Quantity must be a positive integer."
    assert var_2 == "unit price5Quantity must be a positive integer."
    var_3 = "max_stock4Invalid weight.4Incorrect password. "
    assert var_3 == "max_stock4Invalid weight.4Incorrect password. "
    var_4 = "payment_method"
    assert var_4 == "payment_method"
    var_5 = var_0.update_customer(
        email=var_3,
        current_password=-2759,
        new_name=var_2,
        new_email=None,
        new_phone=var_4,
        new_password=True,
    )
    var_6 = var_1.award_points(email=var_2, transaction=var_5)
    var_1.award_points(email=var_2, transaction=var_6)
    var_8 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_8, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_8.accounts).__module__}.{type(var_8.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.awarded_transactions == set()
    var_9 = "2f;|cm~"
    assert var_9 == "2f;|cm~"
    var_10 = var_1.award_points(email=var_4, transaction=var_3)
    var_1.award_points(email=var_0, transaction=var_10)


@pytest.mark.xfail(strict=True)
def test_68():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_2, loyalty_.LoyaltyAccounts)
    assert var_2.accounts == b"\t\x9b\x051"
    assert var_2.awarded_transactions == set()
    var_3 = "}g"
    assert var_3 == "}g"
    var_4 = "Passwords do not match"
    assert var_4 == "Passwords do not match"
    var_5 = "\t"
    assert var_5 == "\t"
    var_6 = var_0.update_customer(
        email=var_4,
        current_password="jz2",
        new_name=var_3,
        new_email=var_5,
        new_phone={"", "Card details are required\n4\nProduct is unavailable."},
    )
    var_1.award_points(email=var_3, transaction=var_6)
    var_8 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_8).__module__}.{type(var_8).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.customers == {}
    var_9 = loyalty_.LoyaltyAccounts(accounts=var_8)
    assert isinstance(var_9, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_9.accounts).__module__}.{type(var_9.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_9.awarded_transactions == set()
    var_10 = "unit price5Quantity must be a positive integer."
    assert var_10 == "unit price5Quantity must be a positive integer."
    var_11 = "max_stock4Invalid weight.4Incorrect password. "
    assert var_11 == "max_stock4Invalid weight.4Incorrect password. "
    var_12 = "payment_method"
    assert var_12 == "payment_method"
    var_13 = var_8.update_customer(
        email=var_11,
        current_password=-2759,
        new_name=var_10,
        new_email=None,
        new_phone=var_12,
        new_password=True,
    )
    var_14 = var_9.award_points(email=var_10, transaction=var_13)
    var_9.award_points(email=var_10, transaction=var_14)
    var_16 = abs
    var_17 = loyalty_.LoyaltyAccounts(accounts=var_16)
    assert isinstance(var_17, loyalty_.LoyaltyAccounts)
    assert var_17.awarded_transactions == set()
    var_2.award_points(email=complex(-23.5, 917.3635961), transaction=var_6)


@pytest.mark.xfail(strict=True)
def test_69():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "Invalid unit price."
    assert var_2 == "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_4, loyalty_.LoyaltyAccounts)
    assert var_4.accounts == b"\t\x9b\x051"
    assert var_4.awarded_transactions == set()
    var_5 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_5).__module__}.{type(var_5).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_5.customers == {}
    var_6 = loyalty_.LoyaltyAccounts(accounts=var_5)
    assert isinstance(var_6, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_6.accounts).__module__}.{type(var_6.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_6.awarded_transactions == set()
    var_7 = "unit price5Quantity must be a positive integer."
    assert var_7 == "unit price5Quantity must be a positive integer."
    var_8 = "max_stock4Invalid weight.4Incorrect password. "
    assert var_8 == "max_stock4Invalid weight.4Incorrect password. "
    var_9 = "payment_method"
    assert var_9 == "payment_method"
    var_10 = var_5.update_customer(
        email=var_8,
        current_password=-2759,
        new_name=var_7,
        new_email=None,
        new_phone=var_9,
        new_password=True,
    )
    var_11 = var_6.award_points(email=var_7, transaction=var_10)
    var_6.award_points(email=var_7, transaction=var_11)
    var_13 = loyalty_.LoyaltyAccounts(accounts=var_5)
    assert isinstance(var_13, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_13.accounts).__module__}.{type(var_13.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_13.awarded_transactions == set()
    var_14 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_14).__module__}.{type(var_14).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_14.customers == {}
    var_15 = loyalty_.LoyaltyAccounts(accounts=var_14)
    assert isinstance(var_15, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_15.accounts).__module__}.{type(var_15.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_15.awarded_transactions == set()
    var_4.award_points(email=var_2, transaction=var_7)


@pytest.mark.xfail(strict=True)
def test_70():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "Invalid unit price."
    assert var_2 == "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_4).__module__}.{type(var_4).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_4.customers == {}
    var_5 = loyalty_.LoyaltyAccounts(accounts=var_4)
    assert isinstance(var_5, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_5.accounts).__module__}.{type(var_5.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_5.awarded_transactions == set()
    var_6 = "Invalid unit price."
    assert var_6 == "Invalid unit price."
    var_5.award_points(email=var_6, transaction=(-933, -2119))
    var_8 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_8, loyalty_.LoyaltyAccounts)
    assert var_8.accounts == b"\t\x9b\x051"
    assert var_8.awarded_transactions == set()
    var_9 = loyalty_.LoyaltyAccounts(accounts=var_4)
    assert isinstance(var_9, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_9.accounts).__module__}.{type(var_9.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_9.awarded_transactions == set()
    var_10 = abs
    var_11 = loyalty_.LoyaltyAccounts(accounts=var_10)
    assert isinstance(var_11, loyalty_.LoyaltyAccounts)
    assert var_11.awarded_transactions == set()
    var_12 = loyalty_.LoyaltyAccounts(accounts=var_4)
    assert isinstance(var_12, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_12.accounts).__module__}.{type(var_12.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_12.awarded_transactions == set()
    var_13 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_13, loyalty_.LoyaltyAccounts)
    assert var_13.accounts == b"\t\x9b\x051"
    assert var_13.awarded_transactions == set()
    var_14 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_14).__module__}.{type(var_14).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_14.customers == {}
    var_15 = loyalty_.LoyaltyAccounts(accounts=var_14)
    assert isinstance(var_15, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_15.accounts).__module__}.{type(var_15.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_15.awarded_transactions == set()
    var_16 = "Invalid unit price."
    assert var_16 == "Invalid unit price."
    var_15.award_points(email=var_16, transaction=(-933, -2119))
    var_18 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_18, loyalty_.LoyaltyAccounts)
    assert var_18.accounts == b"\t\x9b\x051"
    assert var_18.awarded_transactions == set()
    var_19 = loyalty_.LoyaltyAccounts(accounts=var_14)
    assert isinstance(var_19, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_19.accounts).__module__}.{type(var_19.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_19.awarded_transactions == set()
    var_20 = loyalty_.LoyaltyAccounts(accounts=None)
    assert isinstance(var_20, loyalty_.LoyaltyAccounts)
    assert var_20.accounts is None
    assert var_20.awarded_transactions == set()
    var_21 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_21).__module__}.{type(var_21).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_21.customers == {}
    var_22 = loyalty_.LoyaltyAccounts(accounts=var_21)
    assert isinstance(var_22, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_22.accounts).__module__}.{type(var_22.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_22.awarded_transactions == set()
    var_23 = "unit price5Quantity must be a positive integer."
    assert var_23 == "unit price5Quantity must be a positive integer."
    var_24 = "max_stock4Invalid weight.4Incorrect password. "
    assert var_24 == "max_stock4Invalid weight.4Incorrect password. "
    var_25 = "payment_method"
    assert var_25 == "payment_method"
    var_26 = var_21.update_customer(
        email=var_24,
        current_password=-2759,
        new_name=var_23,
        new_email=None,
        new_phone=var_25,
        new_password=True,
    )
    var_27 = var_22.award_points(email=var_23, transaction=var_26)
    var_22.award_points(email=var_23, transaction=var_27)
    var_29 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_29).__module__}.{type(var_29).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_29.customers == {}
    var_30 = loyalty_.LoyaltyAccounts(accounts=var_29)
    assert isinstance(var_30, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_30.accounts).__module__}.{type(var_30.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_30.awarded_transactions == set()
    var_31 = "Invalid unit price."
    assert var_31 == "Invalid unit price."
    var_30.award_points(email=var_31, transaction=(-933, -2119))
    var_33 = loyalty_.LoyaltyAccounts(accounts=var_29)
    assert isinstance(var_33, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_33.accounts).__module__}.{type(var_33.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_33.awarded_transactions == set()
    var_34 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_34).__module__}.{type(var_34).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_34.customers == {}
    var_35 = loyalty_.LoyaltyAccounts(accounts=var_34)
    assert isinstance(var_35, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_35.accounts).__module__}.{type(var_35.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_35.awarded_transactions == set()
    var_36 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_36).__module__}.{type(var_36).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_36.customers == {}
    var_37 = loyalty_.LoyaltyAccounts(accounts=var_36)
    assert isinstance(var_37, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_37.accounts).__module__}.{type(var_37.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_37.awarded_transactions == set()
    var_38 = "Invalid unit price."
    assert var_38 == "Invalid unit price."
    var_37.award_points(email=var_38, transaction=(-933, -2119))
    var_40 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_40, loyalty_.LoyaltyAccounts)
    assert var_40.accounts == b"\t\x9b\x051"
    assert var_40.awarded_transactions == set()
    var_41 = loyalty_.LoyaltyAccounts(accounts=var_36)
    assert isinstance(var_41, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_41.accounts).__module__}.{type(var_41.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_41.awarded_transactions == set()
    var_42 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_42).__module__}.{type(var_42).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_42.customers == {}
    var_43 = loyalty_.LoyaltyAccounts(accounts=var_42)
    assert isinstance(var_43, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_43.accounts).__module__}.{type(var_43.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_43.awarded_transactions == set()
    var_44 = "unit price5Quantity must be a positive integer."
    assert var_44 == "unit price5Quantity must be a positive integer."
    var_45 = "max_stock4Invalid weight.4Incorrect password. "
    assert var_45 == "max_stock4Invalid weight.4Incorrect password. "
    var_46 = "payment_method"
    assert var_46 == "payment_method"
    var_47 = var_42.update_customer(
        email=var_45,
        current_password=-2759,
        new_name=var_44,
        new_email=None,
        new_phone=var_46,
        new_password=True,
    )
    var_48 = var_43.award_points(email=var_44, transaction=var_47)
    var_43.award_points(email=var_44, transaction=var_48)
    var_50 = loyalty_.LoyaltyAccounts(accounts=var_42)
    assert isinstance(var_50, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_50.accounts).__module__}.{type(var_50.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_50.awarded_transactions == set()
    var_51 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_51).__module__}.{type(var_51).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_51.customers == {}
    var_52 = loyalty_.LoyaltyAccounts(accounts=var_51)
    assert isinstance(var_52, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_52.accounts).__module__}.{type(var_52.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_52.awarded_transactions == set()
    var_53 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_53, loyalty_.LoyaltyAccounts)
    assert var_53.accounts == b"\t\x9b\x051"
    assert var_53.awarded_transactions == set()
    var_54 = "}g"
    assert var_54 == "}g"
    var_55 = "Passwords do not match"
    assert var_55 == "Passwords do not match"
    var_56 = "\t"
    assert var_56 == "\t"
    var_57 = var_51.update_customer(
        email=var_55,
        current_password="jz2",
        new_name=var_54,
        new_email=var_56,
        new_phone={"", "Card details are required\n4\nProduct is unavailable."},
    )
    var_52.award_points(email=var_54, transaction=var_57)
    var_53.award_points(
        email=[], transaction={1117, "promo_type available", 'd<=W{j;:5wH ~M3=4"b'}
    )


@pytest.mark.xfail(strict=True)
def test_71():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_2).__module__}.{type(var_2).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_2.customers == {}
    var_3 = loyalty_.LoyaltyAccounts(accounts=var_2)
    assert isinstance(var_3, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_3.accounts).__module__}.{type(var_3.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_3.awarded_transactions == set()
    var_4 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_4, loyalty_.LoyaltyAccounts)
    assert var_4.accounts == b"\t\x9b\x051"
    assert var_4.awarded_transactions == set()
    var_5 = "}g"
    assert var_5 == "}g"
    var_6 = "Passwords do not match"
    assert var_6 == "Passwords do not match"
    var_7 = "\t"
    assert var_7 == "\t"
    var_8 = var_2.update_customer(
        email=var_6,
        current_password="jz2",
        new_name=var_5,
        new_email=var_7,
        new_phone={"", "Card details are required\n4\nProduct is unavailable."},
    )
    var_3.award_points(email=var_5, transaction=var_8)
    var_4.award_points(email=var_6, transaction=var_4)


@pytest.mark.xfail(strict=True)
def test_72():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "Invalid unit price."
    assert var_2 == "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_4).__module__}.{type(var_4).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_4.customers == {}
    var_5 = loyalty_.LoyaltyAccounts(accounts=var_4)
    assert isinstance(var_5, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_5.accounts).__module__}.{type(var_5.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_5.awarded_transactions == set()
    var_1.award_points(email=(), transaction=complex(516.7, -649.5))


@pytest.mark.xfail(strict=True)
def test_73():
    var_0 = abs
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_2).__module__}.{type(var_2).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_2.customers == {}
    var_3 = loyalty_.LoyaltyAccounts(accounts=var_2)
    assert isinstance(var_3, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_3.accounts).__module__}.{type(var_3.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_3.awarded_transactions == set()
    var_4 = "Invalid unit price."
    assert var_4 == "Invalid unit price."
    var_3.award_points(email=var_4, transaction=(-933, -2119))
    var_6 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_6, loyalty_.LoyaltyAccounts)
    assert var_6.accounts == b"\t\x9b\x051"
    assert var_6.awarded_transactions == set()
    var_7 = loyalty_.LoyaltyAccounts(accounts=var_2)
    assert isinstance(var_7, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_7.accounts).__module__}.{type(var_7.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_7.awarded_transactions == set()
    var_8 = loyalty_.LoyaltyAccounts(accounts=None)
    assert isinstance(var_8, loyalty_.LoyaltyAccounts)
    assert var_8.accounts is None
    assert var_8.awarded_transactions == set()
    var_9 = loyalty_.LoyaltyAccounts(accounts=var_2)
    assert isinstance(var_9, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_9.accounts).__module__}.{type(var_9.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_9.awarded_transactions == set()
    var_10 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_10).__module__}.{type(var_10).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_10.customers == {}
    var_11 = loyalty_.LoyaltyAccounts(accounts=var_10)
    assert isinstance(var_11, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_11.accounts).__module__}.{type(var_11.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_11.awarded_transactions == set()
    var_12 = "Invalid unit price."
    assert var_12 == "Invalid unit price."
    var_11.award_points(email=var_12, transaction=(-933, -2119))
    var_14 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_14, loyalty_.LoyaltyAccounts)
    assert var_14.accounts == b"\t\x9b\x051"
    assert var_14.awarded_transactions == set()
    var_15 = loyalty_.LoyaltyAccounts(accounts=var_10)
    assert isinstance(var_15, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_15.accounts).__module__}.{type(var_15.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_15.awarded_transactions == set()
    var_16 = abs
    var_17 = loyalty_.LoyaltyAccounts(accounts=var_16)
    assert isinstance(var_17, loyalty_.LoyaltyAccounts)
    assert var_17.awarded_transactions == set()
    var_18 = loyalty_.LoyaltyAccounts(accounts=var_10)
    assert isinstance(var_18, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_18.accounts).__module__}.{type(var_18.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_18.awarded_transactions == set()
    var_19 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_19).__module__}.{type(var_19).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_19.customers == {}
    var_20 = loyalty_.LoyaltyAccounts(accounts=var_19)
    assert isinstance(var_20, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_20.accounts).__module__}.{type(var_20.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_20.awarded_transactions == set()
    var_21 = "Invalid unit price."
    assert var_21 == "Invalid unit price."
    var_20.award_points(email=var_21, transaction=(-933, -2119))
    var_23 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_23).__module__}.{type(var_23).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_23.customers == {}
    var_24 = loyalty_.LoyaltyAccounts(accounts=var_23)
    assert isinstance(var_24, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_24.accounts).__module__}.{type(var_24.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_24.awarded_transactions == set()
    var_25 = "Invalid unit price."
    assert var_25 == "Invalid unit price."
    var_24.award_points(email=var_25, transaction=(-933, -2119))
    var_27 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_27, loyalty_.LoyaltyAccounts)
    assert var_27.accounts == b"\t\x9b\x051"
    assert var_27.awarded_transactions == set()
    var_28 = loyalty_.LoyaltyAccounts(accounts=var_23)
    assert isinstance(var_28, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_28.accounts).__module__}.{type(var_28.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_28.awarded_transactions == set()
    var_29 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_29).__module__}.{type(var_29).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_29.customers == {}
    var_30 = loyalty_.LoyaltyAccounts(accounts=var_29)
    assert isinstance(var_30, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_30.accounts).__module__}.{type(var_30.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_30.awarded_transactions == set()
    var_31 = "unit price5Quantity must be a positive integer."
    assert var_31 == "unit price5Quantity must be a positive integer."
    var_32 = "max_stock4Invalid weight.4Incorrect password. "
    assert var_32 == "max_stock4Invalid weight.4Incorrect password. "
    var_33 = "payment_method"
    assert var_33 == "payment_method"
    var_34 = var_29.update_customer(
        email=var_32,
        current_password=-2759,
        new_name=var_31,
        new_email=None,
        new_phone=var_33,
        new_password=True,
    )
    var_35 = var_30.award_points(email=var_31, transaction=var_34)
    var_30.award_points(email=var_31, transaction=var_35)
    var_37 = "Invalid transaction ID"
    assert var_37 == "Invalid transaction ID"
    var_29.login_customer(email=complex(-1007.40414, -1667.38), password=[])


@pytest.mark.xfail(strict=True)
def test_74():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "Invalid unit price."
    assert var_2 == "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_4, loyalty_.LoyaltyAccounts)
    assert var_4.accounts == b"\t\x9b\x051"
    assert var_4.awarded_transactions == set()
    var_5 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_5, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_5.accounts).__module__}.{type(var_5.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_5.awarded_transactions == set()
    var_6 = loyalty_.LoyaltyAccounts(accounts=None)
    assert isinstance(var_6, loyalty_.LoyaltyAccounts)
    assert var_6.accounts is None
    assert var_6.awarded_transactions == set()
    var_7 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_7, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_7.accounts).__module__}.{type(var_7.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_7.awarded_transactions == set()
    var_8 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_8).__module__}.{type(var_8).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.customers == {}
    var_9 = loyalty_.LoyaltyAccounts(accounts=var_8)
    assert isinstance(var_9, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_9.accounts).__module__}.{type(var_9.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_9.awarded_transactions == set()
    var_10 = "Invalid unit price."
    assert var_10 == "Invalid unit price."
    var_9.award_points(email=var_10, transaction=(-933, -2119))
    var_12 = loyalty_.LoyaltyAccounts(accounts=var_8)
    assert isinstance(var_12, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_12.accounts).__module__}.{type(var_12.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_12.awarded_transactions == set()
    var_13 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_13, loyalty_.LoyaltyAccounts)
    assert var_13.accounts == b"\t\x9b\x051"
    assert var_13.awarded_transactions == set()
    var_14 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_14).__module__}.{type(var_14).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_14.customers == {}
    var_15 = loyalty_.LoyaltyAccounts(accounts=var_14)
    assert isinstance(var_15, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_15.accounts).__module__}.{type(var_15.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_15.awarded_transactions == set()
    var_16 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_16).__module__}.{type(var_16).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_16.customers == {}
    var_17 = loyalty_.LoyaltyAccounts(accounts=var_16)
    assert isinstance(var_17, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_17.accounts).__module__}.{type(var_17.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_17.awarded_transactions == set()
    var_18 = "unit price5Quantity must be a positive integer."
    assert var_18 == "unit price5Quantity must be a positive integer."
    var_19 = "max_stock4Invalid weight.4Incorrect password. "
    assert var_19 == "max_stock4Invalid weight.4Incorrect password. "
    var_20 = "payment_method"
    assert var_20 == "payment_method"
    var_21 = var_16.update_customer(
        email=var_19,
        current_password=-2759,
        new_name=var_18,
        new_email=None,
        new_phone=var_20,
        new_password=True,
    )
    var_22 = var_17.award_points(email=var_18, transaction=var_21)
    var_17.award_points(email=var_18, transaction=var_22)
    var_24 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_24).__module__}.{type(var_24).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_24.customers == {}
    var_25 = loyalty_.LoyaltyAccounts(accounts=var_24)
    assert isinstance(var_25, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_25.accounts).__module__}.{type(var_25.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_25.awarded_transactions == set()
    var_26 = "Invalid unit price."
    assert var_26 == "Invalid unit price."
    var_25.award_points(email=var_26, transaction=(-933, -2119))
    var_28 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_28).__module__}.{type(var_28).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_28.customers == {}
    var_29 = loyalty_.LoyaltyAccounts(accounts=var_28)
    assert isinstance(var_29, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_29.accounts).__module__}.{type(var_29.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_29.awarded_transactions == set()
    var_30 = "Invalid unit price."
    assert var_30 == "Invalid unit price."
    var_29.award_points(email=var_30, transaction=(-933, -2119))
    var_32 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_32, loyalty_.LoyaltyAccounts)
    assert var_32.accounts == b"\t\x9b\x051"
    assert var_32.awarded_transactions == set()
    var_33 = loyalty_.LoyaltyAccounts(accounts=var_28)
    assert isinstance(var_33, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_33.accounts).__module__}.{type(var_33.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_33.awarded_transactions == set()
    var_34 = loyalty_.LoyaltyAccounts(accounts=None)
    assert isinstance(var_34, loyalty_.LoyaltyAccounts)
    assert var_34.accounts is None
    assert var_34.awarded_transactions == set()
    var_35 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_35).__module__}.{type(var_35).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_35.customers == {}
    var_36 = loyalty_.LoyaltyAccounts(accounts=var_35)
    assert isinstance(var_36, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_36.accounts).__module__}.{type(var_36.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_36.awarded_transactions == set()
    var_37 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_37, loyalty_.LoyaltyAccounts)
    assert var_37.accounts == b"\t\x9b\x051"
    assert var_37.awarded_transactions == set()
    var_38 = "}g"
    assert var_38 == "}g"
    var_39 = "Passwords do not match"
    assert var_39 == "Passwords do not match"
    var_40 = "\t"
    assert var_40 == "\t"
    var_41 = var_35.update_customer(
        email=var_39,
        current_password="jz2",
        new_name=var_38,
        new_email=var_40,
        new_phone={"", "Card details are required\n4\nProduct is unavailable."},
    )
    var_36.award_points(email=var_38, transaction=var_41)
    var_43 = lambda *args, **kwargs: "NT\x0c>=]N`4-XJ"
    var_44 = ""
    assert var_44 == ""
    var_45 = "/iPD"
    assert var_45 == "/iPD"
    var_46 = float
    var_47 = var_8.register_customer(
        name=var_44,
        email=var_26,
        phone=var_45,
        password=var_32,
        confirm_password=var_46,
    )
    var_15.award_points(email=var_43, transaction=var_47)


@pytest.mark.xfail(strict=True)
def test_75():
    var_0 = loyalty_.LoyaltyAccounts(accounts=None)
    assert isinstance(var_0, loyalty_.LoyaltyAccounts)
    assert var_0.accounts is None
    assert var_0.awarded_transactions == set()
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_1 = "J9Q6U"
    assert var_1 == "J9Q6U"
    var_2 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_2).__module__}.{type(var_2).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_2.customers == {}
    var_3 = "Unit price must be greater than zero..Card has expired.damaged"
    assert var_3 == "Unit price must be greater than zero..Card has expired.damaged"
    var_4 = var_2.login_customer(email=var_1, password=var_3)
    var_0.award_points(email=var_1, transaction=var_4)


@pytest.mark.xfail(strict=True)
def test_76():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "unit price5Quantity must be a positive integer."
    assert var_2 == "unit price5Quantity must be a positive integer."
    var_3 = "max_stock4Invalid weight.4Incorrect password. "
    assert var_3 == "max_stock4Invalid weight.4Incorrect password. "
    var_4 = "payment_method"
    assert var_4 == "payment_method"
    var_5 = var_0.update_customer(
        email=var_3,
        current_password=-2759,
        new_name=var_2,
        new_email=None,
        new_phone=var_4,
        new_password=True,
    )
    var_6 = var_1.award_points(email=var_2, transaction=var_5)
    var_1.award_points(email=var_2, transaction=var_6)
    var_8 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_8, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_8.accounts).__module__}.{type(var_8.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.awarded_transactions == set()
    var_9 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_9).__module__}.{type(var_9).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_9.customers == {}
    var_10 = loyalty_.LoyaltyAccounts(accounts=var_9)
    assert isinstance(var_10, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_10.accounts).__module__}.{type(var_10.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_10.awarded_transactions == set()
    var_11 = "unit price5Quantity must be a positive integer."
    assert var_11 == "unit price5Quantity must be a positive integer."
    var_12 = "max_stock4Invalid weight.4Incorrect password. "
    assert var_12 == "max_stock4Invalid weight.4Incorrect password. "
    var_13 = "payment_method"
    assert var_13 == "payment_method"
    var_14 = var_9.update_customer(
        email=var_12,
        current_password=-2759,
        new_name=var_11,
        new_email=None,
        new_phone=var_13,
        new_password=True,
    )
    var_15 = var_10.award_points(email=var_11, transaction=var_14)
    var_10.award_points(email=var_11, transaction=var_15)
    var_17 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_17).__module__}.{type(var_17).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_17.customers == {}
    var_18 = loyalty_.LoyaltyAccounts(accounts=var_17)
    assert isinstance(var_18, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_18.accounts).__module__}.{type(var_18.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_18.awarded_transactions == set()
    var_19 = "Invalid unit price."
    assert var_19 == "Invalid unit price."
    var_18.award_points(email=var_19, transaction=(-933, -2119))
    var_21 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_21, loyalty_.LoyaltyAccounts)
    assert var_21.accounts == b"\t\x9b\x051"
    assert var_21.awarded_transactions == set()
    var_22 = loyalty_.LoyaltyAccounts(accounts=var_17)
    assert isinstance(var_22, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_22.accounts).__module__}.{type(var_22.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_22.awarded_transactions == set()
    var_23 = abs
    var_24 = loyalty_.LoyaltyAccounts(accounts=var_23)
    assert isinstance(var_24, loyalty_.LoyaltyAccounts)
    assert var_24.awarded_transactions == set()
    var_25 = loyalty_.LoyaltyAccounts(accounts=var_17)
    assert isinstance(var_25, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_25.accounts).__module__}.{type(var_25.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_25.awarded_transactions == set()
    var_26 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_26).__module__}.{type(var_26).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_26.customers == {}
    var_27 = loyalty_.LoyaltyAccounts(accounts=var_26)
    assert isinstance(var_27, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_27.accounts).__module__}.{type(var_27.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_27.awarded_transactions == set()
    var_28 = "Invalid unit price."
    assert var_28 == "Invalid unit price."
    var_27.award_points(email=var_28, transaction=(-933, -2119))
    var_30 = loyalty_.LoyaltyAccounts(accounts=var_26)
    assert isinstance(var_30, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_30.accounts).__module__}.{type(var_30.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_30.awarded_transactions == set()
    var_31 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_31).__module__}.{type(var_31).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_31.customers == {}
    var_32 = loyalty_.LoyaltyAccounts(accounts=var_31)
    assert isinstance(var_32, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_32.accounts).__module__}.{type(var_32.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_32.awarded_transactions == set()
    var_33 = "Invalid unit price."
    assert var_33 == "Invalid unit price."
    var_32.award_points(email=var_33, transaction=(-933, -2119))
    var_35 = abs
    var_36 = loyalty_.LoyaltyAccounts(accounts=var_35)
    assert isinstance(var_36, loyalty_.LoyaltyAccounts)
    assert var_36.awarded_transactions == set()
    var_37 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_37, loyalty_.LoyaltyAccounts)
    assert var_37.accounts == b"\t\x9b\x051"
    assert var_37.awarded_transactions == set()
    var_37.award_points(email=var_3, transaction=var_6)


@pytest.mark.xfail(strict=True)
def test_77():
    var_0 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_0, loyalty_.LoyaltyAccounts)
    assert var_0.accounts == b"\t\x9b\x051"
    assert var_0.awarded_transactions == set()
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_1 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_1).__module__}.{type(var_1).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.customers == {}
    var_2 = loyalty_.LoyaltyAccounts(accounts=var_1)
    assert isinstance(var_2, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_2.accounts).__module__}.{type(var_2.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_2.awarded_transactions == set()
    var_3 = "unit price5Quantity must be a positive integer."
    assert var_3 == "unit price5Quantity must be a positive integer."
    var_4 = "max_stock4Invalid weight.4Incorrect password. "
    assert var_4 == "max_stock4Invalid weight.4Incorrect password. "
    var_5 = "payment_method"
    assert var_5 == "payment_method"
    var_6 = var_1.update_customer(
        email=var_4,
        current_password=-2759,
        new_name=var_3,
        new_email=None,
        new_phone=var_5,
        new_password=True,
    )
    var_7 = var_2.award_points(email=var_3, transaction=var_6)
    var_2.award_points(email=var_3, transaction=var_7)
    var_9 = loyalty_.LoyaltyAccounts(accounts=var_1)
    assert isinstance(var_9, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_9.accounts).__module__}.{type(var_9.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_9.awarded_transactions == set()
    var_10 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_10).__module__}.{type(var_10).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_10.customers == {}
    var_11 = loyalty_.LoyaltyAccounts(accounts=var_10)
    assert isinstance(var_11, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_11.accounts).__module__}.{type(var_11.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_11.awarded_transactions == set()
    var_12 = "Invalid unit price."
    assert var_12 == "Invalid unit price."
    var_11.award_points(email=var_12, transaction=(-933, -2119))
    var_14 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_14, loyalty_.LoyaltyAccounts)
    assert var_14.accounts == b"\t\x9b\x051"
    assert var_14.awarded_transactions == set()
    var_15 = loyalty_.LoyaltyAccounts(accounts=var_10)
    assert isinstance(var_15, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_15.accounts).__module__}.{type(var_15.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_15.awarded_transactions == set()
    var_16 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_16).__module__}.{type(var_16).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_16.customers == {}
    var_17 = loyalty_.LoyaltyAccounts(accounts=var_16)
    assert isinstance(var_17, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_17.accounts).__module__}.{type(var_17.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_17.awarded_transactions == set()
    var_18 = "Invalid unit price."
    assert var_18 == "Invalid unit price."
    var_17.award_points(email=var_18, transaction=(-933, -2119))
    var_20 = loyalty_.LoyaltyAccounts(accounts=var_16)
    assert isinstance(var_20, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_20.accounts).__module__}.{type(var_20.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_20.awarded_transactions == set()
    var_21 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_21).__module__}.{type(var_21).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_21.customers == {}
    var_22 = loyalty_.LoyaltyAccounts(accounts=var_21)
    assert isinstance(var_22, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_22.accounts).__module__}.{type(var_22.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_22.awarded_transactions == set()
    var_23 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_23).__module__}.{type(var_23).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_23.customers == {}
    var_24 = loyalty_.LoyaltyAccounts(accounts=var_23)
    assert isinstance(var_24, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_24.accounts).__module__}.{type(var_24.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_24.awarded_transactions == set()
    var_25 = "Invalid unit price."
    assert var_25 == "Invalid unit price."
    var_24.award_points(email=var_25, transaction=(-933, -2119))
    var_27 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_27, loyalty_.LoyaltyAccounts)
    assert var_27.accounts == b"\t\x9b\x051"
    assert var_27.awarded_transactions == set()
    var_28 = loyalty_.LoyaltyAccounts(accounts=var_23)
    assert isinstance(var_28, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_28.accounts).__module__}.{type(var_28.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_28.awarded_transactions == set()
    var_29 = loyalty_.LoyaltyAccounts(accounts=None)
    assert isinstance(var_29, loyalty_.LoyaltyAccounts)
    assert var_29.accounts is None
    assert var_29.awarded_transactions == set()
    var_30 = loyalty_.LoyaltyAccounts(accounts=var_23)
    assert isinstance(var_30, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_30.accounts).__module__}.{type(var_30.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_30.awarded_transactions == set()
    var_31 = abs
    var_32 = loyalty_.LoyaltyAccounts(accounts=var_31)
    assert isinstance(var_32, loyalty_.LoyaltyAccounts)
    assert var_32.awarded_transactions == set()
    var_33 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_33).__module__}.{type(var_33).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_33.customers == {}
    var_34 = loyalty_.LoyaltyAccounts(accounts=var_33)
    assert isinstance(var_34, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_34.accounts).__module__}.{type(var_34.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_34.awarded_transactions == set()
    var_35 = "unit price5Quantity must be a positive integer."
    assert var_35 == "unit price5Quantity must be a positive integer."
    var_36 = "max_stock4Invalid weight.4Incorrect password. "
    assert var_36 == "max_stock4Invalid weight.4Incorrect password. "
    var_37 = "payment_method"
    assert var_37 == "payment_method"
    var_38 = var_33.update_customer(
        email=var_36,
        current_password=-2759,
        new_name=var_35,
        new_email=None,
        new_phone=var_37,
        new_password=True,
    )
    var_39 = var_34.award_points(email=var_35, transaction=var_38)
    var_34.award_points(email=var_35, transaction=var_39)
    var_11.award_points(email=var_30, transaction=775)


@pytest.mark.xfail(strict=True)
def test_78():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "Invalid unit price."
    assert var_2 == "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_4, loyalty_.LoyaltyAccounts)
    assert var_4.accounts == b"\t\x9b\x051"
    assert var_4.awarded_transactions == set()
    var_5 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_5, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_5.accounts).__module__}.{type(var_5.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_5.awarded_transactions == set()
    var_6 = abs
    var_7 = loyalty_.LoyaltyAccounts(accounts=var_6)
    assert isinstance(var_7, loyalty_.LoyaltyAccounts)
    assert var_7.awarded_transactions == set()
    var_8 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_8, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_8.accounts).__module__}.{type(var_8.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.awarded_transactions == set()
    var_9 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_9).__module__}.{type(var_9).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_9.customers == {}
    var_10 = loyalty_.LoyaltyAccounts(accounts=var_9)
    assert isinstance(var_10, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_10.accounts).__module__}.{type(var_10.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_10.awarded_transactions == set()
    var_11 = "Invalid unit price."
    assert var_11 == "Invalid unit price."
    var_10.award_points(email=var_11, transaction=(-933, -2119))
    var_13 = loyalty_.LoyaltyAccounts(accounts=var_9)
    assert isinstance(var_13, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_13.accounts).__module__}.{type(var_13.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_13.awarded_transactions == set()
    var_14 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_14).__module__}.{type(var_14).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_14.customers == {}
    var_15 = loyalty_.LoyaltyAccounts(accounts=var_14)
    assert isinstance(var_15, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_15.accounts).__module__}.{type(var_15.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_15.awarded_transactions == set()
    var_16 = "unit price5Quantity must be a positive integer."
    assert var_16 == "unit price5Quantity must be a positive integer."
    var_17 = "max_stock4Invalid weight.4Incorrect password. "
    assert var_17 == "max_stock4Invalid weight.4Incorrect password. "
    var_18 = "payment_method"
    assert var_18 == "payment_method"
    var_19 = var_14.update_customer(
        email=var_17,
        current_password=-2759,
        new_name=var_16,
        new_email=None,
        new_phone=var_18,
        new_password=True,
    )
    var_20 = var_15.award_points(email=var_16, transaction=var_19)
    var_15.award_points(email=var_16, transaction=var_20)
    var_22 = loyalty_.LoyaltyAccounts(accounts=var_14)
    assert isinstance(var_22, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_22.accounts).__module__}.{type(var_22.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_22.awarded_transactions == set()
    var_23 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_23).__module__}.{type(var_23).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_23.customers == {}
    var_24 = loyalty_.LoyaltyAccounts(accounts=var_23)
    assert isinstance(var_24, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_24.accounts).__module__}.{type(var_24.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_24.awarded_transactions == set()
    var_25 = "Invalid unit price."
    assert var_25 == "Invalid unit price."
    var_24.award_points(email=var_25, transaction=(-933, -2119))
    var_27 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_27).__module__}.{type(var_27).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_27.customers == {}
    var_28 = loyalty_.LoyaltyAccounts(accounts=var_27)
    assert isinstance(var_28, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_28.accounts).__module__}.{type(var_28.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_28.awarded_transactions == set()
    var_29 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_29).__module__}.{type(var_29).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_29.customers == {}
    var_30 = loyalty_.LoyaltyAccounts(accounts=var_29)
    assert isinstance(var_30, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_30.accounts).__module__}.{type(var_30.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_30.awarded_transactions == set()
    var_31 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_31, loyalty_.LoyaltyAccounts)
    assert var_31.accounts == b"\t\x9b\x051"
    assert var_31.awarded_transactions == set()
    var_32 = "}g"
    assert var_32 == "}g"
    var_33 = "Passwords do not match"
    assert var_33 == "Passwords do not match"
    var_34 = "\t"
    assert var_34 == "\t"
    var_35 = var_29.update_customer(
        email=var_33,
        current_password="jz2",
        new_name=var_32,
        new_email=var_34,
        new_phone={"", "Card details are required\n4\nProduct is unavailable."},
    )
    var_30.award_points(email=var_32, transaction=var_35)
    var_37 = var_0.register_customer(
        name=var_18,
        email=var_2,
        phone=var_32,
        password=complex(1449.86039, 1097.454826),
        confirm_password="original_total,Item updated and basket total recalculated.",
    )
    var_13.award_points(email=complex(-4118.4610892, -2319.7768), transaction=var_37)


@pytest.mark.xfail(strict=True)
def test_79():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "Invalid unit price."
    assert var_2 == "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_4, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_4.accounts).__module__}.{type(var_4.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_4.awarded_transactions == set()
    var_5 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_5).__module__}.{type(var_5).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_5.customers == {}
    var_6 = loyalty_.LoyaltyAccounts(accounts=var_5)
    assert isinstance(var_6, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_6.accounts).__module__}.{type(var_6.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_6.awarded_transactions == set()
    var_7 = "Invalid unit price."
    assert var_7 == "Invalid unit price."
    var_6.award_points(email=var_7, transaction=(-933, -2119))
    var_9 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_9, loyalty_.LoyaltyAccounts)
    assert var_9.accounts == b"\t\x9b\x051"
    assert var_9.awarded_transactions == set()
    var_10 = loyalty_.LoyaltyAccounts(accounts=var_5)
    assert isinstance(var_10, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_10.accounts).__module__}.{type(var_10.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_10.awarded_transactions == set()
    var_11 = abs
    var_12 = loyalty_.LoyaltyAccounts(accounts=var_11)
    assert isinstance(var_12, loyalty_.LoyaltyAccounts)
    assert var_12.awarded_transactions == set()
    var_13 = loyalty_.LoyaltyAccounts(accounts=var_5)
    assert isinstance(var_13, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_13.accounts).__module__}.{type(var_13.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_13.awarded_transactions == set()
    var_14 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_14).__module__}.{type(var_14).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_14.customers == {}
    var_15 = loyalty_.LoyaltyAccounts(accounts=var_14)
    assert isinstance(var_15, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_15.accounts).__module__}.{type(var_15.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_15.awarded_transactions == set()
    var_16 = "unit price5Quantity must be a positive integer."
    assert var_16 == "unit price5Quantity must be a positive integer."
    var_17 = "max_stock4Invalid weight.4Incorrect password. "
    assert var_17 == "max_stock4Invalid weight.4Incorrect password. "
    var_18 = "payment_method"
    assert var_18 == "payment_method"
    var_19 = var_14.update_customer(
        email=var_17,
        current_password=-2759,
        new_name=var_16,
        new_email=None,
        new_phone=var_18,
        new_password=True,
    )
    var_20 = var_15.award_points(email=var_16, transaction=var_19)
    var_15.award_points(email=var_16, transaction=var_20)
    var_22 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_22).__module__}.{type(var_22).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_22.customers == {}
    var_23 = loyalty_.LoyaltyAccounts(accounts=var_22)
    assert isinstance(var_23, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_23.accounts).__module__}.{type(var_23.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_23.awarded_transactions == set()
    var_24 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_24, loyalty_.LoyaltyAccounts)
    assert var_24.accounts == b"\t\x9b\x051"
    assert var_24.awarded_transactions == set()
    var_25 = "}g"
    assert var_25 == "}g"
    var_26 = "Passwords do not match"
    assert var_26 == "Passwords do not match"
    var_27 = "\t"
    assert var_27 == "\t"
    var_28 = var_22.update_customer(
        email=var_26,
        current_password="jz2",
        new_name=var_25,
        new_email=var_27,
        new_phone={"", "Card details are required\n4\nProduct is unavailable."},
    )
    var_23.award_points(email=var_25, transaction=var_28)
    var_30 = abs
    var_31 = loyalty_.LoyaltyAccounts(accounts=var_30)
    assert isinstance(var_31, loyalty_.LoyaltyAccounts)
    assert var_31.awarded_transactions == set()
    var_31.award_points(email=b"U;\x81\xdft\nz\x9e\x1aD\xd5\x81}", transaction=var_25)


def test_80():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "Invalid unit price."
    assert var_2 == "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_4, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_4.accounts).__module__}.{type(var_4.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_4.awarded_transactions == set()
    var_4.award_points(email=var_2, transaction=362.83)


@pytest.mark.xfail(strict=True)
def test_81():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "unit price5Quantity must be a positive integer."
    assert var_2 == "unit price5Quantity must be a positive integer."
    var_3 = "max_stock4Invalid weight.4Incorrect password. "
    assert var_3 == "max_stock4Invalid weight.4Incorrect password. "
    var_4 = "payment_method"
    assert var_4 == "payment_method"
    var_5 = var_0.update_customer(
        email=var_3,
        current_password=-2759,
        new_name=var_2,
        new_email=None,
        new_phone=var_4,
        new_password=True,
    )
    var_6 = var_1.award_points(email=var_2, transaction=var_5)
    var_1.award_points(email=var_2, transaction=var_6)
    var_8 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_8, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_8.accounts).__module__}.{type(var_8.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.awarded_transactions == set()
    var_9 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_9).__module__}.{type(var_9).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_9.customers == {}
    var_10 = loyalty_.LoyaltyAccounts(accounts=var_9)
    assert isinstance(var_10, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_10.accounts).__module__}.{type(var_10.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_10.awarded_transactions == set()
    var_11 = "unit price5Quantity must be a positive integer."
    assert var_11 == "unit price5Quantity must be a positive integer."
    var_12 = "max_stock4Invalid weight.4Incorrect password. "
    assert var_12 == "max_stock4Invalid weight.4Incorrect password. "
    var_13 = "payment_method"
    assert var_13 == "payment_method"
    var_14 = var_9.update_customer(
        email=var_12,
        current_password=-2759,
        new_name=var_11,
        new_email=None,
        new_phone=var_13,
        new_password=True,
    )
    var_15 = var_10.award_points(email=var_11, transaction=var_14)
    var_10.award_points(email=var_11, transaction=var_15)
    var_17 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_17, loyalty_.LoyaltyAccounts)
    assert var_17.accounts == b"\t\x9b\x051"
    assert var_17.awarded_transactions == set()
    var_18 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_18).__module__}.{type(var_18).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_18.customers == {}
    var_19 = loyalty_.LoyaltyAccounts(accounts=var_18)
    assert isinstance(var_19, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_19.accounts).__module__}.{type(var_19.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_19.awarded_transactions == set()
    var_20 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_20, loyalty_.LoyaltyAccounts)
    assert var_20.accounts == b"\t\x9b\x051"
    assert var_20.awarded_transactions == set()
    var_21 = "}g"
    assert var_21 == "}g"
    var_22 = "Passwords do not match"
    assert var_22 == "Passwords do not match"
    var_23 = "\t"
    assert var_23 == "\t"
    var_24 = var_18.update_customer(
        email=var_22,
        current_password="jz2",
        new_name=var_21,
        new_email=var_23,
        new_phone={"", "Card details are required\n4\nProduct is unavailable."},
    )
    var_19.award_points(email=var_21, transaction=var_24)
    var_26 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_26).__module__}.{type(var_26).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_26.customers == {}
    var_27 = loyalty_.LoyaltyAccounts(accounts=var_26)
    assert isinstance(var_27, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_27.accounts).__module__}.{type(var_27.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_27.awarded_transactions == set()
    var_28 = "Invalid unit price."
    assert var_28 == "Invalid unit price."
    var_27.award_points(email=var_28, transaction=(-933, -2119))
    var_30 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_30, loyalty_.LoyaltyAccounts)
    assert var_30.accounts == b"\t\x9b\x051"
    assert var_30.awarded_transactions == set()
    var_31 = loyalty_.LoyaltyAccounts(accounts=var_26)
    assert isinstance(var_31, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_31.accounts).__module__}.{type(var_31.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_31.awarded_transactions == set()
    var_32 = loyalty_.LoyaltyAccounts(accounts=None)
    assert isinstance(var_32, loyalty_.LoyaltyAccounts)
    assert var_32.accounts is None
    assert var_32.awarded_transactions == set()
    var_33 = "<s]P#D!tE%^0bYEOtT"
    assert var_33 == "<s]P#D!tE%^0bYEOtT"
    var_26.login_customer(email=var_14, password=var_33)


@pytest.mark.xfail(strict=True)
def test_82():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "unit price5Quantity must be a positive integer."
    assert var_2 == "unit price5Quantity must be a positive integer."
    var_3 = "max_stock4Invalid weight.4Incorrect password. "
    assert var_3 == "max_stock4Invalid weight.4Incorrect password. "
    var_4 = "payment_method"
    assert var_4 == "payment_method"
    var_5 = var_0.update_customer(
        email=var_3,
        current_password=-2759,
        new_name=var_2,
        new_email=None,
        new_phone=var_4,
        new_password=True,
    )
    var_6 = var_1.award_points(email=var_2, transaction=var_5)
    var_1.award_points(email=var_2, transaction=var_6)
    var_8 = loyalty_.LoyaltyAccounts(accounts=())
    assert isinstance(var_8, loyalty_.LoyaltyAccounts)
    assert var_8.accounts == ()
    assert var_8.awarded_transactions == set()
    var_9 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_9).__module__}.{type(var_9).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_9.customers == {}
    var_10 = loyalty_.LoyaltyAccounts(accounts=var_9)
    assert isinstance(var_10, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_10.accounts).__module__}.{type(var_10.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_10.awarded_transactions == set()
    var_11 = "Invalid unit price."
    assert var_11 == "Invalid unit price."
    var_10.award_points(email=var_11, transaction=(-933, -2119))
    var_13 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_13).__module__}.{type(var_13).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_13.customers == {}
    var_14 = loyalty_.LoyaltyAccounts(accounts=var_13)
    assert isinstance(var_14, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_14.accounts).__module__}.{type(var_14.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_14.awarded_transactions == set()
    var_15 = "Invalid unit price."
    assert var_15 == "Invalid unit price."
    var_14.award_points(email=var_15, transaction=(-933, -2119))
    var_17 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_17, loyalty_.LoyaltyAccounts)
    assert var_17.accounts == b"\t\x9b\x051"
    assert var_17.awarded_transactions == set()
    var_18 = loyalty_.LoyaltyAccounts(accounts=var_13)
    assert isinstance(var_18, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_18.accounts).__module__}.{type(var_18.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_18.awarded_transactions == set()
    var_19 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_19, loyalty_.LoyaltyAccounts)
    assert var_19.accounts == b"\t\x9b\x051"
    assert var_19.awarded_transactions == set()
    var_20 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_20).__module__}.{type(var_20).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_20.customers == {}
    var_21 = loyalty_.LoyaltyAccounts(accounts=var_20)
    assert isinstance(var_21, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_21.accounts).__module__}.{type(var_21.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_21.awarded_transactions == set()
    var_22 = "Invalid unit price."
    assert var_22 == "Invalid unit price."
    var_21.award_points(email=var_22, transaction=(-933, -2119))
    var_24 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_24, loyalty_.LoyaltyAccounts)
    assert var_24.accounts == b"\t\x9b\x051"
    assert var_24.awarded_transactions == set()
    var_25 = loyalty_.LoyaltyAccounts(accounts=var_20)
    assert isinstance(var_25, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_25.accounts).__module__}.{type(var_25.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_25.awarded_transactions == set()
    var_26 = abs
    var_27 = loyalty_.LoyaltyAccounts(accounts=var_26)
    assert isinstance(var_27, loyalty_.LoyaltyAccounts)
    assert var_27.awarded_transactions == set()
    var_28 = loyalty_.LoyaltyAccounts(accounts=var_20)
    assert isinstance(var_28, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_28.accounts).__module__}.{type(var_28.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_28.awarded_transactions == set()
    var_29 = "wd"
    assert var_29 == "wd"
    var_30 = "Invalid perishable status4warning4Card has expired"
    assert var_30 == "Invalid perishable status4warning4Card has expired"
    var_13.register_customer(
        name=set(), email=var_30, phone=var_26, password=var_24, confirm_password=var_8
    )


@pytest.mark.xfail(strict=True)
def test_83():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "unit price5Quantity must be a positive integer."
    assert var_2 == "unit price5Quantity must be a positive integer."
    var_3 = "max_stock4Invalid weight.4Incorrect password. "
    assert var_3 == "max_stock4Invalid weight.4Incorrect password. "
    var_4 = "payment_method"
    assert var_4 == "payment_method"
    var_5 = var_0.update_customer(
        email=var_3,
        current_password=-2759,
        new_name=var_2,
        new_email=None,
        new_phone=var_4,
        new_password=True,
    )
    var_6 = var_1.award_points(email=var_2, transaction=var_5)
    var_1.award_points(email=var_2, transaction=var_6)
    var_8 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_8, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_8.accounts).__module__}.{type(var_8.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.awarded_transactions == set()
    var_9 = loyalty_.LoyaltyAccounts(accounts={})
    assert isinstance(var_9, loyalty_.LoyaltyAccounts)
    assert var_9.accounts == {}
    assert var_9.awarded_transactions == set()
    var_10 = "4v!:E*~p057hvU"
    assert var_10 == "4v!:E*~p057hvU"
    var_9.award_points(email=var_10, transaction=var_9)


@pytest.mark.xfail(strict=True)
def test_84():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "Invalid unit price."
    assert var_2 == "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_4, loyalty_.LoyaltyAccounts)
    assert var_4.accounts == b"\t\x9b\x051"
    assert var_4.awarded_transactions == set()
    var_5 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_5, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_5.accounts).__module__}.{type(var_5.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_5.awarded_transactions == set()
    var_6 = abs
    var_7 = loyalty_.LoyaltyAccounts(accounts=var_6)
    assert isinstance(var_7, loyalty_.LoyaltyAccounts)
    assert var_7.awarded_transactions == set()
    var_8 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_8, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_8.accounts).__module__}.{type(var_8.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.awarded_transactions == set()
    var_9 = abs
    var_10 = loyalty_.LoyaltyAccounts(accounts=var_9)
    assert isinstance(var_10, loyalty_.LoyaltyAccounts)
    assert var_10.awarded_transactions == set()
    var_11 = loyalty_.LoyaltyAccounts(accounts={})
    assert isinstance(var_11, loyalty_.LoyaltyAccounts)
    assert var_11.accounts == {}
    assert var_11.awarded_transactions == set()
    var_12 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_12).__module__}.{type(var_12).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_12.customers == {}
    var_13 = loyalty_.LoyaltyAccounts(accounts=var_12)
    assert isinstance(var_13, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_13.accounts).__module__}.{type(var_13.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_13.awarded_transactions == set()
    var_14 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_14, loyalty_.LoyaltyAccounts)
    assert var_14.accounts == b"\t\x9b\x051"
    assert var_14.awarded_transactions == set()
    var_15 = "}g"
    assert var_15 == "}g"
    var_16 = "Passwords do not match"
    assert var_16 == "Passwords do not match"
    var_17 = "\t"
    assert var_17 == "\t"
    var_18 = var_12.update_customer(
        email=var_16,
        current_password="jz2",
        new_name=var_15,
        new_email=var_17,
        new_phone={"", "Card details are required\n4\nProduct is unavailable."},
    )
    var_13.award_points(email=var_15, transaction=var_18)
    var_20 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_20).__module__}.{type(var_20).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_20.customers == {}
    var_21 = loyalty_.LoyaltyAccounts(accounts=var_20)
    assert isinstance(var_21, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_21.accounts).__module__}.{type(var_21.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_21.awarded_transactions == set()
    var_22 = "unit price5Quantity must be a positive integer."
    assert var_22 == "unit price5Quantity must be a positive integer."
    var_23 = "max_stock4Invalid weight.4Incorrect password. "
    assert var_23 == "max_stock4Invalid weight.4Incorrect password. "
    var_24 = "payment_method"
    assert var_24 == "payment_method"
    var_25 = var_20.update_customer(
        email=var_23,
        current_password=-2759,
        new_name=var_22,
        new_email=None,
        new_phone=var_24,
        new_password=True,
    )
    var_26 = var_21.award_points(email=var_22, transaction=var_25)
    var_21.award_points(email=var_22, transaction=var_26)
    var_28 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_28, loyalty_.LoyaltyAccounts)
    assert var_28.accounts == b"\t\x9b\x051"
    assert var_28.awarded_transactions == set()
    var_29 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_29).__module__}.{type(var_29).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_29.customers == {}
    var_30 = loyalty_.LoyaltyAccounts(accounts=var_29)
    assert isinstance(var_30, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_30.accounts).__module__}.{type(var_30.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_30.awarded_transactions == set()
    var_31 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_31).__module__}.{type(var_31).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_31.customers == {}
    var_32 = loyalty_.LoyaltyAccounts(accounts=var_31)
    assert isinstance(var_32, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_32.accounts).__module__}.{type(var_32.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_32.awarded_transactions == set()
    var_33 = "Invalid unit price."
    assert var_33 == "Invalid unit price."
    var_32.award_points(email=var_33, transaction=(-933, -2119))
    var_35 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_35, loyalty_.LoyaltyAccounts)
    assert var_35.accounts == b"\t\x9b\x051"
    assert var_35.awarded_transactions == set()
    var_36 = loyalty_.LoyaltyAccounts(accounts=var_31)
    assert isinstance(var_36, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_36.accounts).__module__}.{type(var_36.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_36.awarded_transactions == set()
    var_37 = loyalty_.LoyaltyAccounts(accounts=None)
    assert isinstance(var_37, loyalty_.LoyaltyAccounts)
    assert var_37.accounts is None
    assert var_37.awarded_transactions == set()
    var_38 = loyalty_.LoyaltyAccounts(accounts=())
    assert isinstance(var_38, loyalty_.LoyaltyAccounts)
    assert var_38.accounts == ()
    assert var_38.awarded_transactions == set()
    var_39 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_39).__module__}.{type(var_39).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_39.customers == {}
    var_40 = loyalty_.LoyaltyAccounts(accounts=var_39)
    assert isinstance(var_40, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_40.accounts).__module__}.{type(var_40.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_40.awarded_transactions == set()
    var_41 = "Invalid unit price."
    assert var_41 == "Invalid unit price."
    var_40.award_points(email=var_41, transaction=(-933, -2119))
    var_43 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_43, loyalty_.LoyaltyAccounts)
    assert var_43.accounts == b"\t\x9b\x051"
    assert var_43.awarded_transactions == set()
    var_44 = loyalty_.LoyaltyAccounts(accounts=var_39)
    assert isinstance(var_44, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_44.accounts).__module__}.{type(var_44.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_44.awarded_transactions == set()
    var_36.award_points(
        email=var_6,
        transaction={
            "success": 2,
            "No product information changed": -3485.29,
            "Item updated and basket total recalculated.": -3873.02,
        },
    )


@pytest.mark.xfail(strict=True)
def test_85():
    var_0 = abs
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "ky}I)prXEgz"
    assert var_2 == "ky}I)prXEgz"
    var_1.award_points(email=var_1, transaction=5552.48)


@pytest.mark.xfail(strict=True)
def test_86():
    var_0 = loyalty_.LoyaltyAccounts(accounts=False)
    assert isinstance(var_0, loyalty_.LoyaltyAccounts)
    assert var_0.accounts is False
    assert var_0.awarded_transactions == set()
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_0.award_points(email=[], transaction=True)


@pytest.mark.xfail(strict=True)
def test_87():
    var_0 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_0, loyalty_.LoyaltyAccounts)
    assert var_0.accounts == b"\t\x9b\x051"
    assert var_0.awarded_transactions == set()
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_1 = loyalty_.LoyaltyAccounts(accounts=())
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert var_1.accounts == ()
    assert var_1.awarded_transactions == set()
    var_2 = ""
    assert var_2 == ""
    var_0.award_points(email=var_2, transaction=var_0)


@pytest.mark.xfail(strict=True)
def test_88():
    var_0 = loyalty_.LoyaltyAccounts(accounts=())
    assert isinstance(var_0, loyalty_.LoyaltyAccounts)
    assert var_0.accounts == ()
    assert var_0.awarded_transactions == set()
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_1 = abs
    var_2 = loyalty_.LoyaltyAccounts(accounts=var_1)
    assert isinstance(var_2, loyalty_.LoyaltyAccounts)
    assert var_2.awarded_transactions == set()
    var_3 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_3).__module__}.{type(var_3).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_3.customers == {}
    var_4 = loyalty_.LoyaltyAccounts(accounts=var_3)
    assert isinstance(var_4, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_4.accounts).__module__}.{type(var_4.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_4.awarded_transactions == set()
    var_5 = loyalty_.LoyaltyAccounts(accounts=var_1)
    assert isinstance(var_5, loyalty_.LoyaltyAccounts)
    assert var_5.awarded_transactions == set()
    var_6 = "Trolley weight check failed-Invalid barcode."
    assert var_6 == "Trolley weight check failed-Invalid barcode."
    var_7 = "OHYCUhYB`GI>:MO-P`#"
    assert var_7 == "OHYCUhYB`GI>:MO-P`#"
    var_3.login_customer(email=var_2, password=var_7)


def test_89():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "Invalid unit price."
    assert var_2 == "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = "remaining_balance/Checkout complete"
    assert var_4 == "remaining_balance/Checkout complete"
    var_5 = "weight"
    assert var_5 == "weight"
    var_6 = var_0.login_customer(email=var_5, password=var_5)
    var_1.award_points(email=var_4, transaction=var_6)


def test_90():
    var_0 = loyalty_.LoyaltyAccounts(accounts=None)
    assert isinstance(var_0, loyalty_.LoyaltyAccounts)
    assert var_0.accounts is None
    assert var_0.awarded_transactions == set()
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_1 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_1).__module__}.{type(var_1).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.customers == {}
    var_2 = loyalty_.LoyaltyAccounts(accounts=var_1)
    assert isinstance(var_2, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_2.accounts).__module__}.{type(var_2.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_2.awarded_transactions == set()
    var_3 = "Invalid unit price."
    assert var_3 == "Invalid unit price."
    var_2.award_points(email=var_3, transaction=(-933, -2119))
    var_5 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_5, loyalty_.LoyaltyAccounts)
    assert var_5.accounts == b"\t\x9b\x051"
    assert var_5.awarded_transactions == set()
    var_6 = loyalty_.LoyaltyAccounts(accounts=var_1)
    assert isinstance(var_6, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_6.accounts).__module__}.{type(var_6.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_6.awarded_transactions == set()
    var_7 = loyalty_.LoyaltyAccounts(accounts=None)
    assert isinstance(var_7, loyalty_.LoyaltyAccounts)
    assert var_7.accounts is None
    assert var_7.awarded_transactions == set()
    var_8 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_8).__module__}.{type(var_8).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.customers == {}
    var_9 = loyalty_.LoyaltyAccounts(accounts=var_8)
    assert isinstance(var_9, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_9.accounts).__module__}.{type(var_9.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_9.awarded_transactions == set()
    var_10 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_10, loyalty_.LoyaltyAccounts)
    assert var_10.accounts == b"\t\x9b\x051"
    assert var_10.awarded_transactions == set()
    var_11 = "}g"
    assert var_11 == "}g"
    var_12 = "Passwords do not match"
    assert var_12 == "Passwords do not match"
    var_13 = "\t"
    assert var_13 == "\t"
    var_14 = var_8.update_customer(
        email=var_12,
        current_password="jz2",
        new_name=var_11,
        new_email=var_13,
        new_phone={"", "Card details are required\n4\nProduct is unavailable."},
    )
    var_9.award_points(email=var_11, transaction=var_14)
    var_16 = abs
    var_17 = loyalty_.LoyaltyAccounts(accounts=var_16)
    assert isinstance(var_17, loyalty_.LoyaltyAccounts)
    assert var_17.awarded_transactions == set()
    var_18 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_18).__module__}.{type(var_18).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_18.customers == {}
    var_19 = loyalty_.LoyaltyAccounts(accounts=var_18)
    assert isinstance(var_19, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_19.accounts).__module__}.{type(var_19.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_19.awarded_transactions == set()
    var_20 = "Invalid unit price."
    assert var_20 == "Invalid unit price."
    var_19.award_points(email=var_20, transaction=(-933, -2119))
    var_22 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_22, loyalty_.LoyaltyAccounts)
    assert var_22.accounts == b"\t\x9b\x051"
    assert var_22.awarded_transactions == set()
    var_23 = loyalty_.LoyaltyAccounts(accounts=var_18)
    assert isinstance(var_23, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_23.accounts).__module__}.{type(var_23.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_23.awarded_transactions == set()
    var_24 = abs
    var_25 = loyalty_.LoyaltyAccounts(accounts=var_24)
    assert isinstance(var_25, loyalty_.LoyaltyAccounts)
    assert var_25.awarded_transactions == set()
    var_26 = loyalty_.LoyaltyAccounts(accounts=var_18)
    assert isinstance(var_26, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_26.accounts).__module__}.{type(var_26.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_26.awarded_transactions == set()
    var_27 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_27).__module__}.{type(var_27).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_27.customers == {}
    var_28 = loyalty_.LoyaltyAccounts(accounts=var_27)
    assert isinstance(var_28, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_28.accounts).__module__}.{type(var_28.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_28.awarded_transactions == set()
    var_29 = "Invalid unit price."
    assert var_29 == "Invalid unit price."
    var_28.award_points(email=var_29, transaction=(-933, -2119))
    var_31 = loyalty_.LoyaltyAccounts(accounts=var_27)
    assert isinstance(var_31, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_31.accounts).__module__}.{type(var_31.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_31.awarded_transactions == set()
    var_32 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_32).__module__}.{type(var_32).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_32.customers == {}
    var_33 = loyalty_.LoyaltyAccounts(accounts=var_32)
    assert isinstance(var_33, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_33.accounts).__module__}.{type(var_33.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_33.awarded_transactions == set()
    var_34 = "unit price5Quantity must be a positive integer."
    assert var_34 == "unit price5Quantity must be a positive integer."
    var_35 = "max_stock4Invalid weight.4Incorrect password. "
    assert var_35 == "max_stock4Invalid weight.4Incorrect password. "
    var_36 = "payment_method"
    assert var_36 == "payment_method"
    var_37 = var_32.update_customer(
        email=var_35,
        current_password=-2759,
        new_name=var_34,
        new_email=None,
        new_phone=var_36,
        new_password=True,
    )
    var_38 = var_33.award_points(email=var_34, transaction=var_37)
    var_33.award_points(email=var_34, transaction=var_38)
    var_40 = "Invalid email or password:Invalid price per kilogram."
    assert var_40 == "Invalid email or password:Invalid price per kilogram."
    var_41 = var_27.login_customer(email=var_40, password=var_20)
    var_9.award_points(email=var_35, transaction=var_41)


@pytest.mark.xfail(strict=True)
def test_91():
    var_0 = loyalty_.LoyaltyAccounts(accounts=())
    assert isinstance(var_0, loyalty_.LoyaltyAccounts)
    assert var_0.accounts == ()
    assert var_0.awarded_transactions == set()
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_1 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_1).__module__}.{type(var_1).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.customers == {}
    var_2 = loyalty_.LoyaltyAccounts(accounts=var_1)
    assert isinstance(var_2, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_2.accounts).__module__}.{type(var_2.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_2.awarded_transactions == set()
    var_3 = "Invalid unit price."
    assert var_3 == "Invalid unit price."
    var_2.award_points(email=var_3, transaction=(-933, -2119))
    var_5 = loyalty_.LoyaltyAccounts(accounts={})
    assert isinstance(var_5, loyalty_.LoyaltyAccounts)
    assert var_5.accounts == {}
    assert var_5.awarded_transactions == set()
    var_6 = "Lq"
    assert var_6 == "Lq"
    var_7 = var_1.login_customer(
        email=var_6, password="damaged Invalid barcode format products"
    )
    var_5.award_points(email=var_3, transaction=var_7)


@pytest.mark.xfail(strict=True)
def test_92():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = abs
    var_3 = loyalty_.LoyaltyAccounts(accounts=var_2)
    assert isinstance(var_3, loyalty_.LoyaltyAccounts)
    assert var_3.awarded_transactions == set()
    var_1.award_points(
        email=set(),
        transaction="Contactless payment accepted.Points already awarded for transaction.Product not found",
    )


@pytest.mark.xfail(strict=True)
def test_93():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "Invalid unit price."
    assert var_2 == "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = loyalty_.LoyaltyAccounts(accounts=())
    assert isinstance(var_4, loyalty_.LoyaltyAccounts)
    assert var_4.accounts == ()
    assert var_4.awarded_transactions == set()
    var_5 = abs
    var_6 = loyalty_.LoyaltyAccounts(accounts=var_5)
    assert isinstance(var_6, loyalty_.LoyaltyAccounts)
    assert var_6.awarded_transactions == set()
    var_7 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_7).__module__}.{type(var_7).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_7.customers == {}
    var_8 = loyalty_.LoyaltyAccounts(accounts=var_7)
    assert isinstance(var_8, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_8.accounts).__module__}.{type(var_8.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.awarded_transactions == set()
    var_9 = loyalty_.LoyaltyAccounts(accounts=var_5)
    assert isinstance(var_9, loyalty_.LoyaltyAccounts)
    assert var_9.awarded_transactions == set()
    var_10 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_10).__module__}.{type(var_10).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_10.customers == {}
    var_11 = loyalty_.LoyaltyAccounts(accounts=var_10)
    assert isinstance(var_11, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_11.accounts).__module__}.{type(var_11.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_11.awarded_transactions == set()
    var_12 = "Invalid unit price."
    assert var_12 == "Invalid unit price."
    var_11.award_points(email=var_12, transaction=(-933, -2119))
    var_14 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_14, loyalty_.LoyaltyAccounts)
    assert var_14.accounts == b"\t\x9b\x051"
    assert var_14.awarded_transactions == set()
    var_15 = loyalty_.LoyaltyAccounts(accounts=var_10)
    assert isinstance(var_15, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_15.accounts).__module__}.{type(var_15.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_15.awarded_transactions == set()
    var_16 = loyalty_.LoyaltyAccounts(accounts=None)
    assert isinstance(var_16, loyalty_.LoyaltyAccounts)
    assert var_16.accounts is None
    assert var_16.awarded_transactions == set()
    var_17 = "urwu'.LWu"
    assert var_17 == "urwu'.LWu"
    var_6.award_points(email=var_17, transaction=var_4)


@pytest.mark.xfail(strict=True)
def test_94():
    var_0 = loyalty_.LoyaltyAccounts(accounts={})
    assert isinstance(var_0, loyalty_.LoyaltyAccounts)
    assert var_0.accounts == {}
    assert var_0.awarded_transactions == set()
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_1 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_1).__module__}.{type(var_1).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.customers == {}
    var_2 = loyalty_.LoyaltyAccounts(accounts=var_1)
    assert isinstance(var_2, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_2.accounts).__module__}.{type(var_2.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_2.awarded_transactions == set()
    var_3 = "Invalid unit price."
    assert var_3 == "Invalid unit price."
    var_2.award_points(email=var_3, transaction=(-933, -2119))
    var_5 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_5, loyalty_.LoyaltyAccounts)
    assert var_5.accounts == b"\t\x9b\x051"
    assert var_5.awarded_transactions == set()
    var_6 = loyalty_.LoyaltyAccounts(accounts=var_1)
    assert isinstance(var_6, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_6.accounts).__module__}.{type(var_6.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_6.awarded_transactions == set()
    var_7 = abs
    var_8 = loyalty_.LoyaltyAccounts(accounts=var_7)
    assert isinstance(var_8, loyalty_.LoyaltyAccounts)
    assert var_8.awarded_transactions == set()
    var_9 = loyalty_.LoyaltyAccounts(accounts=var_1)
    assert isinstance(var_9, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_9.accounts).__module__}.{type(var_9.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_9.awarded_transactions == set()
    var_10 = loyalty_.LoyaltyAccounts(accounts=())
    assert isinstance(var_10, loyalty_.LoyaltyAccounts)
    assert var_10.accounts == ()
    assert var_10.awarded_transactions == set()
    var_11 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_11).__module__}.{type(var_11).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_11.customers == {}
    var_12 = loyalty_.LoyaltyAccounts(accounts=var_11)
    assert isinstance(var_12, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_12.accounts).__module__}.{type(var_12.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_12.awarded_transactions == set()
    var_13 = "Invalid unit price."
    assert var_13 == "Invalid unit price."
    var_12.award_points(email=var_13, transaction=(-933, -2119))
    var_15 = loyalty_.LoyaltyAccounts(accounts=set())
    assert isinstance(var_15, loyalty_.LoyaltyAccounts)
    assert var_15.accounts == set()
    assert var_15.awarded_transactions == set()
    var_16 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_16).__module__}.{type(var_16).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_16.customers == {}
    var_17 = loyalty_.LoyaltyAccounts(accounts=var_16)
    assert isinstance(var_17, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_17.accounts).__module__}.{type(var_17.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_17.awarded_transactions == set()
    var_18 = "Invalid unit price."
    assert var_18 == "Invalid unit price."
    var_17.award_points(email=var_18, transaction=(-933, -2119))
    var_20 = loyalty_.LoyaltyAccounts(accounts=var_16)
    assert isinstance(var_20, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_20.accounts).__module__}.{type(var_20.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_20.awarded_transactions == set()
    var_21 = loyalty_.LoyaltyAccounts(accounts=())
    assert isinstance(var_21, loyalty_.LoyaltyAccounts)
    assert var_21.accounts == ()
    assert var_21.awarded_transactions == set()
    var_22 = abs
    var_23 = loyalty_.LoyaltyAccounts(accounts=var_22)
    assert isinstance(var_23, loyalty_.LoyaltyAccounts)
    assert var_23.awarded_transactions == set()
    var_24 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_24).__module__}.{type(var_24).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_24.customers == {}
    var_25 = loyalty_.LoyaltyAccounts(accounts=var_24)
    assert isinstance(var_25, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_25.accounts).__module__}.{type(var_25.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_25.awarded_transactions == set()
    var_26 = loyalty_.LoyaltyAccounts(accounts=var_22)
    assert isinstance(var_26, loyalty_.LoyaltyAccounts)
    assert var_26.awarded_transactions == set()
    var_27 = "s]b}a=b#2[-"
    assert var_27 == "s]b}a=b#2[-"
    var_28 = ".O"
    assert var_28 == ".O"
    var_11.register_customer(
        name=var_7,
        email=var_5,
        phone=complex(-691.4277, 2848.9131),
        password=var_23,
        confirm_password=var_26,
    )


@pytest.mark.xfail(strict=True)
def test_95():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "unit price5Quantity must be a positive integer."
    assert var_2 == "unit price5Quantity must be a positive integer."
    var_3 = "max_stock4Invalid weight.4Incorrect password. "
    assert var_3 == "max_stock4Invalid weight.4Incorrect password. "
    var_4 = "payment_method"
    assert var_4 == "payment_method"
    var_5 = var_0.update_customer(
        email=var_3,
        current_password=-2759,
        new_name=var_2,
        new_email=None,
        new_phone=var_4,
        new_password=True,
    )
    var_6 = var_1.award_points(email=var_2, transaction=var_5)
    var_1.award_points(email=var_2, transaction=var_6)
    var_8 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_8, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_8.accounts).__module__}.{type(var_8.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.awarded_transactions == set()
    var_9 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_9).__module__}.{type(var_9).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_9.customers == {}
    var_10 = loyalty_.LoyaltyAccounts(accounts=var_9)
    assert isinstance(var_10, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_10.accounts).__module__}.{type(var_10.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_10.awarded_transactions == set()
    var_11 = "Invalid unit price."
    assert var_11 == "Invalid unit price."
    var_10.award_points(email=var_11, transaction=(-933, -2119))
    var_13 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_13, loyalty_.LoyaltyAccounts)
    assert var_13.accounts == b"\t\x9b\x051"
    assert var_13.awarded_transactions == set()
    var_14 = loyalty_.LoyaltyAccounts(accounts=var_9)
    assert isinstance(var_14, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_14.accounts).__module__}.{type(var_14.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_14.awarded_transactions == set()
    var_15 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_15, loyalty_.LoyaltyAccounts)
    assert var_15.accounts == b"\t\x9b\x051"
    assert var_15.awarded_transactions == set()
    var_16 = lambda *args, **kwargs: -1
    var_0.login_customer(email=var_16, password=var_4)


@pytest.mark.xfail(strict=True)
def test_96():
    var_0 = loyalty_.LoyaltyAccounts(accounts={})
    assert isinstance(var_0, loyalty_.LoyaltyAccounts)
    assert var_0.accounts == {}
    assert var_0.awarded_transactions == set()
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_1 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_1).__module__}.{type(var_1).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.customers == {}
    var_2 = loyalty_.LoyaltyAccounts(accounts=var_1)
    assert isinstance(var_2, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_2.accounts).__module__}.{type(var_2.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_2.awarded_transactions == set()
    var_3 = "Invalid unit price."
    assert var_3 == "Invalid unit price."
    var_2.award_points(email=var_3, transaction=(-933, -2119))
    var_5 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_5, loyalty_.LoyaltyAccounts)
    assert var_5.accounts == b"\t\x9b\x051"
    assert var_5.awarded_transactions == set()
    var_6 = loyalty_.LoyaltyAccounts(accounts=var_1)
    assert isinstance(var_6, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_6.accounts).__module__}.{type(var_6.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_6.awarded_transactions == set()
    var_7 = loyalty_.LoyaltyAccounts(accounts=())
    assert isinstance(var_7, loyalty_.LoyaltyAccounts)
    assert var_7.accounts == ()
    assert var_7.awarded_transactions == set()
    var_8 = abs
    var_9 = loyalty_.LoyaltyAccounts(accounts=var_8)
    assert isinstance(var_9, loyalty_.LoyaltyAccounts)
    assert var_9.awarded_transactions == set()
    var_10 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_10).__module__}.{type(var_10).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_10.customers == {}
    var_11 = loyalty_.LoyaltyAccounts(accounts=var_10)
    assert isinstance(var_11, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_11.accounts).__module__}.{type(var_11.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_11.awarded_transactions == set()
    var_12 = loyalty_.LoyaltyAccounts(accounts=var_8)
    assert isinstance(var_12, loyalty_.LoyaltyAccounts)
    assert var_12.awarded_transactions == set()
    var_13 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_13, loyalty_.LoyaltyAccounts)
    assert var_13.accounts == b"\t\x9b\x051"
    assert var_13.awarded_transactions == set()
    var_14 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_14, loyalty_.LoyaltyAccounts)
    assert var_14.accounts == b"\t\x9b\x051"
    assert var_14.awarded_transactions == set()
    var_15 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_15).__module__}.{type(var_15).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_15.customers == {}
    var_16 = loyalty_.LoyaltyAccounts(accounts=var_15)
    assert isinstance(var_16, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_16.accounts).__module__}.{type(var_16.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_16.awarded_transactions == set()
    var_17 = "Invalid unit price."
    assert var_17 == "Invalid unit price."
    var_16.award_points(email=var_17, transaction=(-933, -2119))
    var_19 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_19, loyalty_.LoyaltyAccounts)
    assert var_19.accounts == b"\t\x9b\x051"
    assert var_19.awarded_transactions == set()
    var_20 = loyalty_.LoyaltyAccounts(accounts=var_15)
    assert isinstance(var_20, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_20.accounts).__module__}.{type(var_20.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_20.awarded_transactions == set()
    var_21 = loyalty_.LoyaltyAccounts(
        accounts=[
            "Invalid product price.5No items selected for return5card",
            -2534,
            "b,YAy",
        ]
    )
    assert isinstance(var_21, loyalty_.LoyaltyAccounts)
    assert var_21.accounts == [
        "Invalid product price.5No items selected for return5card",
        -2534,
        "b,YAy",
    ]
    assert var_21.awarded_transactions == set()
    var_22 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_22).__module__}.{type(var_22).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_22.customers == {}
    var_23 = loyalty_.LoyaltyAccounts(accounts=var_22)
    assert isinstance(var_23, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_23.accounts).__module__}.{type(var_23.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_23.awarded_transactions == set()
    var_24 = "Invalid unit price."
    assert var_24 == "Invalid unit price."
    var_23.award_points(email=var_24, transaction=(-933, -2119))
    var_26 = loyalty_.LoyaltyAccounts(accounts=var_22)
    assert isinstance(var_26, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_26.accounts).__module__}.{type(var_26.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_26.awarded_transactions == set()
    var_27 = loyalty_.LoyaltyAccounts(accounts=())
    assert isinstance(var_27, loyalty_.LoyaltyAccounts)
    assert var_27.accounts == ()
    assert var_27.awarded_transactions == set()
    var_28 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_28).__module__}.{type(var_28).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_28.customers == {}
    var_29 = loyalty_.LoyaltyAccounts(accounts=var_28)
    assert isinstance(var_29, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_29.accounts).__module__}.{type(var_29.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_29.awarded_transactions == set()
    var_30 = "unit price5Quantity must be a positive integer."
    assert var_30 == "unit price5Quantity must be a positive integer."
    var_31 = "max_stock4Invalid weight.4Incorrect password. "
    assert var_31 == "max_stock4Invalid weight.4Incorrect password. "
    var_32 = "payment_method"
    assert var_32 == "payment_method"
    var_33 = var_28.update_customer(
        email=var_31,
        current_password=-2759,
        new_name=var_30,
        new_email=None,
        new_phone=var_32,
        new_password=True,
    )
    var_34 = var_29.award_points(email=var_30, transaction=var_33)
    var_29.award_points(email=var_30, transaction=var_34)
    var_36 = loyalty_.LoyaltyAccounts(accounts=var_28)
    assert isinstance(var_36, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_36.accounts).__module__}.{type(var_36.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_36.awarded_transactions == set()
    var_37 = var_1.login_customer(email=var_3, password=var_32)
    var_20.award_points(email=var_8, transaction=var_37)


@pytest.mark.xfail(strict=True)
def test_97():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_2, loyalty_.LoyaltyAccounts)
    assert var_2.accounts == b"\t\x9b\x051"
    assert var_2.awarded_transactions == set()
    var_3 = loyalty_.LoyaltyAccounts(accounts=None)
    assert isinstance(var_3, loyalty_.LoyaltyAccounts)
    assert var_3.accounts is None
    assert var_3.awarded_transactions == set()
    var_4 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_4).__module__}.{type(var_4).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_4.customers == {}
    var_5 = loyalty_.LoyaltyAccounts(accounts=var_4)
    assert isinstance(var_5, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_5.accounts).__module__}.{type(var_5.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_5.awarded_transactions == set()
    var_6 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_6, loyalty_.LoyaltyAccounts)
    assert var_6.accounts == b"\t\x9b\x051"
    assert var_6.awarded_transactions == set()
    var_7 = "}g"
    assert var_7 == "}g"
    var_8 = "Passwords do not match"
    assert var_8 == "Passwords do not match"
    var_9 = "\t"
    assert var_9 == "\t"
    var_10 = var_4.update_customer(
        email=var_8,
        current_password="jz2",
        new_name=var_7,
        new_email=var_9,
        new_phone={"", "Card details are required\n4\nProduct is unavailable."},
    )
    var_5.award_points(email=var_7, transaction=var_10)
    var_12 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_12).__module__}.{type(var_12).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_12.customers == {}
    var_13 = loyalty_.LoyaltyAccounts(accounts=var_12)
    assert isinstance(var_13, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_13.accounts).__module__}.{type(var_13.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_13.awarded_transactions == set()
    var_14 = "Invalid unit price."
    assert var_14 == "Invalid unit price."
    var_13.award_points(email=var_14, transaction=(-933, -2119))
    var_16 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_16, loyalty_.LoyaltyAccounts)
    assert var_16.accounts == b"\t\x9b\x051"
    assert var_16.awarded_transactions == set()
    var_17 = loyalty_.LoyaltyAccounts(accounts=var_12)
    assert isinstance(var_17, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_17.accounts).__module__}.{type(var_17.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_17.awarded_transactions == set()
    var_18 = loyalty_.LoyaltyAccounts(accounts=None)
    assert isinstance(var_18, loyalty_.LoyaltyAccounts)
    assert var_18.accounts is None
    assert var_18.awarded_transactions == set()
    var_19 = loyalty_.LoyaltyAccounts(accounts={})
    assert isinstance(var_19, loyalty_.LoyaltyAccounts)
    assert var_19.accounts == {}
    assert var_19.awarded_transactions == set()
    var_20 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_20).__module__}.{type(var_20).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_20.customers == {}
    var_21 = loyalty_.LoyaltyAccounts(accounts=var_20)
    assert isinstance(var_21, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_21.accounts).__module__}.{type(var_21.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_21.awarded_transactions == set()
    var_22 = "Invalid unit price."
    assert var_22 == "Invalid unit price."
    var_21.award_points(email=var_22, transaction=(-933, -2119))
    var_24 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_24, loyalty_.LoyaltyAccounts)
    assert var_24.accounts == b"\t\x9b\x051"
    assert var_24.awarded_transactions == set()
    var_25 = loyalty_.LoyaltyAccounts(accounts=var_20)
    assert isinstance(var_25, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_25.accounts).__module__}.{type(var_25.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_25.awarded_transactions == set()
    var_26 = abs
    var_27 = loyalty_.LoyaltyAccounts(accounts=var_26)
    assert isinstance(var_27, loyalty_.LoyaltyAccounts)
    assert var_27.awarded_transactions == set()
    var_28 = loyalty_.LoyaltyAccounts(accounts=var_20)
    assert isinstance(var_28, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_28.accounts).__module__}.{type(var_28.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_28.awarded_transactions == set()
    var_29 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_29).__module__}.{type(var_29).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_29.customers == {}
    var_30 = loyalty_.LoyaltyAccounts(accounts=var_29)
    assert isinstance(var_30, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_30.accounts).__module__}.{type(var_30.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_30.awarded_transactions == set()
    var_31 = "Invalid unit price."
    assert var_31 == "Invalid unit price."
    var_30.award_points(email=var_31, transaction=(-933, -2119))
    var_33 = loyalty_.LoyaltyAccounts(accounts=var_29)
    assert isinstance(var_33, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_33.accounts).__module__}.{type(var_33.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_33.awarded_transactions == set()
    var_34 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_34, loyalty_.LoyaltyAccounts)
    assert var_34.accounts == b"\t\x9b\x051"
    assert var_34.awarded_transactions == set()
    var_35 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_35).__module__}.{type(var_35).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_35.customers == {}
    var_36 = loyalty_.LoyaltyAccounts(accounts=var_35)
    assert isinstance(var_36, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_36.accounts).__module__}.{type(var_36.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_36.awarded_transactions == set()
    var_37 = "Invalid unit price."
    assert var_37 == "Invalid unit price."
    var_36.award_points(email=var_37, transaction=(-933, -2119))
    var_39 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_39, loyalty_.LoyaltyAccounts)
    assert var_39.accounts == b"\t\x9b\x051"
    assert var_39.awarded_transactions == set()
    var_40 = loyalty_.LoyaltyAccounts(accounts=var_35)
    assert isinstance(var_40, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_40.accounts).__module__}.{type(var_40.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_40.awarded_transactions == set()
    var_41 = loyalty_.LoyaltyAccounts(
        accounts=[
            "Invalid product price.5No items selected for return5card",
            -2534,
            "b,YAy",
        ]
    )
    assert isinstance(var_41, loyalty_.LoyaltyAccounts)
    assert var_41.accounts == [
        "Invalid product price.5No items selected for return5card",
        -2534,
        "b,YAy",
    ]
    assert var_41.awarded_transactions == set()
    var_42 = loyalty_.LoyaltyAccounts(accounts=set())
    assert isinstance(var_42, loyalty_.LoyaltyAccounts)
    assert var_42.accounts == set()
    assert var_42.awarded_transactions == set()
    var_43 = "$FE"
    assert var_43 == "$FE"
    var_27.award_points(email=var_43, transaction={})


@pytest.mark.xfail(strict=True)
def test_98():
    var_0 = loyalty_.LoyaltyAccounts(accounts=())
    assert isinstance(var_0, loyalty_.LoyaltyAccounts)
    assert var_0.accounts == ()
    assert var_0.awarded_transactions == set()
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_1 = loyalty_.LoyaltyAccounts(accounts=set())
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert var_1.accounts == set()
    assert var_1.awarded_transactions == set()
    var_2 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_2).__module__}.{type(var_2).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_2.customers == {}
    var_3 = loyalty_.LoyaltyAccounts(accounts=var_2)
    assert isinstance(var_3, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_3.accounts).__module__}.{type(var_3.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_3.awarded_transactions == set()
    var_4 = "Invalid unit price."
    assert var_4 == "Invalid unit price."
    var_3.award_points(email=var_4, transaction=(-933, -2119))
    var_6 = loyalty_.LoyaltyAccounts(accounts=var_2)
    assert isinstance(var_6, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_6.accounts).__module__}.{type(var_6.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_6.awarded_transactions == set()
    var_7 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_7).__module__}.{type(var_7).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_7.customers == {}
    var_8 = loyalty_.LoyaltyAccounts(accounts=var_7)
    assert isinstance(var_8, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_8.accounts).__module__}.{type(var_8.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.awarded_transactions == set()
    var_9 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_9).__module__}.{type(var_9).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_9.customers == {}
    var_10 = loyalty_.LoyaltyAccounts(accounts=var_9)
    assert isinstance(var_10, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_10.accounts).__module__}.{type(var_10.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_10.awarded_transactions == set()
    var_11 = "unit price5Quantity must be a positive integer."
    assert var_11 == "unit price5Quantity must be a positive integer."
    var_12 = "max_stock4Invalid weight.4Incorrect password. "
    assert var_12 == "max_stock4Invalid weight.4Incorrect password. "
    var_13 = "payment_method"
    assert var_13 == "payment_method"
    var_14 = var_9.update_customer(
        email=var_12,
        current_password=-2759,
        new_name=var_11,
        new_email=None,
        new_phone=var_13,
        new_password=True,
    )
    var_15 = var_10.award_points(email=var_11, transaction=var_14)
    var_10.award_points(email=var_11, transaction=var_15)
    var_17 = loyalty_.LoyaltyAccounts(accounts=None)
    assert isinstance(var_17, loyalty_.LoyaltyAccounts)
    assert var_17.accounts is None
    assert var_17.awarded_transactions == set()
    var_18 = abs
    var_19 = loyalty_.LoyaltyAccounts(accounts=var_18)
    assert isinstance(var_19, loyalty_.LoyaltyAccounts)
    assert var_19.awarded_transactions == set()
    var_20 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_20).__module__}.{type(var_20).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_20.customers == {}
    var_21 = loyalty_.LoyaltyAccounts(accounts=var_20)
    assert isinstance(var_21, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_21.accounts).__module__}.{type(var_21.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_21.awarded_transactions == set()
    var_22 = "Invalid unit price."
    assert var_22 == "Invalid unit price."
    var_21.award_points(email=var_22, transaction=(-933, -2119))
    var_24 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_24, loyalty_.LoyaltyAccounts)
    assert var_24.accounts == b"\t\x9b\x051"
    assert var_24.awarded_transactions == set()
    var_25 = loyalty_.LoyaltyAccounts(accounts=var_20)
    assert isinstance(var_25, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_25.accounts).__module__}.{type(var_25.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_25.awarded_transactions == set()
    var_26 = abs
    var_27 = loyalty_.LoyaltyAccounts(accounts=var_26)
    assert isinstance(var_27, loyalty_.LoyaltyAccounts)
    assert var_27.awarded_transactions == set()
    var_28 = loyalty_.LoyaltyAccounts(accounts=var_20)
    assert isinstance(var_28, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_28.accounts).__module__}.{type(var_28.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_28.awarded_transactions == set()
    var_29 = loyalty_.LoyaltyAccounts(accounts=())
    assert isinstance(var_29, loyalty_.LoyaltyAccounts)
    assert var_29.accounts == ()
    assert var_29.awarded_transactions == set()
    var_30 = abs
    var_31 = loyalty_.LoyaltyAccounts(accounts=var_30)
    assert isinstance(var_31, loyalty_.LoyaltyAccounts)
    assert var_31.awarded_transactions == set()
    var_32 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_32).__module__}.{type(var_32).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_32.customers == {}
    var_33 = loyalty_.LoyaltyAccounts(accounts=var_32)
    assert isinstance(var_33, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_33.accounts).__module__}.{type(var_33.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_33.awarded_transactions == set()
    var_34 = loyalty_.LoyaltyAccounts(accounts=var_30)
    assert isinstance(var_34, loyalty_.LoyaltyAccounts)
    assert var_34.awarded_transactions == set()
    var_35 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_35).__module__}.{type(var_35).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_35.customers == {}
    var_36 = loyalty_.LoyaltyAccounts(accounts=var_35)
    assert isinstance(var_36, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_36.accounts).__module__}.{type(var_36.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_36.awarded_transactions == set()
    var_37 = "unit price5Quantity must be a positive integer."
    assert var_37 == "unit price5Quantity must be a positive integer."
    var_38 = "max_stock4Invalid weight.4Incorrect password. "
    assert var_38 == "max_stock4Invalid weight.4Incorrect password. "
    var_39 = "payment_method"
    assert var_39 == "payment_method"
    var_40 = var_35.update_customer(
        email=var_38,
        current_password=-2759,
        new_name=var_37,
        new_email=None,
        new_phone=var_39,
        new_password=True,
    )
    var_41 = var_36.award_points(email=var_37, transaction=var_40)
    var_36.award_points(email=var_37, transaction=var_41)
    var_43 = loyalty_.LoyaltyAccounts(accounts=var_35)
    assert isinstance(var_43, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_43.accounts).__module__}.{type(var_43.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_43.awarded_transactions == set()
    var_17.award_points(email=var_38, transaction=var_18)


@pytest.mark.xfail(strict=True)
def test_99():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_1, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_1.accounts).__module__}.{type(var_1.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_1.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    var_2 = "Invalid unit price."
    assert var_2 == "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_4, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_4.accounts).__module__}.{type(var_4.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_4.awarded_transactions == set()
    var_5 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_5).__module__}.{type(var_5).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_5.customers == {}
    var_6 = loyalty_.LoyaltyAccounts(accounts=var_5)
    assert isinstance(var_6, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_6.accounts).__module__}.{type(var_6.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_6.awarded_transactions == set()
    var_7 = "Invalid unit price."
    assert var_7 == "Invalid unit price."
    var_6.award_points(email=var_7, transaction=(-933, -2119))
    var_9 = loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")
    assert isinstance(var_9, loyalty_.LoyaltyAccounts)
    assert var_9.accounts == b"\t\x9b\x051"
    assert var_9.awarded_transactions == set()
    var_10 = loyalty_.LoyaltyAccounts(accounts=var_5)
    assert isinstance(var_10, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_10.accounts).__module__}.{type(var_10.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_10.awarded_transactions == set()
    var_11 = loyalty_.LoyaltyAccounts(accounts=None)
    assert isinstance(var_11, loyalty_.LoyaltyAccounts)
    assert var_11.accounts is None
    assert var_11.awarded_transactions == set()
    var_12 = 'k"@=v1si{/]\x0bi>j\r'
    assert var_12 == 'k"@=v1si{/]\x0bi>j\r'
    var_13 = var_0.login_customer(email=var_2, password=var_12)
    var_9.award_points(email=var_7, transaction=var_13)
