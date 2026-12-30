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
from source.accounts.loyalty import Decimal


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
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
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
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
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
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
    var_2 = "Invalid unit price."
    assert var_2 == "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = -669
    assert var_4 == -669
    var_5 = False
    assert var_5 is False
    var_1.redeem_points(
        email=var_2, requested_points=var_4, basket_value=1.2, checkout_successful=var_5
    )


def test_3():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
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
    assert var_4.awarded_transactions == set()
    assert isinstance(var_5, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_5.accounts).__module__}.{type(var_5.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_5.awarded_transactions == set()
    var_6 = "Invalid unit price."
    assert var_6 == "Invalid unit price."
    var_5.award_points(email=var_6, transaction=(-933, -2119))
    var_8 = -669
    assert var_8 == -669
    var_9 = False
    assert var_9 is False
    var_5.redeem_points(
        email=var_6, requested_points=var_8, basket_value=1.2, checkout_successful=var_9
    )
    var_11 = loyalty_.LoyaltyAccounts(accounts=var_4)
    assert isinstance(var_11, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_11.accounts).__module__}.{type(var_11.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_11.awarded_transactions == set()


def test_4():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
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
    assert var_5.awarded_transactions == set()
    assert isinstance(var_6, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_6.accounts).__module__}.{type(var_6.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_6.awarded_transactions == set()
    var_7 = "Invalid unit price."
    assert var_7 == "Invalid unit price."
    var_6.award_points(email=var_7, transaction=(-933, -2119))
    var_9 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_9).__module__}.{type(var_9).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_9.customers == {}
    var_10 = loyalty_.LoyaltyAccounts(accounts=var_9)
    assert var_9.awarded_transactions == set()
    assert isinstance(var_10, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_10.accounts).__module__}.{type(var_10.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_10.awarded_transactions == set()
    var_11 = "Invalid unit price."
    assert var_11 == "Invalid unit price."
    var_10.award_points(email=var_11, transaction=(-933, -2119))
    var_13 = -669
    assert var_13 == -669
    var_14 = False
    assert var_14 is False
    var_10.redeem_points(
        email=var_11,
        requested_points=var_13,
        basket_value=1.2,
        checkout_successful=var_14,
    )
    var_16 = "y"
    assert var_16 == "y"
    var_17 = tuple
    var_10.award_points(email=var_16, transaction=var_17)


def test_5():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
    var_2 = "Invalid unit price."
    assert var_2 == "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = -669
    assert var_4 == -669
    var_5 = False
    assert var_5 is False
    var_1.redeem_points(
        email=var_2, requested_points=var_4, basket_value=1.2, checkout_successful=var_5
    )
    var_7 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_7).__module__}.{type(var_7).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_7.customers == {}
    var_8 = loyalty_.LoyaltyAccounts(accounts=var_7)
    assert var_7.awarded_transactions == set()
    assert isinstance(var_8, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_8.accounts).__module__}.{type(var_8.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.awarded_transactions == set()
    var_9 = "Invalid unit price."
    assert var_9 == "Invalid unit price."
    var_8.award_points(email=var_9, transaction=(-933, -2119))
    var_11 = 415.33
    assert var_11 == pytest.approx(415.33, abs=0.01, rel=0.01)
    var_8.redeem_points(
        email=var_2,
        requested_points=var_5,
        basket_value=var_11,
        checkout_successful=var_5,
    )


def test_6():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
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
    assert var_5.awarded_transactions == set()
    assert isinstance(var_6, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_6.accounts).__module__}.{type(var_6.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_6.awarded_transactions == set()
    var_7 = "Invalid unit price."
    assert var_7 == "Invalid unit price."
    var_6.award_points(email=var_7, transaction=(-933, -2119))
    var_9 = "price/5/FIXED_BUNDLE"
    assert var_9 == "price/5/FIXED_BUNDLE"
    var_10 = "Invalid monetary amount./' applied./Item /available"
    assert var_10 == "Invalid monetary amount./' applied./Item /available"
    var_11 = 13
    assert var_11 == 13
    var_12 = lambda *args, **kwargs: False
    var_13 = var_4.redeem_points(
        email=var_10,
        requested_points=var_11,
        basket_value=var_11,
        checkout_successful=var_12,
    )
    var_1.award_points(email=var_9, transaction=var_13)


def test_7():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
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
    assert var_5.awarded_transactions == set()
    assert isinstance(var_6, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_6.accounts).__module__}.{type(var_6.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_6.awarded_transactions == set()
    var_7 = "Invalid unit price."
    assert var_7 == "Invalid unit price."
    var_6.award_points(email=var_7, transaction=(-933, -2119))
    var_9 = -669
    assert var_9 == -669
    var_10 = False
    assert var_10 is False
    var_6.redeem_points(
        email=var_7,
        requested_points=var_9,
        basket_value=1.2,
        checkout_successful=var_10,
    )
    var_12 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_12).__module__}.{type(var_12).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_12.customers == {}
    var_13 = loyalty_.LoyaltyAccounts(accounts=var_12)
    assert var_12.awarded_transactions == set()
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


def test_8():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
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
    assert var_4.awarded_transactions == set()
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
    var_9 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_9).__module__}.{type(var_9).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_9.customers == {}
    var_10 = loyalty_.LoyaltyAccounts(accounts=var_9)
    assert var_9.awarded_transactions == set()
    assert isinstance(var_10, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_10.accounts).__module__}.{type(var_10.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_10.awarded_transactions == set()
    var_11 = "Invalid unit price."
    assert var_11 == "Invalid unit price."
    var_10.award_points(email=var_11, transaction=(-933, -2119))
    var_13 = -669
    assert var_13 == -669
    var_14 = False
    assert var_14 is False
    var_10.redeem_points(
        email=var_11,
        requested_points=var_13,
        basket_value=1.2,
        checkout_successful=var_14,
    )
    var_16 = -1867.5
    assert var_16 == pytest.approx(-1867.5, abs=0.01, rel=0.01)
    var_1.redeem_points(
        email=var_2,
        requested_points=var_14,
        basket_value=var_16,
        checkout_successful=var_14,
    )


def test_9():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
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
    assert var_4.awarded_transactions == set()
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
    var_9 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_9).__module__}.{type(var_9).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_9.customers == {}
    var_10 = loyalty_.LoyaltyAccounts(accounts=var_9)
    assert var_9.awarded_transactions == set()
    assert isinstance(var_10, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_10.accounts).__module__}.{type(var_10.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_10.awarded_transactions == set()
    var_11 = "Invalid unit price."
    assert var_11 == "Invalid unit price."
    var_10.award_points(email=var_11, transaction=(-933, -2119))
    var_13 = -669
    assert var_13 == -669
    var_14 = False
    assert var_14 is False
    var_10.redeem_points(
        email=var_11,
        requested_points=var_13,
        basket_value=1.2,
        checkout_successful=var_14,
    )
    var_16 = loyalty_.LoyaltyAccounts(accounts=var_9)
    assert isinstance(var_16, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_16.accounts).__module__}.{type(var_16.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_16.awarded_transactions == set()


def test_10():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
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
    var_5 = "Cannot create receipt for empty order-promo_id-Product quantity updated successfully.-At least one eligible product must be specified."
    assert (
        var_5
        == "Cannot create receipt for empty order-promo_id-Product quantity updated successfully.-At least one eligible product must be specified."
    )
    var_6 = "Barcode must contain only digits.4Expiry date cannot be earlier than start date.4other"
    assert (
        var_6
        == "Barcode must contain only digits.4Expiry date cannot be earlier than start date.4other"
    )
    var_7 = 67.25
    assert var_7 == pytest.approx(67.25, abs=0.01, rel=0.01)
    var_8 = False
    assert var_8 is False
    var_9 = var_4.redeem_points(
        email=var_6,
        requested_points={
            "Invalid number of points": "2~ v,uzn\rR9,Vu\t",
            "Password must contain a special character": -1,
        },
        basket_value=var_7,
        checkout_successful=var_8,
    )
    var_1.award_points(email=var_5, transaction=var_9)


def test_11():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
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
    var_5 = "dS"
    assert var_5 == "dS"
    var_1.award_points(email=var_5, transaction=var_4)


def test_12():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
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
    assert var_4.awarded_transactions == set()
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
    var_9 = "dS"
    assert var_9 == "dS"
    var_5.award_points(email=var_9, transaction=var_8)
    var_11 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_11).__module__}.{type(var_11).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_11.customers == {}
    var_12 = loyalty_.LoyaltyAccounts(accounts=var_11)
    assert var_11.awarded_transactions == set()
    assert isinstance(var_12, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_12.accounts).__module__}.{type(var_12.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_12.awarded_transactions == set()
    var_13 = "Invalid unit price."
    assert var_13 == "Invalid unit price."
    var_14 = var_12.award_points(email=var_13, transaction=(-933, -2119))
    var_15 = loyalty_.LoyaltyAccounts(accounts=var_11)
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
    assert var_16.awarded_transactions == set()
    assert isinstance(var_17, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_17.accounts).__module__}.{type(var_17.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_17.awarded_transactions == set()
    var_18 = "Invalid unit price."
    assert var_18 == "Invalid unit price."
    var_17.award_points(email=var_18, transaction=(-933, -2119))
    var_20 = -669
    assert var_20 == -669
    var_21 = False
    assert var_21 is False
    var_17.redeem_points(
        email=var_18,
        requested_points=var_20,
        basket_value=1.2,
        checkout_successful=var_21,
    )
    var_23 = var_12.award_points(email=var_6, transaction=var_14)
    var_17.award_points(email=var_13, transaction=var_23)


def test_13():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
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
    assert var_4.awarded_transactions == set()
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
    var_9 = "dS"
    assert var_9 == "dS"
    var_5.award_points(email=var_9, transaction=var_8)
    var_11 = "g\x0cfPJ#Yt@{L=JTzJP\x0b\x0b"
    assert var_11 == "g\x0cfPJ#Yt@{L=JTzJP\x0b\x0b"
    var_12 = -162.2
    assert var_12 == pytest.approx(-162.2, abs=0.01, rel=0.01)
    var_13 = False
    assert var_13 is False
    var_5.redeem_points(
        email=var_11,
        requested_points=1.2,
        basket_value=var_12,
        checkout_successful=var_13,
    )


def test_14():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")


def test_15():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
    var_2 = '-Tj>_<"[,r/U4v!:E*~'
    assert var_2 == '-Tj>_<"[,r/U4v!:E*~'
    var_3 = var_0.login_customer(email='^H"^okL*J', password=var_2)
    var_1.award_points(email=var_2, transaction=var_3)


def test_16():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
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
    var_5 = "dS"
    assert var_5 == "dS"
    var_1.award_points(email=var_5, transaction=var_4)
    var_7 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_7).__module__}.{type(var_7).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_7.customers == {}
    var_8 = loyalty_.LoyaltyAccounts(accounts=var_7)
    assert var_7.awarded_transactions == set()
    assert isinstance(var_8, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_8.accounts).__module__}.{type(var_8.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.awarded_transactions == set()
    var_9 = "Invalid unit price."
    assert var_9 == "Invalid unit price."
    var_8.award_points(email=var_9, transaction=(-933, -2119))
    var_11 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_11).__module__}.{type(var_11).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_11.customers == {}
    var_12 = loyalty_.LoyaltyAccounts(accounts=var_11)
    assert var_11.awarded_transactions == set()
    assert isinstance(var_12, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_12.accounts).__module__}.{type(var_12.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_12.awarded_transactions == set()
    var_13 = "Invalid unit price."
    assert var_13 == "Invalid unit price."
    var_12.award_points(email=var_13, transaction=(-933, -2119))
    var_15 = loyalty_.LoyaltyAccounts(accounts=var_11)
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
    assert var_16.awarded_transactions == set()
    assert isinstance(var_17, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_17.accounts).__module__}.{type(var_17.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_17.awarded_transactions == set()
    var_18 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_18).__module__}.{type(var_18).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_18.customers == {}
    var_19 = loyalty_.LoyaltyAccounts(accounts=var_18)
    assert var_18.awarded_transactions == set()
    assert isinstance(var_19, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_19.accounts).__module__}.{type(var_19.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_19.awarded_transactions == set()
    var_20 = "Invalid unit price."
    assert var_20 == "Invalid unit price."
    var_19.award_points(email=var_20, transaction=(-933, -2119))
    var_22 = -669
    assert var_22 == -669
    var_23 = False
    assert var_23 is False
    var_19.redeem_points(
        email=var_20,
        requested_points=var_22,
        basket_value=1.2,
        checkout_successful=var_23,
    )
    var_25 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_25).__module__}.{type(var_25).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_25.customers == {}
    var_26 = loyalty_.LoyaltyAccounts(accounts=var_25)
    assert var_25.awarded_transactions == set()
    assert isinstance(var_26, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_26.accounts).__module__}.{type(var_26.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_26.awarded_transactions == set()
    var_27 = '-Tj>_<"[,r/U4v!:E*~'
    assert var_27 == '-Tj>_<"[,r/U4v!:E*~'
    var_28 = var_25.login_customer(email='^H"^okL*J', password=var_27)
    var_26.award_points(email=var_27, transaction=var_28)
    var_30 = abs
    var_19.award_points(email=var_2, transaction=var_30)


def test_17():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
    var_2 = "Invalid unit price."
    assert var_2 == "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = -669
    assert var_4 == -669
    var_5 = False
    assert var_5 is False
    var_1.redeem_points(
        email=var_2, requested_points=var_4, basket_value=1.2, checkout_successful=var_5
    )
    var_7 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_7).__module__}.{type(var_7).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_7.customers == {}
    var_8 = loyalty_.LoyaltyAccounts(accounts=var_7)
    assert var_7.awarded_transactions == set()
    assert isinstance(var_8, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_8.accounts).__module__}.{type(var_8.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.awarded_transactions == set()
    var_9 = '-Tj>_<"[,r/U4v!:E*~'
    assert var_9 == '-Tj>_<"[,r/U4v!:E*~'
    var_10 = var_7.login_customer(email='^H"^okL*J', password=var_9)
    var_8.award_points(email=var_9, transaction=var_10)
    var_12 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_12).__module__}.{type(var_12).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_12.customers == {}
    var_13 = loyalty_.LoyaltyAccounts(accounts=var_12)
    assert var_12.awarded_transactions == set()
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
    assert var_17.awarded_transactions == set()
    assert isinstance(var_18, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_18.accounts).__module__}.{type(var_18.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_18.awarded_transactions == set()
    var_19 = "Invalid unit price."
    assert var_19 == "Invalid unit price."
    var_18.award_points(email=var_19, transaction=(-933, -2119))
    var_21 = loyalty_.LoyaltyAccounts(accounts=var_17)
    assert isinstance(var_21, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_21.accounts).__module__}.{type(var_21.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_21.awarded_transactions == set()
    var_22 = "dS"
    assert var_22 == "dS"
    var_18.award_points(email=var_22, transaction=var_21)
    var_24 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_24).__module__}.{type(var_24).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_24.customers == {}
    var_25 = loyalty_.LoyaltyAccounts(accounts=var_24)
    assert var_24.awarded_transactions == set()
    assert isinstance(var_25, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_25.accounts).__module__}.{type(var_25.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_25.awarded_transactions == set()
    var_26 = "Invalid unit price."
    assert var_26 == "Invalid unit price."
    var_25.award_points(email=var_26, transaction=(-933, -2119))
    var_28 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_28, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_28.accounts).__module__}.{type(var_28.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_28.awarded_transactions == set()


def test_18():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
    var_2 = '-Tj>_<"[,r/U4v!:E*~'
    assert var_2 == '-Tj>_<"[,r/U4v!:E*~'
    var_3 = var_0.login_customer(email='^H"^okL*J', password=var_2)
    var_4 = var_1.award_points(email=var_2, transaction=var_3)
    var_5 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_5).__module__}.{type(var_5).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_5.customers == {}
    var_6 = loyalty_.LoyaltyAccounts(accounts=var_5)
    assert var_5.awarded_transactions == set()
    assert isinstance(var_6, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_6.accounts).__module__}.{type(var_6.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_6.awarded_transactions == set()
    var_7 = "Invalid unit price."
    assert var_7 == "Invalid unit price."
    var_6.award_points(email=var_7, transaction=(-933, -2119))
    var_9 = loyalty_.LoyaltyAccounts(accounts=var_5)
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
    assert var_10.awarded_transactions == set()
    assert isinstance(var_11, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_11.accounts).__module__}.{type(var_11.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_11.awarded_transactions == set()
    var_12 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_12).__module__}.{type(var_12).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_12.customers == {}
    var_13 = loyalty_.LoyaltyAccounts(accounts=var_12)
    assert var_12.awarded_transactions == set()
    assert isinstance(var_13, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_13.accounts).__module__}.{type(var_13.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_13.awarded_transactions == set()
    var_14 = "Invalid unit price."
    assert var_14 == "Invalid unit price."
    var_13.award_points(email=var_14, transaction=(-933, -2119))
    var_16 = -669
    assert var_16 == -669
    var_17 = False
    assert var_17 is False
    var_13.redeem_points(
        email=var_14,
        requested_points=var_16,
        basket_value=1.2,
        checkout_successful=var_17,
    )
    var_19 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_19).__module__}.{type(var_19).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_19.customers == {}
    var_20 = loyalty_.LoyaltyAccounts(accounts=var_19)
    assert var_19.awarded_transactions == set()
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
    assert var_23.awarded_transactions == set()
    assert isinstance(var_24, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_24.accounts).__module__}.{type(var_24.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_24.awarded_transactions == set()
    var_25 = "Invalid unit price."
    assert var_25 == "Invalid unit price."
    var_24.award_points(email=var_25, transaction=(-933, -2119))
    var_27 = loyalty_.LoyaltyAccounts(accounts=var_23)
    assert isinstance(var_27, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_27.accounts).__module__}.{type(var_27.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_27.awarded_transactions == set()
    var_28 = "dS"
    assert var_28 == "dS"
    var_24.award_points(email=var_28, transaction=var_27)
    var_30 = -3998.92
    assert var_30 == pytest.approx(-3998.92, abs=0.01, rel=0.01)
    var_11.redeem_points(
        email=var_7,
        requested_points=var_4,
        basket_value=var_30,
        checkout_successful=var_17,
    )


def test_19():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
    var_2 = '-Tj>_<"[,r/U4v!:E*~'
    assert var_2 == '-Tj>_<"[,r/U4v!:E*~'
    var_3 = var_0.login_customer(email='^H"^okL*J', password=var_2)
    var_1.award_points(email=var_2, transaction=var_3)
    var_5 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_5).__module__}.{type(var_5).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_5.customers == {}
    var_6 = loyalty_.LoyaltyAccounts(accounts=var_5)
    assert var_5.awarded_transactions == set()
    assert isinstance(var_6, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_6.accounts).__module__}.{type(var_6.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_6.awarded_transactions == set()
    var_7 = "Invalid unit price."
    assert var_7 == "Invalid unit price."
    var_6.award_points(email=var_7, transaction=(-933, -2119))
    var_9 = -669
    assert var_9 == -669
    var_10 = False
    assert var_10 is False
    var_6.redeem_points(
        email=var_7,
        requested_points=var_9,
        basket_value=1.2,
        checkout_successful=var_10,
    )
    var_12 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_12).__module__}.{type(var_12).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_12.customers == {}
    var_13 = loyalty_.LoyaltyAccounts(accounts=var_12)
    assert var_12.awarded_transactions == set()
    assert isinstance(var_13, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_13.accounts).__module__}.{type(var_13.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_13.awarded_transactions == set()
    var_14 = "Invalid unit price."
    assert var_14 == "Invalid unit price."
    var_13.award_points(email=var_14, transaction=(-933, -2119))
    var_16 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_16).__module__}.{type(var_16).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_16.customers == {}
    var_17 = loyalty_.LoyaltyAccounts(accounts=var_16)
    assert var_16.awarded_transactions == set()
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
    var_21 = "dS"
    assert var_21 == "dS"
    var_17.award_points(email=var_21, transaction=var_20)
    var_23 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_23).__module__}.{type(var_23).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_23.customers == {}
    var_24 = loyalty_.LoyaltyAccounts(accounts=var_23)
    assert var_23.awarded_transactions == set()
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
    assert var_25.awarded_transactions == set()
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
    var_6.award_points(email=var_2, transaction=var_13)


def test_20():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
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
    assert var_5.awarded_transactions == set()
    assert isinstance(var_6, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_6.accounts).__module__}.{type(var_6.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_6.awarded_transactions == set()
    var_7 = "Invalid unit price."
    assert var_7 == "Invalid unit price."
    var_6.award_points(email=var_7, transaction=(-933, -2119))
    var_9 = -669
    assert var_9 == -669
    var_10 = False
    assert var_10 is False
    var_6.redeem_points(
        email=var_7,
        requested_points=var_9,
        basket_value=1.2,
        checkout_successful=var_10,
    )
    var_12 = "E)@A6{v_%h"
    assert var_12 == "E)@A6{v_%h"
    var_1.award_points(email=var_12, transaction=())


def test_21():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
    var_2 = '-Tj>_<"[,r/U4v!:E*~'
    assert var_2 == '-Tj>_<"[,r/U4v!:E*~'
    var_3 = var_0.login_customer(email='^H"^okL*J', password=var_2)
    var_1.award_points(email=var_2, transaction=var_3)
    var_5 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_5).__module__}.{type(var_5).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_5.customers == {}
    var_6 = loyalty_.LoyaltyAccounts(accounts=var_5)
    assert var_5.awarded_transactions == set()
    assert isinstance(var_6, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_6.accounts).__module__}.{type(var_6.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_6.awarded_transactions == set()
    var_7 = "Invalid unit price."
    assert var_7 == "Invalid unit price."
    var_6.award_points(email=var_7, transaction=(-933, -2119))
    var_9 = loyalty_.LoyaltyAccounts(accounts=var_5)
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
    assert var_10.awarded_transactions == set()
    assert isinstance(var_11, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_11.accounts).__module__}.{type(var_11.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_11.awarded_transactions == set()
    var_12 = "Q"
    assert var_12 == "Q"
    var_13 = list
    var_14 = -942.23
    assert var_14 == pytest.approx(-942.23, abs=0.01, rel=0.01)
    var_15 = False
    assert var_15 is False
    var_6.redeem_points(
        email=var_12,
        requested_points=var_13,
        basket_value=var_14,
        checkout_successful=var_15,
    )


def test_22():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
    var_2 = "Invalid unit price."
    assert var_2 == "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = -669
    assert var_4 == -669
    var_5 = False
    assert var_5 is False
    var_1.redeem_points(
        email=var_2, requested_points=var_4, basket_value=1.2, checkout_successful=var_5
    )
    var_7 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_7).__module__}.{type(var_7).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_7.customers == {}
    var_8 = loyalty_.LoyaltyAccounts(accounts=var_7)
    assert var_7.awarded_transactions == set()
    assert isinstance(var_8, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_8.accounts).__module__}.{type(var_8.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.awarded_transactions == set()
    var_9 = "Invalid unit price."
    assert var_9 == "Invalid unit price."
    var_8.award_points(email=var_9, transaction=(-933, -2119))
    var_11 = loyalty_.LoyaltyAccounts(accounts=var_7)
    assert isinstance(var_11, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_11.accounts).__module__}.{type(var_11.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_11.awarded_transactions == set()
    var_12 = "dS"
    assert var_12 == "dS"
    var_8.award_points(email=var_12, transaction=var_11)
    var_14 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_14).__module__}.{type(var_14).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_14.customers == {}
    var_15 = loyalty_.LoyaltyAccounts(accounts=var_14)
    assert var_14.awarded_transactions == set()
    assert isinstance(var_15, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_15.accounts).__module__}.{type(var_15.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_15.awarded_transactions == set()
    var_16 = '-Tj>_<"[,r/U4v!:E*~'
    assert var_16 == '-Tj>_<"[,r/U4v!:E*~'
    var_17 = var_14.login_customer(email='^H"^okL*J', password=var_16)
    var_15.award_points(email=var_16, transaction=var_17)
    var_19 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_19).__module__}.{type(var_19).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_19.customers == {}
    var_20 = loyalty_.LoyaltyAccounts(accounts=var_19)
    assert var_19.awarded_transactions == set()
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
    assert var_21.awarded_transactions == set()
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
    var_26 = "Password must contain a number"
    assert var_26 == "Password must contain a number"
    var_27 = bytes
    var_11.award_points(email=var_26, transaction=var_27)


def test_23():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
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
    var_5 = "dS"
    assert var_5 == "dS"
    var_1.award_points(email=var_5, transaction=var_4)
    var_7 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_7).__module__}.{type(var_7).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_7.customers == {}
    var_8 = loyalty_.LoyaltyAccounts(accounts=var_7)
    assert var_7.awarded_transactions == set()
    assert isinstance(var_8, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_8.accounts).__module__}.{type(var_8.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.awarded_transactions == set()
    var_9 = "Invalid unit price."
    assert var_9 == "Invalid unit price."
    var_8.award_points(email=var_9, transaction=(-933, -2119))
    var_11 = -669
    assert var_11 == -669
    var_12 = False
    assert var_12 is False
    var_8.redeem_points(
        email=var_9,
        requested_points=var_11,
        basket_value=1.2,
        checkout_successful=var_12,
    )
    var_14 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_14).__module__}.{type(var_14).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_14.customers == {}
    var_15 = loyalty_.LoyaltyAccounts(accounts=var_14)
    assert var_14.awarded_transactions == set()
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
    assert var_16.awarded_transactions == set()
    assert isinstance(var_17, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_17.accounts).__module__}.{type(var_17.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_17.awarded_transactions == set()
    var_18 = "Invalid unit price."
    assert var_18 == "Invalid unit price."
    var_17.award_points(email=var_18, transaction=(-933, -2119))
    var_20 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_20).__module__}.{type(var_20).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_20.customers == {}
    var_21 = loyalty_.LoyaltyAccounts(accounts=var_20)
    assert var_20.awarded_transactions == set()
    assert isinstance(var_21, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_21.accounts).__module__}.{type(var_21.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_21.awarded_transactions == set()
    var_22 = "Invalid unit price."
    assert var_22 == "Invalid unit price."
    var_21.award_points(email=var_22, transaction=(-933, -2119))
    var_24 = loyalty_.LoyaltyAccounts(accounts=var_20)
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
    assert var_25.awarded_transactions == set()
    assert isinstance(var_26, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_26.accounts).__module__}.{type(var_26.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_26.awarded_transactions == set()
    var_27 = '-Tj>_<"[,r/U4v!:E*~'
    assert var_27 == '-Tj>_<"[,r/U4v!:E*~'
    var_28 = var_25.login_customer(email='^H"^okL*J', password=var_27)
    var_26.award_points(email=var_27, transaction=var_28)
    var_30 = '"[j;.'
    assert var_30 == '"[j;.'
    var_1.award_points(email=var_30, transaction={"07[0-9]{9}": 569})


def test_24():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
    var_2 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_2).__module__}.{type(var_2).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_2.customers == {}
    var_3 = loyalty_.LoyaltyAccounts(accounts=var_2)
    assert var_2.awarded_transactions == set()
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
    assert var_7.awarded_transactions == set()
    assert isinstance(var_8, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_8.accounts).__module__}.{type(var_8.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.awarded_transactions == set()
    var_9 = "Invalid unit price."
    assert var_9 == "Invalid unit price."
    var_8.award_points(email=var_9, transaction=(-933, -2119))
    var_11 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_11).__module__}.{type(var_11).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_11.customers == {}
    var_12 = loyalty_.LoyaltyAccounts(accounts=var_11)
    assert var_11.awarded_transactions == set()
    assert isinstance(var_12, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_12.accounts).__module__}.{type(var_12.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_12.awarded_transactions == set()
    var_13 = '-Tj>_<"[,r/U4v!:E*~'
    assert var_13 == '-Tj>_<"[,r/U4v!:E*~'
    var_14 = var_11.login_customer(email='^H"^okL*J', password=var_13)
    var_12.award_points(email=var_13, transaction=var_14)
    var_16 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_16).__module__}.{type(var_16).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_16.customers == {}
    var_17 = loyalty_.LoyaltyAccounts(accounts=var_16)
    assert var_16.awarded_transactions == set()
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
    var_21 = "dS"
    assert var_21 == "dS"
    var_17.award_points(email=var_21, transaction=var_20)
    var_23 = ":VR\\k:R\x0bg^[\x0c"
    assert var_23 == ":VR\\k:R\x0bg^[\x0c"
    var_24 = 650.35
    assert var_24 == pytest.approx(650.35, abs=0.01, rel=0.01)
    var_25 = False
    assert var_25 is False
    var_6.redeem_points(
        email=var_23,
        requested_points=set(),
        basket_value=var_24,
        checkout_successful=var_25,
    )


def test_25():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
    var_2 = '-Tj>_<"[,r/U4v!:E*~'
    assert var_2 == '-Tj>_<"[,r/U4v!:E*~'
    var_3 = var_0.login_customer(email='^H"^okL*J', password=var_2)
    var_1.award_points(email=var_2, transaction=var_3)
    var_5 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_5).__module__}.{type(var_5).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_5.customers == {}
    var_6 = loyalty_.LoyaltyAccounts(accounts=var_5)
    assert var_5.awarded_transactions == set()
    assert isinstance(var_6, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_6.accounts).__module__}.{type(var_6.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_6.awarded_transactions == set()
    var_7 = "Invalid unit price."
    assert var_7 == "Invalid unit price."
    var_6.award_points(email=var_7, transaction=(-933, -2119))
    var_9 = loyalty_.LoyaltyAccounts(accounts=var_5)
    assert isinstance(var_9, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_9.accounts).__module__}.{type(var_9.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_9.awarded_transactions == set()
    var_10 = "dS"
    assert var_10 == "dS"
    var_6.award_points(email=var_10, transaction=var_9)
    var_12 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_12).__module__}.{type(var_12).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_12.customers == {}
    var_13 = loyalty_.LoyaltyAccounts(accounts=var_12)
    assert var_12.awarded_transactions == set()
    assert isinstance(var_13, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_13.accounts).__module__}.{type(var_13.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_13.awarded_transactions == set()
    var_14 = "Invalid unit price."
    assert var_14 == "Invalid unit price."
    var_13.award_points(email=var_14, transaction=(-933, -2119))
    var_16 = -669
    assert var_16 == -669
    var_17 = False
    assert var_17 is False
    var_13.redeem_points(
        email=var_14,
        requested_points=var_16,
        basket_value=1.2,
        checkout_successful=var_17,
    )
    var_19 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_19).__module__}.{type(var_19).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_19.customers == {}
    var_20 = loyalty_.LoyaltyAccounts(accounts=var_19)
    assert var_19.awarded_transactions == set()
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
    assert var_21.awarded_transactions == set()
    assert isinstance(var_22, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_22.accounts).__module__}.{type(var_22.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_22.awarded_transactions == set()
    var_23 = "Invalid unit price."
    assert var_23 == "Invalid unit price."
    var_22.award_points(email=var_23, transaction=(-933, -2119))
    var_25 = loyalty_.LoyaltyAccounts(accounts=var_19)
    assert isinstance(var_25, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_25.accounts).__module__}.{type(var_25.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_25.awarded_transactions == set()


def test_26():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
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
    var_5 = "dS"
    assert var_5 == "dS"
    var_1.award_points(email=var_5, transaction=var_4)
    var_7 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_7).__module__}.{type(var_7).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_7.customers == {}
    var_8 = loyalty_.LoyaltyAccounts(accounts=var_7)
    assert var_7.awarded_transactions == set()
    assert isinstance(var_8, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_8.accounts).__module__}.{type(var_8.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.awarded_transactions == set()
    var_9 = "Invalid unit price."
    assert var_9 == "Invalid unit price."
    var_8.award_points(email=var_9, transaction=(-933, -2119))
    var_11 = -669
    assert var_11 == -669
    var_12 = False
    assert var_12 is False
    var_8.redeem_points(
        email=var_9,
        requested_points=var_11,
        basket_value=1.2,
        checkout_successful=var_12,
    )
    var_14 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_14).__module__}.{type(var_14).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_14.customers == {}
    var_15 = loyalty_.LoyaltyAccounts(accounts=var_14)
    assert var_14.awarded_transactions == set()
    assert isinstance(var_15, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_15.accounts).__module__}.{type(var_15.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_15.awarded_transactions == set()
    var_16 = '-Tj>_<"[,r/U4v!:E*~'
    assert var_16 == '-Tj>_<"[,r/U4v!:E*~'
    var_17 = var_14.login_customer(email='^H"^okL*J', password=var_16)
    var_15.award_points(email=var_16, transaction=var_17)
    var_19 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_19).__module__}.{type(var_19).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_19.customers == {}
    var_20 = loyalty_.LoyaltyAccounts(accounts=var_19)
    assert var_19.awarded_transactions == set()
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
    assert var_23.awarded_transactions == set()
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
    assert var_25.awarded_transactions == set()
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
    var_30 = loyalty_.LoyaltyAccounts(accounts=var_25)
    assert isinstance(var_30, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_30.accounts).__module__}.{type(var_30.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_30.awarded_transactions == set()


def test_27():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
    var_2 = "o"
    assert var_2 == "o"
    var_3 = float
    var_1.redeem_points(
        email=var_2,
        requested_points="_!RE]\t``N",
        basket_value=var_3,
        checkout_successful="ZLs]b}a=b#2[-",
    )


def test_28():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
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
    var_5 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_5, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_5.accounts).__module__}.{type(var_5.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_5.awarded_transactions == set()


def test_29():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
    var_2 = "]0Rgi!'5#Es\\mWE\\Ut"
    assert var_2 == "]0Rgi!'5#Es\\mWE\\Ut"
    var_3 = -509
    assert var_3 == -509
    var_4 = 1.2
    assert var_4 == pytest.approx(1.2, abs=0.01, rel=0.01)
    var_5 = False
    assert var_5 is False
    var_1.redeem_points(
        email=var_2,
        requested_points=var_3,
        basket_value=var_4,
        checkout_successful=var_5,
    )


def test_30():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
    var_2 = "]0Rgi!'5#Es\\mWE\\Ut"
    assert var_2 == "]0Rgi!'5#Es\\mWE\\Ut"
    var_3 = -509
    assert var_3 == -509
    var_4 = 1.2
    assert var_4 == pytest.approx(1.2, abs=0.01, rel=0.01)
    var_5 = False
    assert var_5 is False
    var_1.redeem_points(
        email=var_2,
        requested_points=var_3,
        basket_value=var_4,
        checkout_successful=var_5,
    )
    var_7 = "8dzcy"
    assert var_7 == "8dzcy"
    var_8 = -1175
    assert var_8 == -1175
    var_9 = lambda *args, **kwargs: []
    var_1.redeem_points(
        email=var_7,
        requested_points=var_8,
        basket_value=var_9,
        checkout_successful=var_5,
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
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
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
    var_5 = "dS"
    assert var_5 == "dS"
    var_1.award_points(email=var_5, transaction=var_4)
    var_7 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_7).__module__}.{type(var_7).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_7.customers == {}
    var_8 = loyalty_.LoyaltyAccounts(accounts=var_7)
    assert var_7.awarded_transactions == set()
    assert isinstance(var_8, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_8.accounts).__module__}.{type(var_8.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.awarded_transactions == set()
    var_9 = "]0Rgi!'5#Es\\mWE\\Ut"
    assert var_9 == "]0Rgi!'5#Es\\mWE\\Ut"
    var_10 = -509
    assert var_10 == -509
    var_11 = 1.2
    assert var_11 == pytest.approx(1.2, abs=0.01, rel=0.01)
    var_12 = False
    assert var_12 is False
    var_8.redeem_points(
        email=var_9,
        requested_points=var_10,
        basket_value=var_11,
        checkout_successful=var_12,
    )
    var_14 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_14).__module__}.{type(var_14).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_14.customers == {}
    var_15 = loyalty_.LoyaltyAccounts(accounts=var_14)
    assert var_14.awarded_transactions == set()
    assert isinstance(var_15, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_15.accounts).__module__}.{type(var_15.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_15.awarded_transactions == set()
    var_16 = "o"
    assert var_16 == "o"
    var_17 = float
    var_15.redeem_points(
        email=var_16,
        requested_points="_!RE]\t``N",
        basket_value=var_17,
        checkout_successful="ZLs]b}a=b#2[-",
    )
    var_19 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_19).__module__}.{type(var_19).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_19.customers == {}
    var_20 = loyalty_.LoyaltyAccounts(accounts=var_19)
    assert var_19.awarded_transactions == set()
    assert isinstance(var_20, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_20.accounts).__module__}.{type(var_20.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_20.awarded_transactions == set()
    var_21 = "Invalid unit price."
    assert var_21 == "Invalid unit price."
    var_20.award_points(email=var_21, transaction=(-933, -2119))
    var_23 = loyalty_.LoyaltyAccounts(accounts=var_7)
    assert isinstance(var_23, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_23.accounts).__module__}.{type(var_23.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_23.awarded_transactions == set()


def test_32():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
    var_2 = "o"
    assert var_2 == "o"
    var_3 = float
    var_1.redeem_points(
        email=var_2,
        requested_points="_!RE]\t``N",
        basket_value=var_3,
        checkout_successful="ZLs]b}a=b#2[-",
    )
    var_5 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_5).__module__}.{type(var_5).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_5.customers == {}
    var_6 = loyalty_.LoyaltyAccounts(accounts=var_5)
    assert var_5.awarded_transactions == set()
    assert isinstance(var_6, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_6.accounts).__module__}.{type(var_6.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_6.awarded_transactions == set()
    var_7 = "Invalid unit price."
    assert var_7 == "Invalid unit price."
    var_6.award_points(email=var_7, transaction=(-933, -2119))
    var_9 = -669
    assert var_9 == -669
    var_10 = False
    assert var_10 is False
    var_6.redeem_points(
        email=var_7,
        requested_points=var_9,
        basket_value=1.2,
        checkout_successful=var_10,
    )
    var_12 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_12).__module__}.{type(var_12).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_12.customers == {}
    var_13 = loyalty_.LoyaltyAccounts(accounts=var_12)
    assert var_12.awarded_transactions == set()
    assert isinstance(var_13, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_13.accounts).__module__}.{type(var_13.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_13.awarded_transactions == set()
    var_14 = '-Tj>_<"[,r/U4v!:E*~'
    assert var_14 == '-Tj>_<"[,r/U4v!:E*~'
    var_15 = var_12.login_customer(email='^H"^okL*J', password=var_14)
    var_13.award_points(email=var_14, transaction=var_15)
    var_17 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_17).__module__}.{type(var_17).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_17.customers == {}
    var_18 = loyalty_.LoyaltyAccounts(accounts=var_17)
    assert var_17.awarded_transactions == set()
    assert isinstance(var_18, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_18.accounts).__module__}.{type(var_18.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_18.awarded_transactions == set()
    var_19 = "Invalid unit price."
    assert var_19 == "Invalid unit price."
    var_18.award_points(email=var_19, transaction=(-933, -2119))
    var_21 = loyalty_.LoyaltyAccounts(accounts=var_17)
    assert isinstance(var_21, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_21.accounts).__module__}.{type(var_21.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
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
    assert var_23.awarded_transactions == set()
    assert isinstance(var_24, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_24.accounts).__module__}.{type(var_24.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_24.awarded_transactions == set()


def test_33():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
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
    assert var_6.awarded_transactions == set()
    assert isinstance(var_7, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_7.accounts).__module__}.{type(var_7.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_7.awarded_transactions == set()
    var_8 = "GQ\x0cg?f"
    assert var_8 == "GQ\x0cg?f"
    var_9 = bool
    var_4.award_points(email=var_8, transaction=var_9)


def test_34():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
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
    assert var_4.awarded_transactions == set()
    assert isinstance(var_5, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_5.accounts).__module__}.{type(var_5.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_5.awarded_transactions == set()
    var_6 = "o"
    assert var_6 == "o"
    var_7 = float
    var_5.redeem_points(
        email=var_6,
        requested_points="_!RE]\t``N",
        basket_value=var_7,
        checkout_successful="ZLs]b}a=b#2[-",
    )
    var_9 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_9).__module__}.{type(var_9).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_9.customers == {}
    var_10 = loyalty_.LoyaltyAccounts(accounts=var_9)
    assert var_9.awarded_transactions == set()
    assert isinstance(var_10, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_10.accounts).__module__}.{type(var_10.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_10.awarded_transactions == set()
    var_11 = "]0Rgi!'5#Es\\mWE\\Ut"
    assert var_11 == "]0Rgi!'5#Es\\mWE\\Ut"
    var_12 = -509
    assert var_12 == -509
    var_13 = 1.2
    assert var_13 == pytest.approx(1.2, abs=0.01, rel=0.01)
    var_14 = False
    assert var_14 is False
    var_10.redeem_points(
        email=var_11,
        requested_points=var_12,
        basket_value=var_13,
        checkout_successful=var_14,
    )
    var_16 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_16).__module__}.{type(var_16).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_16.customers == {}
    var_17 = loyalty_.LoyaltyAccounts(accounts=var_16)
    assert var_16.awarded_transactions == set()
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
    var_21 = loyalty_.LoyaltyAccounts(accounts=var_16)
    assert isinstance(var_21, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_21.accounts).__module__}.{type(var_21.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_21.awarded_transactions == set()
    var_22 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_22).__module__}.{type(var_22).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_22.customers == {}
    var_23 = loyalty_.LoyaltyAccounts(accounts=var_22)
    assert var_22.awarded_transactions == set()
    assert isinstance(var_23, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_23.accounts).__module__}.{type(var_23.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_23.awarded_transactions == set()
    var_24 = '-Tj>_<"[,r/U4v!:E*~'
    assert var_24 == '-Tj>_<"[,r/U4v!:E*~'
    var_25 = var_22.login_customer(email='^H"^okL*J', password=var_24)
    var_23.award_points(email=var_24, transaction=var_25)
    var_27 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_27).__module__}.{type(var_27).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_27.customers == {}
    var_28 = loyalty_.LoyaltyAccounts(accounts=var_27)
    assert var_27.awarded_transactions == set()
    assert isinstance(var_28, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_28.accounts).__module__}.{type(var_28.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_28.awarded_transactions == set()
    var_29 = "Invalid unit price."
    assert var_29 == "Invalid unit price."
    var_28.award_points(email=var_29, transaction=(-933, -2119))
    var_31 = -669
    assert var_31 == -669
    var_32 = False
    assert var_32 is False
    var_28.redeem_points(
        email=var_29,
        requested_points=var_31,
        basket_value=1.2,
        checkout_successful=var_32,
    )
    var_34 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_34).__module__}.{type(var_34).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_34.customers == {}
    var_35 = loyalty_.LoyaltyAccounts(accounts=var_34)
    assert var_34.awarded_transactions == set()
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
    assert var_36.awarded_transactions == set()
    assert isinstance(var_37, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_37.accounts).__module__}.{type(var_37.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_37.awarded_transactions == set()
    var_38 = "Invalid unit price."
    assert var_38 == "Invalid unit price."
    var_37.award_points(email=var_38, transaction=(-933, -2119))
    var_40 = loyalty_.LoyaltyAccounts(accounts=var_36)
    assert isinstance(var_40, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_40.accounts).__module__}.{type(var_40.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_40.awarded_transactions == set()
    var_41 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_41).__module__}.{type(var_41).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_41.customers == {}
    var_42 = loyalty_.LoyaltyAccounts(accounts=var_41)
    assert var_41.awarded_transactions == set()
    assert isinstance(var_42, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_42.accounts).__module__}.{type(var_42.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_42.awarded_transactions == set()
    var_43 = "Invalid unit price."
    assert var_43 == "Invalid unit price."
    var_42.award_points(email=var_43, transaction=(-933, -2119))
    var_45 = loyalty_.LoyaltyAccounts(accounts=var_41)
    assert isinstance(var_45, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_45.accounts).__module__}.{type(var_45.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_45.awarded_transactions == set()
    var_46 = "dS"
    assert var_46 == "dS"
    var_42.award_points(email=var_46, transaction=var_45)
    var_48 = "EY=\r X\t|wIy\x0cknsX"
    assert var_48 == "EY=\r X\t|wIy\x0cknsX"
    var_49 = -439
    assert var_49 == -439
    var_50 = 1.2
    assert var_50 == pytest.approx(1.2, abs=0.01, rel=0.01)
    var_51 = False
    assert var_51 is False
    var_20.redeem_points(
        email=var_48,
        requested_points=var_49,
        basket_value=var_50,
        checkout_successful=var_51,
    )


@pytest.mark.xfail(strict=True)
def test_35():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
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
    assert var_4.awarded_transactions == set()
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
    var_10 = "items.Maximum redemption limit exceeded"
    assert var_10 == "items.Maximum redemption limit exceeded"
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


def test_36():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
    var_2 = "start_date.Email and password are required"
    assert var_2 == "start_date.Email and password are required"
    var_3 = 2
    assert var_3 == 2
    var_4 = 400.99
    assert var_4 == pytest.approx(400.99, abs=0.01, rel=0.01)
    var_5 = abs
    var_1.redeem_points(
        email=var_2,
        requested_points=var_3,
        basket_value=var_4,
        checkout_successful=var_5,
    )


@pytest.mark.xfail(strict=True)
def test_37():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
    var_2 = "Invalid unit price."
    assert var_2 == "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = -669
    assert var_4 == -669
    var_5 = False
    assert var_5 is False
    var_6 = var_1.redeem_points(
        email=var_2, requested_points=var_4, basket_value=1.2, checkout_successful=var_5
    )
    var_7 = -3646
    assert var_7 == -3646
    var_1.redeem_points(
        email=[-314.0, 3, -1191.99],
        requested_points=var_7,
        basket_value=var_6,
        checkout_successful=True,
    )


@pytest.mark.xfail(strict=True)
def test_38():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
    var_1.award_points(email={10000000, True}, transaction=var_1)


def test_39():
    with pytest.raises(TypeError):
        loyalty_.LoyaltyAccounts(accounts=(769.68,))


@pytest.mark.xfail(strict=True)
def test_40():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
    var_2 = "Invalid unit price."
    assert var_2 == "Invalid unit price."
    var_3 = var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_4, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_4.accounts).__module__}.{type(var_4.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_4.awarded_transactions == set()
    var_1.redeem_points(
        email=-1298,
        requested_points=var_3,
        basket_value=[5, 3, True],
        checkout_successful=b"\x95\xc6*n1[\x1d\x10\xd2",
    )


def test_41():
    var_0 = list
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    with pytest.raises(TypeError):
        loyalty_.LoyaltyAccounts(accounts=var_0)


def test_42():
    with pytest.raises(TypeError):
        loyalty_.LoyaltyAccounts(accounts=set())


def test_43():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
    var_2 = "Invalid unit price."
    assert var_2 == "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = -669
    assert var_4 == -669
    var_5 = False
    assert var_5 is False
    var_1.redeem_points(
        email=var_2, requested_points=var_4, basket_value=1.2, checkout_successful=var_5
    )
    with pytest.raises(TypeError):
        loyalty_.LoyaltyAccounts(accounts="\nqB'/RZN:.t2[")


def test_44():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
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
    var_5 = tuple
    with pytest.raises(TypeError):
        loyalty_.LoyaltyAccounts(accounts=var_5)


@pytest.mark.xfail(strict=True)
def test_45():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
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
    assert var_5.awarded_transactions == set()
    assert isinstance(var_6, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_6.accounts).__module__}.{type(var_6.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_6.awarded_transactions == set()
    var_7 = "Invalid unit price."
    assert var_7 == "Invalid unit price."
    var_6.award_points(email=var_7, transaction=(-933, -2119))
    var_9 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_9).__module__}.{type(var_9).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_9.customers == {}
    var_10 = loyalty_.LoyaltyAccounts(accounts=var_9)
    assert var_9.awarded_transactions == set()
    assert isinstance(var_10, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_10.accounts).__module__}.{type(var_10.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_10.awarded_transactions == set()
    var_11 = "Invalid unit price."
    assert var_11 == "Invalid unit price."
    var_10.award_points(email=var_11, transaction=(-933, -2119))
    var_13 = -669
    assert var_13 == -669
    var_14 = False
    assert var_14 is False
    var_10.redeem_points(
        email=var_11,
        requested_points=var_13,
        basket_value=1.2,
        checkout_successful=var_14,
    )
    var_4.award_points(email=var_4, transaction=-481)


def test_46():
    with pytest.raises(TypeError):
        loyalty_.LoyaltyAccounts(accounts=b"1b\xc8\xc6\xc7}\x1c\xe1\x0f\x9c\xb3w")


def test_47():
    with pytest.raises(TypeError):
        loyalty_.LoyaltyAccounts(accounts=(-1685,))


@pytest.mark.xfail(strict=True)
def test_48():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
    var_2 = "Invalid unit price."
    assert var_2 == "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = -669
    assert var_4 == -669
    var_5 = False
    assert var_5 is False
    var_1.redeem_points(
        email=var_2, requested_points=var_4, basket_value=1.2, checkout_successful=var_5
    )
    var_7 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_7).__module__}.{type(var_7).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_7.customers == {}
    var_8 = loyalty_.LoyaltyAccounts(accounts=var_7)
    assert var_7.awarded_transactions == set()
    assert isinstance(var_8, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_8.accounts).__module__}.{type(var_8.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.awarded_transactions == set()
    var_9 = "Invalid unit price."
    assert var_9 == "Invalid unit price."
    var_8.award_points(email=var_9, transaction=(-933, -2119))
    var_11 = loyalty_.LoyaltyAccounts(accounts=var_7)
    assert isinstance(var_11, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_11.accounts).__module__}.{type(var_11.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_11.awarded_transactions == set()
    var_12 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_12).__module__}.{type(var_12).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_12.customers == {}
    var_13 = loyalty_.LoyaltyAccounts(accounts=var_12)
    assert var_12.awarded_transactions == set()
    assert isinstance(var_13, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_13.accounts).__module__}.{type(var_13.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_13.awarded_transactions == set()
    var_14 = "Invalid unit price."
    assert var_14 == "Invalid unit price."
    var_13.award_points(email=var_14, transaction=(-933, -2119))
    var_16 = abs
    var_8.redeem_points(
        email=var_16,
        requested_points=var_4,
        basket_value=None,
        checkout_successful=var_5,
    )


def test_49():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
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
    assert var_4.awarded_transactions == set()
    assert isinstance(var_5, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_5.accounts).__module__}.{type(var_5.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_5.awarded_transactions == set()
    var_6 = "Invalid unit price."
    assert var_6 == "Invalid unit price."
    var_5.award_points(email=var_6, transaction=(-933, -2119))
    var_8 = -669
    assert var_8 == -669
    var_9 = False
    assert var_9 is False
    var_5.redeem_points(
        email=var_6, requested_points=var_8, basket_value=1.2, checkout_successful=var_9
    )
    var_11 = ""
    assert var_11 == ""
    var_12 = var_0.login_customer(email=var_6, password=var_2)
    var_1.award_points(email=var_11, transaction=var_12)


@pytest.mark.xfail(strict=True)
def test_50():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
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
    assert var_4.awarded_transactions == set()
    assert isinstance(var_5, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_5.accounts).__module__}.{type(var_5.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_5.awarded_transactions == set()
    var_6 = "Invalid unit price."
    assert var_6 == "Invalid unit price."
    var_5.award_points(email=var_6, transaction=(-933, -2119))
    var_8 = -669
    assert var_8 == -669
    var_9 = False
    assert var_9 is False
    var_5.redeem_points(
        email=var_6, requested_points=var_8, basket_value=1.2, checkout_successful=var_9
    )
    var_11 = float
    var_1.redeem_points(
        email=var_11,
        requested_points=var_9,
        basket_value=var_11,
        checkout_successful=[],
    )


def test_51():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
    var_2 = "Invalid unit price."
    assert var_2 == "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = -669
    assert var_4 == -669
    var_5 = False
    assert var_5 is False
    var_1.redeem_points(
        email=var_2, requested_points=var_4, basket_value=1.2, checkout_successful=var_5
    )
    var_7 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_7).__module__}.{type(var_7).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_7.customers == {}
    var_8 = loyalty_.LoyaltyAccounts(accounts=var_7)
    assert var_7.awarded_transactions == set()
    assert isinstance(var_8, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_8.accounts).__module__}.{type(var_8.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.awarded_transactions == set()
    var_9 = "Invalid unit price."
    assert var_9 == "Invalid unit price."
    var_10 = var_8.award_points(email=var_9, transaction=(-933, -2119))
    var_11 = loyalty_.LoyaltyAccounts(accounts=var_7)
    assert isinstance(var_11, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_11.accounts).__module__}.{type(var_11.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_11.awarded_transactions == set()
    var_12 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_12).__module__}.{type(var_12).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_12.customers == {}
    var_13 = loyalty_.LoyaltyAccounts(accounts=var_12)
    assert var_12.awarded_transactions == set()
    assert isinstance(var_13, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_13.accounts).__module__}.{type(var_13.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_13.awarded_transactions == set()
    var_14 = "Invalid unit price."
    assert var_14 == "Invalid unit price."
    var_13.award_points(email=var_14, transaction=(-933, -2119))
    with pytest.raises(TypeError):
        loyalty_.LoyaltyAccounts(accounts=var_10)


def test_52():
    with pytest.raises(TypeError):
        loyalty_.LoyaltyAccounts(accounts=4)


@pytest.mark.xfail(strict=True)
def test_53():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
    var_2 = "Invalid unit price."
    assert var_2 == "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = -669
    assert var_4 == -669
    var_5 = False
    assert var_5 is False
    var_1.redeem_points(
        email=var_2, requested_points=var_4, basket_value=1.2, checkout_successful=var_5
    )
    var_7 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_7).__module__}.{type(var_7).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_7.customers == {}
    var_8 = loyalty_.LoyaltyAccounts(accounts=var_7)
    assert var_7.awarded_transactions == set()
    assert isinstance(var_8, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_8.accounts).__module__}.{type(var_8.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.awarded_transactions == set()
    var_9 = "Invalid unit price."
    assert var_9 == "Invalid unit price."
    var_8.award_points(email=var_9, transaction=(-933, -2119))
    var_11 = loyalty_.LoyaltyAccounts(accounts=var_7)
    assert isinstance(var_11, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_11.accounts).__module__}.{type(var_11.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_11.awarded_transactions == set()
    var_12 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_12).__module__}.{type(var_12).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_12.customers == {}
    var_13 = loyalty_.LoyaltyAccounts(accounts=var_12)
    assert var_12.awarded_transactions == set()
    assert isinstance(var_13, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_13.accounts).__module__}.{type(var_13.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_13.awarded_transactions == set()
    var_14 = "Invalid unit price."
    assert var_14 == "Invalid unit price."
    var_13.award_points(email=var_14, transaction=(-933, -2119))
    var_16 = int
    var_13.redeem_points(
        email={-1736.91, 2},
        requested_points=var_16,
        basket_value=None,
        checkout_successful=None,
    )


@pytest.mark.xfail(strict=True)
def test_54():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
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
    assert var_4.awarded_transactions == set()
    assert isinstance(var_5, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_5.accounts).__module__}.{type(var_5.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_5.awarded_transactions == set()
    var_6 = "Invalid unit price."
    assert var_6 == "Invalid unit price."
    var_5.award_points(email=var_6, transaction=(-933, -2119))
    var_8 = -669
    assert var_8 == -669
    var_9 = False
    assert var_9 is False
    var_10 = var_5.redeem_points(
        email=var_6, requested_points=var_8, basket_value=1.2, checkout_successful=var_9
    )
    var_1.redeem_points(
        email=None,
        requested_points=var_2,
        basket_value=var_10,
        checkout_successful=var_9,
    )


@pytest.mark.xfail(strict=True)
def test_55():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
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
    assert var_5.awarded_transactions == set()
    assert isinstance(var_6, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_6.accounts).__module__}.{type(var_6.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_6.awarded_transactions == set()
    var_7 = "Invalid unit price."
    assert var_7 == "Invalid unit price."
    var_6.award_points(email=var_7, transaction=(-933, -2119))
    var_9 = -669
    assert var_9 == -669
    var_10 = False
    assert var_10 is False
    var_6.redeem_points(
        email=var_7,
        requested_points=var_9,
        basket_value=1.2,
        checkout_successful=var_10,
    )
    var_12 = "Hy556k"
    assert var_12 == "Hy556k"
    var_13 = '91W"}U6Q"WUfaauc\r'
    assert var_13 == '91W"}U6Q"WUfaauc\r'
    var_14 = list
    var_15 = "5nv!sgzJETd*"
    assert var_15 == "5nv!sgzJETd*"
    var_5.update_customer(
        email=[],
        current_password=var_13,
        new_name=var_14,
        new_email=var_15,
        new_phone="yt2f;|cm",
        new_password=var_7,
        confirm_password=True,
    )


def test_56():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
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
    assert var_4.awarded_transactions == set()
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
    var_9 = object
    with pytest.raises(TypeError):
        loyalty_.LoyaltyAccounts(accounts=var_9)


def test_57():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
    var_2 = "Invalid unit price."
    assert var_2 == "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = -669
    assert var_4 == -669
    var_5 = False
    assert var_5 is False
    var_1.redeem_points(
        email=var_2, requested_points=var_4, basket_value=1.2, checkout_successful=var_5
    )
    var_7 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_7).__module__}.{type(var_7).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_7.customers == {}
    var_8 = loyalty_.LoyaltyAccounts(accounts=var_7)
    assert var_7.awarded_transactions == set()
    assert isinstance(var_8, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_8.accounts).__module__}.{type(var_8.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.awarded_transactions == set()
    var_9 = "Invalid unit price."
    assert var_9 == "Invalid unit price."
    var_8.award_points(email=var_9, transaction=(-933, -2119))
    var_11 = loyalty_.LoyaltyAccounts(accounts=var_7)
    assert isinstance(var_11, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_11.accounts).__module__}.{type(var_11.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_11.awarded_transactions == set()
    with pytest.raises(TypeError):
        loyalty_.LoyaltyAccounts(accounts=False)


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
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
    var_2 = "Invalid unit price."
    assert var_2 == "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = (
        "email.'..Unsupported promotion type: .Both new password fields are required"
    )
    assert (
        var_4
        == "email.'..Unsupported promotion type: .Both new password fields are required"
    )
    var_5 = "refunded"
    assert var_5 == "refunded"
    var_6 = var_0.login_customer(email=var_4, password=var_5)
    var_1.award_points(email=var_1, transaction=var_6)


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
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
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
    assert var_5.awarded_transactions == set()
    assert isinstance(var_6, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_6.accounts).__module__}.{type(var_6.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_6.awarded_transactions == set()
    var_7 = "Invalid unit price."
    assert var_7 == "Invalid unit price."
    var_6.award_points(email=var_7, transaction=(-933, -2119))
    var_9 = abs
    var_4.redeem_points(
        email=var_0, requested_points=var_5, basket_value=var_9, checkout_successful=[]
    )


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
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
    var_2 = "Invalid unit price."
    assert var_2 == "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = -669
    assert var_4 == -669
    var_5 = False
    assert var_5 is False
    var_1.redeem_points(
        email=var_2, requested_points=var_4, basket_value=1.2, checkout_successful=var_5
    )
    var_7 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_7).__module__}.{type(var_7).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_7.customers == {}
    var_8 = loyalty_.LoyaltyAccounts(accounts=var_7)
    assert var_7.awarded_transactions == set()
    assert isinstance(var_8, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_8.accounts).__module__}.{type(var_8.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.awarded_transactions == set()
    var_9 = "Invalid unit price."
    assert var_9 == "Invalid unit price."
    var_8.award_points(email=var_9, transaction=(-933, -2119))
    var_11 = loyalty_.LoyaltyAccounts(accounts=var_7)
    assert isinstance(var_11, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_11.accounts).__module__}.{type(var_11.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_11.awarded_transactions == set()
    var_12 = -2503.78
    assert var_12 == pytest.approx(-2503.78, abs=0.01, rel=0.01)
    var_8.redeem_points(
        email=var_1,
        requested_points="Gu",
        basket_value=var_12,
        checkout_successful=var_5,
    )


def test_61():
    with pytest.raises(TypeError):
        loyalty_.LoyaltyAccounts(accounts=None)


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
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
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
    assert var_5.awarded_transactions == set()
    assert isinstance(var_6, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_6.accounts).__module__}.{type(var_6.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_6.awarded_transactions == set()
    var_7 = "Invalid unit price."
    assert var_7 == "Invalid unit price."
    var_6.award_points(email=var_7, transaction=(-933, -2119))
    var_9 = -669
    assert var_9 == -669
    var_10 = False
    assert var_10 is False
    var_6.redeem_points(
        email=var_7,
        requested_points=var_9,
        basket_value=1.2,
        checkout_successful=var_10,
    )
    var_12 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_12).__module__}.{type(var_12).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_12.customers == {}
    var_13 = loyalty_.LoyaltyAccounts(accounts=var_12)
    assert var_12.awarded_transactions == set()
    assert isinstance(var_13, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_13.accounts).__module__}.{type(var_13.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_13.awarded_transactions == set()
    var_14 = "Invalid unit price."
    assert var_14 == "Invalid unit price."
    var_13.award_points(email=var_14, transaction=(-933, -2119))
    var_13.redeem_points(
        email=var_1,
        requested_points=var_12,
        basket_value=var_1,
        checkout_successful=var_10,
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
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
    var_2 = "Invalid unit price."
    assert var_2 == "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = -669
    assert var_4 == -669
    var_5 = False
    assert var_5 is False
    var_1.redeem_points(
        email=var_2, requested_points=var_4, basket_value=1.2, checkout_successful=var_5
    )
    var_7 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_7).__module__}.{type(var_7).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_7.customers == {}
    var_8 = loyalty_.LoyaltyAccounts(accounts=var_7)
    assert var_7.awarded_transactions == set()
    assert isinstance(var_8, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_8.accounts).__module__}.{type(var_8.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.awarded_transactions == set()
    var_9 = "Invalid unit price."
    assert var_9 == "Invalid unit price."
    var_8.award_points(email=var_9, transaction=(-933, -2119))
    var_11 = -2081.32
    assert var_11 == pytest.approx(-2081.32, abs=0.01, rel=0.01)
    var_12 = True
    assert var_12 is True
    var_8.redeem_points(
        email=complex(-5.0, -276.76),
        requested_points=var_5,
        basket_value=var_11,
        checkout_successful=var_12,
    )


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
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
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
    assert var_5.awarded_transactions == set()
    assert isinstance(var_6, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_6.accounts).__module__}.{type(var_6.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_6.awarded_transactions == set()
    var_7 = "Invalid unit price."
    assert var_7 == "Invalid unit price."
    var_6.award_points(email=var_7, transaction=(-933, -2119))
    var_9 = -669
    assert var_9 == -669
    var_10 = False
    assert var_10 is False
    var_6.redeem_points(
        email=var_7,
        requested_points=var_9,
        basket_value=1.2,
        checkout_successful=var_10,
    )
    var_12 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_12).__module__}.{type(var_12).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_12.customers == {}
    var_13 = loyalty_.LoyaltyAccounts(accounts=var_12)
    assert var_12.awarded_transactions == set()
    assert isinstance(var_13, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_13.accounts).__module__}.{type(var_13.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_13.awarded_transactions == set()
    var_14 = "Invalid unit price."
    assert var_14 == "Invalid unit price."
    var_13.award_points(email=var_14, transaction=(-933, -2119))
    var_6.award_points(email=var_12, transaction=())


def test_65():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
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
    assert var_5.awarded_transactions == set()
    assert isinstance(var_6, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_6.accounts).__module__}.{type(var_6.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_6.awarded_transactions == set()
    var_7 = "Invalid unit price."
    assert var_7 == "Invalid unit price."
    var_6.award_points(email=var_7, transaction=(-933, -2119))
    var_9 = lambda *args, **kwargs: True
    with pytest.raises(TypeError):
        loyalty_.LoyaltyAccounts(accounts=var_9)


def test_66():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
    var_2 = "Invalid unit price."
    assert var_2 == "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = -669
    assert var_4 == -669
    var_5 = False
    assert var_5 is False
    var_1.redeem_points(
        email=var_2, requested_points=var_4, basket_value=1.2, checkout_successful=var_5
    )
    var_7 = int
    with pytest.raises(TypeError):
        loyalty_.LoyaltyAccounts(accounts=var_7)


def test_67():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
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
    assert var_4.awarded_transactions == set()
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
    var_9 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_9).__module__}.{type(var_9).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_9.customers == {}
    var_10 = loyalty_.LoyaltyAccounts(accounts=var_9)
    assert var_9.awarded_transactions == set()
    assert isinstance(var_10, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_10.accounts).__module__}.{type(var_10.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_10.awarded_transactions == set()
    var_11 = "Invalid unit price."
    assert var_11 == "Invalid unit price."
    var_10.award_points(email=var_11, transaction=(-933, -2119))
    var_13 = -669
    assert var_13 == -669
    var_14 = False
    assert var_14 is False
    var_10.redeem_points(
        email=var_11,
        requested_points=var_13,
        basket_value=1.2,
        checkout_successful=var_14,
    )
    var_16 = "~"
    assert var_16 == "~"
    var_5.award_points(email=var_16, transaction=[3, "x%Wj\nV)j"])


def test_68():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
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
    assert var_4.awarded_transactions == set()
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
    var_9 = "dS"
    assert var_9 == "dS"
    var_5.award_points(email=var_9, transaction=var_8)
    var_11 = "J9Q6U"
    assert var_11 == "J9Q6U"
    var_12 = 1253.2
    assert var_12 == pytest.approx(1253.2, abs=0.01, rel=0.01)
    var_13 = False
    assert var_13 is False
    var_5.redeem_points(
        email=var_11,
        requested_points=(1.2, "Invalid product name."),
        basket_value=var_12,
        checkout_successful=var_13,
    )


def test_69():
    with pytest.raises(TypeError):
        loyalty_.LoyaltyAccounts(accounts=None)


def test_70():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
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
    assert var_5.awarded_transactions == set()
    assert isinstance(var_6, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_6.accounts).__module__}.{type(var_6.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_6.awarded_transactions == set()
    var_7 = "Invalid unit price."
    assert var_7 == "Invalid unit price."
    var_6.award_points(email=var_7, transaction=(-933, -2119))
    var_9 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_9).__module__}.{type(var_9).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_9.customers == {}
    var_10 = loyalty_.LoyaltyAccounts(accounts=var_9)
    assert var_9.awarded_transactions == set()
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
    var_14 = "dS"
    assert var_14 == "dS"
    var_10.award_points(email=var_14, transaction=var_13)
    var_16 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_16).__module__}.{type(var_16).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_16.customers == {}
    var_17 = loyalty_.LoyaltyAccounts(accounts=var_16)
    assert var_16.awarded_transactions == set()
    assert isinstance(var_17, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_17.accounts).__module__}.{type(var_17.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_17.awarded_transactions == set()
    var_18 = "Invalid unit price."
    assert var_18 == "Invalid unit price."
    var_17.award_points(email=var_18, transaction=(-933, -2119))
    var_20 = -669
    assert var_20 == -669
    var_21 = False
    assert var_21 is False
    var_22 = var_17.redeem_points(
        email=var_18,
        requested_points=var_20,
        basket_value=1.2,
        checkout_successful=var_21,
    )
    with pytest.raises(TypeError):
        loyalty_.LoyaltyAccounts(accounts=var_22)


def test_71():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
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
    assert var_5.awarded_transactions == set()
    assert isinstance(var_6, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_6.accounts).__module__}.{type(var_6.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_6.awarded_transactions == set()
    var_7 = "Invalid unit price."
    assert var_7 == "Invalid unit price."
    var_6.award_points(email=var_7, transaction=(-933, -2119))
    var_9 = -669
    assert var_9 == -669
    var_10 = False
    assert var_10 is False
    var_6.redeem_points(
        email=var_7,
        requested_points=var_9,
        basket_value=1.2,
        checkout_successful=var_10,
    )
    with pytest.raises(TypeError):
        loyalty_.LoyaltyAccounts(accounts=[])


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
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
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
    var_5 = "dS"
    assert var_5 == "dS"
    var_6 = var_1.award_points(email=var_5, transaction=var_4)
    var_7 = "purchase_count"
    assert var_7 == "purchase_count"
    var_8 = " has already been refunded"
    assert var_8 == " has already been refunded"
    var_9 = tuple
    var_0.register_customer(
        name=var_6, email=var_8, phone=var_9, password=var_8, confirm_password=var_5
    )


def test_73():
    var_0 = lambda *args, **kwargs: 365
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    with pytest.raises(TypeError):
        loyalty_.LoyaltyAccounts(accounts=var_0)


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
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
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
    assert var_4.awarded_transactions == set()
    assert isinstance(var_5, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_5.accounts).__module__}.{type(var_5.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_5.awarded_transactions == set()
    var_6 = "Invalid unit price."
    assert var_6 == "Invalid unit price."
    var_5.award_points(email=var_6, transaction=(-933, -2119))
    var_8 = -669
    assert var_8 == -669
    var_9 = False
    assert var_9 is False
    var_5.redeem_points(
        email=var_6, requested_points=var_8, basket_value=1.2, checkout_successful=var_9
    )
    var_11 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_11).__module__}.{type(var_11).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_11.customers == {}
    var_12 = loyalty_.LoyaltyAccounts(accounts=var_11)
    assert var_11.awarded_transactions == set()
    assert isinstance(var_12, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_12.accounts).__module__}.{type(var_12.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_12.awarded_transactions == set()
    var_13 = "Invalid unit price."
    assert var_13 == "Invalid unit price."
    var_12.award_points(email=var_13, transaction=(-933, -2119))
    var_15 = loyalty_.LoyaltyAccounts(accounts=var_11)
    assert isinstance(var_15, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_15.accounts).__module__}.{type(var_15.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_15.awarded_transactions == set()
    var_16 = "dS"
    assert var_16 == "dS"
    var_12.award_points(email=var_16, transaction=var_15)
    var_18 = "*)9\x0c$"
    assert var_18 == "*)9\x0c$"
    var_11.register_customer(
        name=var_15,
        email=var_16,
        phone=var_18,
        password=var_5,
        confirm_password=(-3922.31, "b?.PGt#W5Z<d"),
    )


@pytest.mark.xfail(strict=True)
def test_75():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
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
    var_5 = "dS"
    assert var_5 == "dS"
    var_1.award_points(email=var_5, transaction=var_4)
    var_7 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_7).__module__}.{type(var_7).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_7.customers == {}
    var_8 = loyalty_.LoyaltyAccounts(accounts=var_7)
    assert var_7.awarded_transactions == set()
    assert isinstance(var_8, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_8.accounts).__module__}.{type(var_8.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.awarded_transactions == set()
    var_9 = "Invalid unit price."
    assert var_9 == "Invalid unit price."
    var_8.award_points(email=var_9, transaction=(-933, -2119))
    var_11 = loyalty_.LoyaltyAccounts(accounts=var_7)
    assert isinstance(var_11, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_11.accounts).__module__}.{type(var_11.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_11.awarded_transactions == set()
    var_12 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_12).__module__}.{type(var_12).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_12.customers == {}
    var_13 = loyalty_.LoyaltyAccounts(accounts=var_12)
    assert var_12.awarded_transactions == set()
    assert isinstance(var_13, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_13.accounts).__module__}.{type(var_13.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_13.awarded_transactions == set()
    var_14 = "Invalid unit price."
    assert var_14 == "Invalid unit price."
    var_13.award_points(email=var_14, transaction=(-933, -2119))
    var_16 = -669
    assert var_16 == -669
    var_17 = False
    assert var_17 is False
    var_13.redeem_points(
        email=var_14,
        requested_points=var_16,
        basket_value=1.2,
        checkout_successful=var_17,
    )
    var_19 = lambda *args, **kwargs: [-2401.5, 1325, -1330]
    var_20 = 1632.5
    assert var_20 == pytest.approx(1632.5, abs=0.01, rel=0.01)
    var_4.redeem_points(
        email={
            "FIXED_BUNDLE": False,
            "Multibuy promotion configuration and management module.\n\nUser Story: BPP-05 (#25)\nModule: Multibuy Promotion Configuration and Management\n": 3,
        },
        requested_points=var_19,
        basket_value=var_20,
        checkout_successful=var_17,
    )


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
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
    var_2 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_2).__module__}.{type(var_2).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_2.customers == {}
    var_3 = loyalty_.LoyaltyAccounts(accounts=var_2)
    assert var_2.awarded_transactions == set()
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
    assert var_7.awarded_transactions == set()
    assert isinstance(var_8, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_8.accounts).__module__}.{type(var_8.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.awarded_transactions == set()
    var_9 = "Invalid unit price."
    assert var_9 == "Invalid unit price."
    var_8.award_points(email=var_9, transaction=(-933, -2119))
    var_11 = -669
    assert var_11 == -669
    var_12 = False
    assert var_12 is False
    var_8.redeem_points(
        email=var_9,
        requested_points=var_11,
        basket_value=1.2,
        checkout_successful=var_12,
    )
    var_14 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_14).__module__}.{type(var_14).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_14.customers == {}
    var_15 = loyalty_.LoyaltyAccounts(accounts=var_14)
    assert var_14.awarded_transactions == set()
    assert isinstance(var_15, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_15.accounts).__module__}.{type(var_15.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_15.awarded_transactions == set()
    var_16 = "Invalid unit price."
    assert var_16 == "Invalid unit price."
    var_15.award_points(email=var_16, transaction=(-933, -2119))
    var_18 = loyalty_.LoyaltyAccounts(accounts=var_14)
    assert isinstance(var_18, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_18.accounts).__module__}.{type(var_18.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_18.awarded_transactions == set()
    var_19 = "dS"
    assert var_19 == "dS"
    var_15.award_points(email=var_19, transaction=var_18)
    var_21 = bool
    var_15.award_points(
        email=[
            -198,
            "51M'0ge",
            "Basket management and product scanning functionality.\n\nUser Story: BPP-01\nModule: Basket Management and Product Scanning\n [A-Za-z0-9][A-Za-z0-9_-]* Barcodes must be a list or tuple.",
        ],
        transaction=var_21,
    )


@pytest.mark.xfail(strict=True)
def test_77():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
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
    var_5 = "dS"
    assert var_5 == "dS"
    var_1.award_points(email=var_5, transaction=var_4)
    var_7 = "wd"
    assert var_7 == "wd"
    var_8 = -1269
    assert var_8 == -1269
    var_4.redeem_points(
        email=set(), requested_points=var_8, basket_value=var_5, checkout_successful={}
    )


def test_78():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
    var_2 = "Account locked after 3 failed attempts  must be greater than zero. Invalid membership tier"
    assert (
        var_2
        == "Account locked after 3 failed attempts  must be greater than zero. Invalid membership tier"
    )
    var_1.award_points(email=var_2, transaction=True)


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
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
    var_2 = 4154.22
    assert var_2 == pytest.approx(4154.22, abs=0.01, rel=0.01)
    var_1.redeem_points(
        email={"Invalid expiry requirement": True},
        requested_points=var_1,
        basket_value=var_2,
        checkout_successful=(),
    )


@pytest.mark.xfail(strict=True)
def test_80():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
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
    var_5 = "dS"
    assert var_5 == "dS"
    var_1.award_points(email=var_5, transaction=var_4)
    var_7 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_7).__module__}.{type(var_7).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_7.customers == {}
    var_8 = loyalty_.LoyaltyAccounts(accounts=var_7)
    assert var_7.awarded_transactions == set()
    assert isinstance(var_8, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_8.accounts).__module__}.{type(var_8.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.awarded_transactions == set()
    var_9 = "Invalid unit price."
    assert var_9 == "Invalid unit price."
    var_8.award_points(email=var_9, transaction=(-933, -2119))
    var_11 = -669
    assert var_11 == -669
    var_12 = False
    assert var_12 is False
    var_8.redeem_points(
        email=var_9,
        requested_points=var_11,
        basket_value=1.2,
        checkout_successful=var_12,
    )
    var_14 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_14).__module__}.{type(var_14).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_14.customers == {}
    var_15 = loyalty_.LoyaltyAccounts(accounts=var_14)
    assert var_14.awarded_transactions == set()
    assert isinstance(var_15, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_15.accounts).__module__}.{type(var_15.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_15.awarded_transactions == set()
    var_16 = '-Tj>_<"[,r/U4v!:E*~'
    assert var_16 == '-Tj>_<"[,r/U4v!:E*~'
    var_17 = var_14.login_customer(email='^H"^okL*J', password=var_16)
    var_15.award_points(email=var_16, transaction=var_17)
    var_1.redeem_points(
        email=var_8,
        requested_points=var_12,
        basket_value=True,
        checkout_successful=var_12,
    )


def test_81():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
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
    assert var_4.awarded_transactions == set()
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
    assert var_6.awarded_transactions == set()
    assert isinstance(var_7, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_7.accounts).__module__}.{type(var_7.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_7.awarded_transactions == set()
    var_8 = "Invalid unit price."
    assert var_8 == "Invalid unit price."
    var_7.award_points(email=var_8, transaction=(-933, -2119))
    var_10 = loyalty_.LoyaltyAccounts(accounts=var_6)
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
    assert var_11.awarded_transactions == set()
    assert isinstance(var_12, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_12.accounts).__module__}.{type(var_12.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_12.awarded_transactions == set()
    var_13 = "Invalid unit price."
    assert var_13 == "Invalid unit price."
    var_12.award_points(email=var_13, transaction=(-933, -2119))
    var_15 = loyalty_.LoyaltyAccounts(accounts=var_11)
    assert isinstance(var_15, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_15.accounts).__module__}.{type(var_15.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_15.awarded_transactions == set()
    var_16 = "dS"
    assert var_16 == "dS"
    var_12.award_points(email=var_16, transaction=var_15)
    with pytest.raises(TypeError):
        loyalty_.LoyaltyAccounts(accounts=var_7)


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
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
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
    var_5 = "dS"
    assert var_5 == "dS"
    var_1.award_points(email=var_5, transaction=var_4)
    var_7 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_7).__module__}.{type(var_7).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_7.customers == {}
    var_8 = loyalty_.LoyaltyAccounts(accounts=var_7)
    assert var_7.awarded_transactions == set()
    assert isinstance(var_8, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_8.accounts).__module__}.{type(var_8.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.awarded_transactions == set()
    var_9 = "Invalid unit price."
    assert var_9 == "Invalid unit price."
    var_8.award_points(email=var_9, transaction=(-933, -2119))
    var_11 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_11).__module__}.{type(var_11).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_11.customers == {}
    var_12 = loyalty_.LoyaltyAccounts(accounts=var_11)
    assert var_11.awarded_transactions == set()
    assert isinstance(var_12, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_12.accounts).__module__}.{type(var_12.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_12.awarded_transactions == set()
    var_13 = '-Tj>_<"[,r/U4v!:E*~'
    assert var_13 == '-Tj>_<"[,r/U4v!:E*~'
    var_14 = var_11.login_customer(email='^H"^okL*J', password=var_13)
    var_15 = var_12.award_points(email=var_13, transaction=var_14)
    var_16 = loyalty_.LoyaltyAccounts
    var_17 = 0
    assert var_17 == 0
    var_8.redeem_points(
        email=var_16,
        requested_points=var_17,
        basket_value=var_15,
        checkout_successful=complex(1171.725, -1528.23),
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
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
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
    assert var_4.awarded_transactions == set()
    assert isinstance(var_5, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_5.accounts).__module__}.{type(var_5.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_5.awarded_transactions == set()
    var_6 = 1633
    assert var_6 == 1633
    var_7 = -4222.1
    assert var_7 == pytest.approx(-4222.1, abs=0.01, rel=0.01)
    var_1.redeem_points(
        email=-156.11,
        requested_points=var_6,
        basket_value=var_7,
        checkout_successful=var_6,
    )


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
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
    var_2 = '-Tj>_<"[,r/U4v!:E*~'
    assert var_2 == '-Tj>_<"[,r/U4v!:E*~'
    var_3 = var_0.login_customer(email='^H"^okL*J', password=var_2)
    var_1.award_points(email=var_2, transaction=var_3)
    var_5 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_5).__module__}.{type(var_5).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_5.customers == {}
    var_6 = loyalty_.LoyaltyAccounts(accounts=var_5)
    assert var_5.awarded_transactions == set()
    assert isinstance(var_6, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_6.accounts).__module__}.{type(var_6.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_6.awarded_transactions == set()
    var_7 = set
    var_8 = 806.86
    assert var_8 == pytest.approx(806.86, abs=0.01, rel=0.01)
    var_9 = True
    assert var_9 is True
    var_1.redeem_points(
        email=-2858.02,
        requested_points=var_7,
        basket_value=var_8,
        checkout_successful=var_9,
    )


@pytest.mark.xfail(strict=True)
def test_85():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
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
    assert var_4.awarded_transactions == set()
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
    var_9 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_9).__module__}.{type(var_9).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_9.customers == {}
    var_10 = loyalty_.LoyaltyAccounts(accounts=var_9)
    assert var_9.awarded_transactions == set()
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
    assert var_11.awarded_transactions == set()
    assert isinstance(var_12, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_12.accounts).__module__}.{type(var_12.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_12.awarded_transactions == set()
    var_13 = "Invalid unit price."
    assert var_13 == "Invalid unit price."
    var_12.award_points(email=var_13, transaction=(-933, -2119))
    var_15 = -669
    assert var_15 == -669
    var_16 = False
    assert var_16 is False
    var_12.redeem_points(
        email=var_13,
        requested_points=var_15,
        basket_value=1.2,
        checkout_successful=var_16,
    )
    var_18 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_18).__module__}.{type(var_18).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_18.customers == {}
    var_19 = loyalty_.LoyaltyAccounts(accounts=var_18)
    assert var_18.awarded_transactions == set()
    assert isinstance(var_19, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_19.accounts).__module__}.{type(var_19.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_19.awarded_transactions == set()
    var_20 = '-Tj>_<"[,r/U4v!:E*~'
    assert var_20 == '-Tj>_<"[,r/U4v!:E*~'
    var_21 = var_18.login_customer(email='^H"^okL*J', password=var_20)
    var_19.award_points(email=var_20, transaction=var_21)
    var_23 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_23).__module__}.{type(var_23).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_23.customers == {}
    var_24 = loyalty_.LoyaltyAccounts(accounts=var_23)
    assert var_23.awarded_transactions == set()
    assert isinstance(var_24, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_24.accounts).__module__}.{type(var_24.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_24.awarded_transactions == set()
    var_25 = "Invalid unit price."
    assert var_25 == "Invalid unit price."
    var_24.award_points(email=var_25, transaction=(-933, -2119))
    var_27 = loyalty_.LoyaltyAccounts(accounts=var_23)
    assert isinstance(var_27, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_27.accounts).__module__}.{type(var_27.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_27.awarded_transactions == set()
    var_28 = "dS"
    assert var_28 == "dS"
    var_29 = var_24.award_points(email=var_28, transaction=var_27)
    var_12.award_points(email=var_29, transaction=var_27)


@pytest.mark.xfail(strict=True)
def test_86():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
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
    assert var_4.awarded_transactions == set()
    assert isinstance(var_5, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_5.accounts).__module__}.{type(var_5.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_5.awarded_transactions == set()
    var_6 = "Invalid unit price."
    assert var_6 == "Invalid unit price."
    var_5.award_points(email=var_6, transaction=(-933, -2119))
    var_8 = -669
    assert var_8 == -669
    var_9 = False
    assert var_9 is False
    var_5.redeem_points(
        email=var_6, requested_points=var_8, basket_value=1.2, checkout_successful=var_9
    )
    var_11 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_11).__module__}.{type(var_11).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_11.customers == {}
    var_12 = loyalty_.LoyaltyAccounts(accounts=var_11)
    assert var_11.awarded_transactions == set()
    assert isinstance(var_12, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_12.accounts).__module__}.{type(var_12.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_12.awarded_transactions == set()
    var_13 = '-Tj>_<"[,r/U4v!:E*~'
    assert var_13 == '-Tj>_<"[,r/U4v!:E*~'
    var_14 = var_11.login_customer(email='^H"^okL*J', password=var_13)
    var_12.award_points(email=var_13, transaction=var_14)
    var_16 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_16).__module__}.{type(var_16).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_16.customers == {}
    var_17 = loyalty_.LoyaltyAccounts(accounts=var_16)
    assert var_16.awarded_transactions == set()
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
    var_21 = "dS"
    assert var_21 == "dS"
    var_17.award_points(email=var_21, transaction=var_20)
    var_23 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_23).__module__}.{type(var_23).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_23.customers == {}
    var_24 = loyalty_.LoyaltyAccounts(accounts=var_23)
    assert var_23.awarded_transactions == set()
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
    assert var_25.awarded_transactions == set()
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
    var_30 = "7\tV(i*g?q.lb,YAyw"
    assert var_30 == "7\tV(i*g?q.lb,YAyw"
    var_31 = float
    var_32 = "Expiry date cannot be earlier than start date..A CustomerAccounts object is required"
    assert (
        var_32
        == "Expiry date cannot be earlier than start date..A CustomerAccounts object is required"
    )
    var_0.register_customer(
        name=var_30, email=var_6, phone=var_31, password=var_32, confirm_password=var_27
    )


def test_87():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
    var_2 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_2).__module__}.{type(var_2).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_2.customers == {}
    var_3 = loyalty_.LoyaltyAccounts(accounts=var_2)
    assert var_2.awarded_transactions == set()
    assert isinstance(var_3, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_3.accounts).__module__}.{type(var_3.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_3.awarded_transactions == set()
    var_4 = "Invalid unit price."
    assert var_4 == "Invalid unit price."
    var_3.award_points(email=var_4, transaction=(-933, -2119))
    with pytest.raises(TypeError):
        loyalty_.LoyaltyAccounts(accounts=var_3)


@pytest.mark.xfail(strict=True)
def test_88():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
    var_2 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_2).__module__}.{type(var_2).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_2.customers == {}
    var_3 = loyalty_.LoyaltyAccounts(accounts=var_2)
    assert var_2.awarded_transactions == set()
    assert isinstance(var_3, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_3.accounts).__module__}.{type(var_3.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_3.awarded_transactions == set()
    var_4 = '-Tj>_<"[,r/U4v!:E*~'
    assert var_4 == '-Tj>_<"[,r/U4v!:E*~'
    var_5 = var_2.login_customer(email='^H"^okL*J', password=var_4)
    var_3.award_points(email=var_4, transaction=var_5)
    var_7 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_7).__module__}.{type(var_7).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_7.customers == {}
    var_8 = loyalty_.LoyaltyAccounts(accounts=var_7)
    assert var_7.awarded_transactions == set()
    assert isinstance(var_8, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_8.accounts).__module__}.{type(var_8.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.awarded_transactions == set()
    var_9 = "Invalid unit price."
    assert var_9 == "Invalid unit price."
    var_8.award_points(email=var_9, transaction=(-933, -2119))
    var_1.award_points(email=[True, 10000000, -1816], transaction=())


@pytest.mark.xfail(strict=True)
def test_89():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
    var_2 = 2427.15
    assert var_2 == pytest.approx(2427.15, abs=0.01, rel=0.01)
    var_1.redeem_points(
        email=None,
        requested_points=var_1,
        basket_value=var_2,
        checkout_successful=var_1,
    )


@pytest.mark.xfail(strict=True)
def test_90():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
    var_2 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_2).__module__}.{type(var_2).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_2.customers == {}
    var_3 = loyalty_.LoyaltyAccounts(accounts=var_2)
    assert var_2.awarded_transactions == set()
    assert isinstance(var_3, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_3.accounts).__module__}.{type(var_3.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_3.awarded_transactions == set()
    var_4 = "Invalid unit price."
    assert var_4 == "Invalid unit price."
    var_3.award_points(email=var_4, transaction=(-933, -2119))
    var_6 = -669
    assert var_6 == -669
    var_7 = False
    assert var_7 is False
    var_3.redeem_points(
        email=var_4, requested_points=var_6, basket_value=1.2, checkout_successful=var_7
    )
    var_1.award_points(email=var_7, transaction=var_2)


@pytest.mark.xfail(strict=True)
def test_91():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
    var_2 = 5
    assert var_2 == 5
    var_3 = set
    var_1.redeem_points(
        email=var_0,
        requested_points=var_2,
        basket_value=var_3,
        checkout_successful=var_2,
    )


def test_92():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
    var_2 = "]0Rgi!'5#Es\\mWE\\Ut"
    assert var_2 == "]0Rgi!'5#Es\\mWE\\Ut"
    var_3 = -509
    assert var_3 == -509
    var_4 = 1.2
    assert var_4 == pytest.approx(1.2, abs=0.01, rel=0.01)
    var_5 = False
    assert var_5 is False
    var_1.redeem_points(
        email=var_2,
        requested_points=var_3,
        basket_value=var_4,
        checkout_successful=var_5,
    )
    var_7 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_7).__module__}.{type(var_7).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_7.customers == {}
    var_8 = loyalty_.LoyaltyAccounts(accounts=var_7)
    assert var_7.awarded_transactions == set()
    assert isinstance(var_8, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_8.accounts).__module__}.{type(var_8.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.awarded_transactions == set()
    var_9 = "o"
    assert var_9 == "o"
    var_10 = float
    var_8.redeem_points(
        email=var_9,
        requested_points="_!RE]\t``N",
        basket_value=var_10,
        checkout_successful="ZLs]b}a=b#2[-",
    )
    var_12 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_12).__module__}.{type(var_12).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_12.customers == {}
    var_13 = loyalty_.LoyaltyAccounts(accounts=var_12)
    assert var_12.awarded_transactions == set()
    assert isinstance(var_13, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_13.accounts).__module__}.{type(var_13.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_13.awarded_transactions == set()
    var_14 = "Invalid unit price."
    assert var_14 == "Invalid unit price."
    var_13.award_points(email=var_14, transaction=(-933, -2119))
    var_16 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_16).__module__}.{type(var_16).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_16.customers == {}
    var_17 = loyalty_.LoyaltyAccounts(accounts=var_16)
    assert var_16.awarded_transactions == set()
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
    with pytest.raises(TypeError):
        loyalty_.LoyaltyAccounts(accounts=set())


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
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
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
    var_5 = "dS"
    assert var_5 == "dS"
    var_1.award_points(email=var_5, transaction=var_4)
    var_7 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_7).__module__}.{type(var_7).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_7.customers == {}
    var_8 = loyalty_.LoyaltyAccounts(accounts=var_7)
    assert var_7.awarded_transactions == set()
    assert isinstance(var_8, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_8.accounts).__module__}.{type(var_8.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.awarded_transactions == set()
    var_9 = "Invalid unit price."
    assert var_9 == "Invalid unit price."
    var_8.award_points(email=var_9, transaction=(-933, -2119))
    var_11 = -669
    assert var_11 == -669
    var_12 = False
    assert var_12 is False
    var_8.redeem_points(
        email=var_9,
        requested_points=var_11,
        basket_value=1.2,
        checkout_successful=var_12,
    )
    var_14 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_14).__module__}.{type(var_14).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_14.customers == {}
    var_15 = loyalty_.LoyaltyAccounts(accounts=var_14)
    assert var_14.awarded_transactions == set()
    assert isinstance(var_15, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_15.accounts).__module__}.{type(var_15.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_15.awarded_transactions == set()
    var_16 = '-Tj>_<"[,r/U4v!:E*~'
    assert var_16 == '-Tj>_<"[,r/U4v!:E*~'
    var_17 = var_14.login_customer(email='^H"^okL*J', password=var_16)
    var_15.award_points(email=var_16, transaction=var_17)
    var_19 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_19).__module__}.{type(var_19).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_19.customers == {}
    var_20 = loyalty_.LoyaltyAccounts(accounts=var_19)
    assert var_19.awarded_transactions == set()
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
    assert var_23.awarded_transactions == set()
    assert isinstance(var_24, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_24.accounts).__module__}.{type(var_24.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_24.awarded_transactions == set()
    var_25 = "Invalid unit price."
    assert var_25 == "Invalid unit price."
    var_24.award_points(email=var_25, transaction=(-933, -2119))
    var_27 = loyalty_.LoyaltyAccounts(accounts=var_23)
    assert isinstance(var_27, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_27.accounts).__module__}.{type(var_27.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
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
    assert var_29.awarded_transactions == set()
    assert isinstance(var_30, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_30.accounts).__module__}.{type(var_30.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_30.awarded_transactions == set()
    var_31 = "]0Rgi!'5#Es\\mWE\\Ut"
    assert var_31 == "]0Rgi!'5#Es\\mWE\\Ut"
    var_32 = -509
    assert var_32 == -509
    var_33 = 1.2
    assert var_33 == pytest.approx(1.2, abs=0.01, rel=0.01)
    var_34 = False
    assert var_34 is False
    var_35 = var_30.redeem_points(
        email=var_31,
        requested_points=var_32,
        basket_value=var_33,
        checkout_successful=var_34,
    )
    var_36 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_36).__module__}.{type(var_36).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_36.customers == {}
    var_37 = loyalty_.LoyaltyAccounts(accounts=var_36)
    assert var_36.awarded_transactions == set()
    assert isinstance(var_37, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_37.accounts).__module__}.{type(var_37.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_37.awarded_transactions == set()
    var_38 = "Invalid unit price."
    assert var_38 == "Invalid unit price."
    var_37.award_points(email=var_38, transaction=(-933, -2119))
    var_40 = loyalty_.LoyaltyAccounts(accounts=var_36)
    assert isinstance(var_40, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_40.accounts).__module__}.{type(var_40.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_40.awarded_transactions == set()
    var_41 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_41).__module__}.{type(var_41).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_41.customers == {}
    var_42 = loyalty_.LoyaltyAccounts(accounts=var_41)
    assert var_41.awarded_transactions == set()
    assert isinstance(var_42, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_42.accounts).__module__}.{type(var_42.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_42.awarded_transactions == set()
    var_30.award_points(email=var_35, transaction=3170.58)


@pytest.mark.xfail(strict=True)
def test_94():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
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
    var_5 = "dS"
    assert var_5 == "dS"
    var_1.award_points(email=var_5, transaction=var_4)
    var_7 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_7).__module__}.{type(var_7).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_7.customers == {}
    var_8 = loyalty_.LoyaltyAccounts(accounts=var_7)
    assert var_7.awarded_transactions == set()
    assert isinstance(var_8, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_8.accounts).__module__}.{type(var_8.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.awarded_transactions == set()
    var_9 = "Invalid unit price."
    assert var_9 == "Invalid unit price."
    var_8.award_points(email=var_9, transaction=(-933, -2119))
    var_11 = loyalty_.LoyaltyAccounts(accounts=var_7)
    assert isinstance(var_11, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_11.accounts).__module__}.{type(var_11.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_11.awarded_transactions == set()
    var_12 = loyalty_.LoyaltyAccounts(accounts=var_7)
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
    assert var_13.awarded_transactions == set()
    assert isinstance(var_14, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_14.accounts).__module__}.{type(var_14.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_14.awarded_transactions == set()
    var_15 = "Invalid unit price."
    assert var_15 == "Invalid unit price."
    var_14.award_points(email=var_15, transaction=(-933, -2119))
    var_17 = loyalty_.LoyaltyAccounts(accounts=var_13)
    assert isinstance(var_17, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_17.accounts).__module__}.{type(var_17.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_17.awarded_transactions == set()
    var_18 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_18).__module__}.{type(var_18).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_18.customers == {}
    var_19 = loyalty_.LoyaltyAccounts(accounts=var_18)
    assert var_18.awarded_transactions == set()
    assert isinstance(var_19, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_19.accounts).__module__}.{type(var_19.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_19.awarded_transactions == set()
    var_20 = "]0Rgi!'5#Es\\mWE\\Ut"
    assert var_20 == "]0Rgi!'5#Es\\mWE\\Ut"
    var_21 = -509
    assert var_21 == -509
    var_22 = 1.2
    assert var_22 == pytest.approx(1.2, abs=0.01, rel=0.01)
    var_23 = False
    assert var_23 is False
    var_19.redeem_points(
        email=var_20,
        requested_points=var_21,
        basket_value=var_22,
        checkout_successful=var_23,
    )
    var_25 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_25).__module__}.{type(var_25).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_25.customers == {}
    var_26 = loyalty_.LoyaltyAccounts(accounts=var_25)
    assert var_25.awarded_transactions == set()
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
    assert var_29.awarded_transactions == set()
    assert isinstance(var_30, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_30.accounts).__module__}.{type(var_30.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_30.awarded_transactions == set()
    var_31 = list
    var_26.redeem_points(
        email=var_31,
        requested_points=var_13,
        basket_value=None,
        checkout_successful=var_31,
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
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
    var_2 = "o"
    assert var_2 == "o"
    var_3 = float
    var_1.redeem_points(
        email=var_2,
        requested_points="_!RE]\t``N",
        basket_value=var_3,
        checkout_successful="ZLs]b}a=b#2[-",
    )
    var_5 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_5).__module__}.{type(var_5).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_5.customers == {}
    var_6 = loyalty_.LoyaltyAccounts(accounts=var_5)
    assert var_5.awarded_transactions == set()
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
    assert var_7.awarded_transactions == set()
    assert isinstance(var_8, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_8.accounts).__module__}.{type(var_8.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.awarded_transactions == set()
    var_9 = '-Tj>_<"[,r/U4v!:E*~'
    assert var_9 == '-Tj>_<"[,r/U4v!:E*~'
    var_10 = var_7.login_customer(email='^H"^okL*J', password=var_9)
    var_8.award_points(email=var_9, transaction=var_10)
    var_12 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_12).__module__}.{type(var_12).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_12.customers == {}
    var_13 = loyalty_.LoyaltyAccounts(accounts=var_12)
    assert var_12.awarded_transactions == set()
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
    var_17 = "dS"
    assert var_17 == "dS"
    var_13.award_points(email=var_17, transaction=var_16)
    var_19 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_19).__module__}.{type(var_19).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_19.customers == {}
    var_20 = loyalty_.LoyaltyAccounts(accounts=var_19)
    assert var_19.awarded_transactions == set()
    assert isinstance(var_20, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_20.accounts).__module__}.{type(var_20.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_20.awarded_transactions == set()
    var_21 = "Invalid unit price."
    assert var_21 == "Invalid unit price."
    var_22 = var_20.award_points(email=var_21, transaction=(-933, -2119))
    var_23 = loyalty_.LoyaltyAccounts(accounts=var_19)
    assert isinstance(var_23, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_23.accounts).__module__}.{type(var_23.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_23.awarded_transactions == set()
    var_24 = loyalty_.LoyaltyAccounts(accounts=var_19)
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
    assert var_25.awarded_transactions == set()
    assert isinstance(var_26, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_26.accounts).__module__}.{type(var_26.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_26.awarded_transactions == set()
    var_27 = "Invalid unit price."
    assert var_27 == "Invalid unit price."
    var_26.award_points(email=var_27, transaction=(-933, -2119))
    var_29 = -1558.46
    assert var_29 == pytest.approx(-1558.46, abs=0.01, rel=0.01)
    var_20.redeem_points(
        email=var_3,
        requested_points=var_3,
        basket_value=var_29,
        checkout_successful=var_22,
    )


def test_96():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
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
    var_5 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_5, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_5.accounts).__module__}.{type(var_5.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_5.awarded_transactions == set()
    var_6 = "Selected products removed successfully..active.card_number.Refund of £"
    assert (
        var_6
        == "Selected products removed successfully..active.card_number.Refund of £"
    )
    var_7 = 1.2
    assert var_7 == pytest.approx(1.2, abs=0.01, rel=0.01)
    var_4.redeem_points(
        email=var_6,
        requested_points=var_0,
        basket_value=var_7,
        checkout_successful=complex(2875.596767, -131.79),
    )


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
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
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
    var_5 = "dS"
    assert var_5 == "dS"
    var_1.award_points(email=var_5, transaction=var_4)
    var_7 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_7).__module__}.{type(var_7).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_7.customers == {}
    var_8 = loyalty_.LoyaltyAccounts(accounts=var_7)
    assert var_7.awarded_transactions == set()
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
    assert var_9.awarded_transactions == set()
    assert isinstance(var_10, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_10.accounts).__module__}.{type(var_10.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_10.awarded_transactions == set()
    var_11 = "o"
    assert var_11 == "o"
    var_12 = float
    var_10.redeem_points(
        email=var_11,
        requested_points="_!RE]\t``N",
        basket_value=var_12,
        checkout_successful="ZLs]b}a=b#2[-",
    )
    var_14 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_14).__module__}.{type(var_14).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_14.customers == {}
    var_15 = loyalty_.LoyaltyAccounts(accounts=var_14)
    assert var_14.awarded_transactions == set()
    assert isinstance(var_15, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_15.accounts).__module__}.{type(var_15.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_15.awarded_transactions == set()
    var_16 = "Invalid unit price."
    assert var_16 == "Invalid unit price."
    var_15.award_points(email=var_16, transaction=(-933, -2119))
    var_18 = -669
    assert var_18 == -669
    var_19 = False
    assert var_19 is False
    var_15.redeem_points(
        email=var_16,
        requested_points=var_18,
        basket_value=1.2,
        checkout_successful=var_19,
    )
    var_1.award_points(
        email=var_12, transaction="Gift card payment accepted4' created."
    )


def test_98():
    var_0 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_0.customers == {}
    assert loyalty_.ROUND_DOWN == "ROUND_DOWN"
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
    var_2 = "o"
    assert var_2 == "o"
    var_3 = float
    var_1.redeem_points(
        email=var_2,
        requested_points="_!RE]\t``N",
        basket_value=var_3,
        checkout_successful="ZLs]b}a=b#2[-",
    )
    var_5 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_5).__module__}.{type(var_5).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_5.customers == {}
    var_6 = loyalty_.LoyaltyAccounts(accounts=var_5)
    assert var_5.awarded_transactions == set()
    assert isinstance(var_6, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_6.accounts).__module__}.{type(var_6.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_6.awarded_transactions == set()
    var_7 = "]0Rgi!'5#Es\\mWE\\Ut"
    assert var_7 == "]0Rgi!'5#Es\\mWE\\Ut"
    var_8 = -509
    assert var_8 == -509
    var_9 = 1.2
    assert var_9 == pytest.approx(1.2, abs=0.01, rel=0.01)
    var_10 = False
    assert var_10 is False
    var_6.redeem_points(
        email=var_7,
        requested_points=var_8,
        basket_value=var_9,
        checkout_successful=var_10,
    )
    var_12 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_12).__module__}.{type(var_12).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_12.customers == {}
    var_13 = loyalty_.LoyaltyAccounts(accounts=var_12)
    assert var_12.awarded_transactions == set()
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
    var_17 = "dS"
    assert var_17 == "dS"
    var_13.award_points(email=var_17, transaction=var_16)
    var_19 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_19).__module__}.{type(var_19).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_19.customers == {}
    var_20 = loyalty_.LoyaltyAccounts(accounts=var_19)
    assert var_19.awarded_transactions == set()
    assert isinstance(var_20, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_20.accounts).__module__}.{type(var_20.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_20.awarded_transactions == set()
    var_21 = "Invalid unit price."
    assert var_21 == "Invalid unit price."
    var_20.award_points(email=var_21, transaction=(-933, -2119))
    var_23 = -669
    assert var_23 == -669
    var_24 = False
    assert var_24 is False
    var_20.redeem_points(
        email=var_21,
        requested_points=var_23,
        basket_value=1.2,
        checkout_successful=var_24,
    )
    var_26 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_26).__module__}.{type(var_26).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_26.customers == {}
    var_27 = loyalty_.LoyaltyAccounts(accounts=var_26)
    assert var_26.awarded_transactions == set()
    assert isinstance(var_27, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_27.accounts).__module__}.{type(var_27.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_27.awarded_transactions == set()
    var_28 = -2579.56
    assert var_28 == pytest.approx(-2579.56, abs=0.01, rel=0.01)
    var_1.redeem_points(
        email=var_7,
        requested_points=var_13,
        basket_value=var_28,
        checkout_successful=var_24,
    )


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
    assert var_0.awarded_transactions == set()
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
    assert loyalty_.LoyaltyAccounts.POINT_VALUE == Decimal("0.01")
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.MAXIMUM_REDEMPTION == Decimal("0.50")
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
    assert var_6.awarded_transactions == set()
    assert isinstance(var_7, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_7.accounts).__module__}.{type(var_7.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_7.awarded_transactions == set()
    var_8 = "Invalid unit price."
    assert var_8 == "Invalid unit price."
    var_7.award_points(email=var_8, transaction=(-933, -2119))
    var_10 = loyalty_.LoyaltyAccounts(accounts=var_6)
    assert isinstance(var_10, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_10.accounts).__module__}.{type(var_10.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_10.awarded_transactions == set()
    var_11 = "dS"
    assert var_11 == "dS"
    var_7.award_points(email=var_11, transaction=var_10)
    var_13 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_13).__module__}.{type(var_13).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_13.customers == {}
    var_14 = loyalty_.LoyaltyAccounts(accounts=var_13)
    assert var_13.awarded_transactions == set()
    assert isinstance(var_14, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_14.accounts).__module__}.{type(var_14.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_14.awarded_transactions == set()
    var_15 = "Invalid unit price."
    assert var_15 == "Invalid unit price."
    var_14.award_points(email=var_15, transaction=(-933, -2119))
    var_17 = loyalty_.LoyaltyAccounts(accounts=var_13)
    assert isinstance(var_17, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_17.accounts).__module__}.{type(var_17.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_17.awarded_transactions == set()
    var_18 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_18).__module__}.{type(var_18).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_18.customers == {}
    var_19 = loyalty_.LoyaltyAccounts(accounts=var_18)
    assert var_18.awarded_transactions == set()
    assert isinstance(var_19, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_19.accounts).__module__}.{type(var_19.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_19.awarded_transactions == set()
    var_20 = "Invalid unit price."
    assert var_20 == "Invalid unit price."
    var_19.award_points(email=var_20, transaction=(-933, -2119))
    var_22 = -669
    assert var_22 == -669
    var_23 = False
    assert var_23 is False
    var_19.redeem_points(
        email=var_20,
        requested_points=var_22,
        basket_value=1.2,
        checkout_successful=var_23,
    )
    var_25 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_25).__module__}.{type(var_25).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_25.customers == {}
    var_26 = loyalty_.LoyaltyAccounts(accounts=var_25)
    assert var_25.awarded_transactions == set()
    assert isinstance(var_26, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_26.accounts).__module__}.{type(var_26.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_26.awarded_transactions == set()
    var_27 = list
    var_19.award_points(email=var_27, transaction=b"\xbd\x0f>\xeb\xd6\x1c\xaf*q*")
