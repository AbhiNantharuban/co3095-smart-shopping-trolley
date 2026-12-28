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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "#hAh\nc"
    assert var_2 == "#hAh\nc"
    var_1.update_membership_tier(email=var_2)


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "transaction_id.total.Basket pricing calculated..quantity"
    assert var_2 == "transaction_id.total.Basket pricing calculated..quantity"
    var_1.redeem_points(
        email=var_2,
        requested_points="].R-zV",
        basket_value=250,
        checkout_successful=1.2,
    )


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "&wf/U\\m1Y^"
    assert var_2 == "&wf/U\\m1Y^"
    var_1.update_membership_tier(email=var_2)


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "#hAh\nc"
    assert var_2 == "#hAh\nc"
    var_1.update_membership_tier(email=var_2)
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
    var_6 = "&wf/U\\m1Y^"
    assert var_6 == "&wf/U\\m1Y^"
    var_5.update_membership_tier(email=var_6)
    var_8 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_8).__module__}.{type(var_8).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.customers == {}
    var_9 = loyalty_.LoyaltyAccounts(accounts=var_8)
    assert var_8.awarded_transactions == set()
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
    var_12 = "transaction_id.total.Basket pricing calculated..quantity"
    assert var_12 == "transaction_id.total.Basket pricing calculated..quantity"
    var_11.redeem_points(
        email=var_12,
        requested_points="].R-zV",
        basket_value=250,
        checkout_successful=1.2,
    )
    var_14 = loyalty_.LoyaltyAccounts(accounts=var_4)
    assert isinstance(var_14, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_14.accounts).__module__}.{type(var_14.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_14.awarded_transactions == set()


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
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
    var_4 = "transaction_id.total.Basket pricing calculated..quantity"
    assert var_4 == "transaction_id.total.Basket pricing calculated..quantity"
    var_3.redeem_points(
        email=var_4,
        requested_points="].R-zV",
        basket_value=250,
        checkout_successful=1.2,
    )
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
    var_8 = "&wf/U\\m1Y^"
    assert var_8 == "&wf/U\\m1Y^"
    var_7.update_membership_tier(email=var_8)
    var_10 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert isinstance(var_10, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_10.accounts).__module__}.{type(var_10.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_10.awarded_transactions == set()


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "&wf/U\\m1Y^"
    assert var_2 == "&wf/U\\m1Y^"
    var_1.update_membership_tier(email=var_2)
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
    var_6 = "#hAh\nc"
    assert var_6 == "#hAh\nc"
    var_5.update_membership_tier(email=var_6)
    var_8 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_8).__module__}.{type(var_8).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.customers == {}
    var_9 = loyalty_.LoyaltyAccounts(accounts=var_8)
    assert var_8.awarded_transactions == set()
    assert isinstance(var_9, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_9.accounts).__module__}.{type(var_9.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_9.awarded_transactions == set()
    var_10 = "transaction_id.total.Basket pricing calculated..quantity"
    assert var_10 == "transaction_id.total.Basket pricing calculated..quantity"
    var_9.redeem_points(
        email=var_10,
        requested_points="].R-zV",
        basket_value=250,
        checkout_successful=1.2,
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
    var_14 = loyalty_.LoyaltyAccounts(accounts=var_8)
    assert isinstance(var_14, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_14.accounts).__module__}.{type(var_14.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_14.awarded_transactions == set()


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "#hAh\nc"
    assert var_2 == "#hAh\nc"
    var_1.update_membership_tier(email=var_2)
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
    var_6 = "transaction_id.total.Basket pricing calculated..quantity"
    assert var_6 == "transaction_id.total.Basket pricing calculated..quantity"
    var_5.redeem_points(
        email=var_6,
        requested_points="].R-zV",
        basket_value=250,
        checkout_successful=1.2,
    )
    var_8 = bool
    var_5.redeem_points(
        email=var_6,
        requested_points=var_8,
        basket_value=1126,
        checkout_successful=var_0,
    )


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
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
    var_4 = "#hAh\nc"
    assert var_4 == "#hAh\nc"
    var_3.update_membership_tier(email=var_4)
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
    var_8 = "&wf/U\\m1Y^"
    assert var_8 == "&wf/U\\m1Y^"
    var_7.update_membership_tier(email=var_8)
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
    var_12 = "transaction_id.total.Basket pricing calculated..quantity"
    assert var_12 == "transaction_id.total.Basket pricing calculated..quantity"
    var_11.redeem_points(
        email=var_12,
        requested_points="].R-zV",
        basket_value=250,
        checkout_successful=1.2,
    )
    var_11.update_membership_tier(email=var_8)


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "#hAh\nc"
    assert var_2 == "#hAh\nc"
    var_1.update_membership_tier(email=var_2)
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
    var_6 = "transaction_id.total.Basket pricing calculated..quantity"
    assert var_6 == "transaction_id.total.Basket pricing calculated..quantity"
    var_5.redeem_points(
        email=var_6,
        requested_points="].R-zV",
        basket_value=250,
        checkout_successful=1.2,
    )
    var_8 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_8).__module__}.{type(var_8).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.customers == {}
    var_9 = loyalty_.LoyaltyAccounts(accounts=var_8)
    assert var_8.awarded_transactions == set()
    assert isinstance(var_9, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_9.accounts).__module__}.{type(var_9.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_9.awarded_transactions == set()
    var_10 = "Return period of 30 days has passed Maximum quantity exceeded. Barcode must be a string. Discount cannot be more than subtotal"
    assert (
        var_10
        == "Return period of 30 days has passed Maximum quantity exceeded. Barcode must be a string. Discount cannot be more than subtotal"
    )
    var_11 = 16
    assert var_11 == 16
    var_12 = object
    var_1.redeem_points(
        email=var_10,
        requested_points=var_11,
        basket_value=var_12,
        checkout_successful=var_6,
    )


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "&wf/U\\m1Y^"
    assert var_2 == "&wf/U\\m1Y^"
    var_1.update_membership_tier(email=var_2)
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
    var_6 = "#hAh\nc"
    assert var_6 == "#hAh\nc"
    var_5.update_membership_tier(email=var_6)
    var_8 = loyalty_.LoyaltyAccounts(accounts=var_4)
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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "yDA1S\x0c|zx'&)E"
    assert var_2 == "yDA1S\x0c|zx'&)E"
    var_3 = var_1.update_membership_tier(email=var_2)
    var_1.award_points(email="&l8[>", transaction=var_3)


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "&wf/U\\m1Y^"
    assert var_2 == "&wf/U\\m1Y^"
    var_1.update_membership_tier(email=var_2)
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
    var_6 = "#hAh\nc"
    assert var_6 == "#hAh\nc"
    var_5.update_membership_tier(email=var_6)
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
    var_11 = "#hAh\nc"
    assert var_11 == "#hAh\nc"
    var_10.update_membership_tier(email=var_11)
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
    var_15 = "transaction_id.total.Basket pricing calculated..quantity"
    assert var_15 == "transaction_id.total.Basket pricing calculated..quantity"
    var_14.redeem_points(
        email=var_15,
        requested_points="].R-zV",
        basket_value=250,
        checkout_successful=1.2,
    )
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
    var_19 = "yDA1S\x0c|zx'&)E"
    assert var_19 == "yDA1S\x0c|zx'&)E"
    var_20 = var_18.update_membership_tier(email=var_19)
    var_18.award_points(email="&l8[>", transaction=var_20)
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
    var_24 = "&wf/U\\m1Y^"
    assert var_24 == "&wf/U\\m1Y^"
    var_23.update_membership_tier(email=var_24)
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
    var_23.update_membership_tier(email=var_11)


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "transaction_id.total.Basket pricing calculated..quantity"
    assert var_2 == "transaction_id.total.Basket pricing calculated..quantity"
    var_1.redeem_points(
        email=var_2,
        requested_points="].R-zV",
        basket_value=250,
        checkout_successful=1.2,
    )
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
    var_8 = "&wf/U\\m1Y^"
    assert var_8 == "&wf/U\\m1Y^"
    var_7.update_membership_tier(email=var_8)
    var_10 = -2248
    assert var_10 == -2248
    var_11 = False
    assert var_11 is False
    var_7.redeem_points(
        email="nI-aa*mxpxF`",
        requested_points=var_10,
        basket_value=None,
        checkout_successful=var_11,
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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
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
    var_4 = "#hAh\nc"
    assert var_4 == "#hAh\nc"
    var_3.update_membership_tier(email=var_4)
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
    var_8 = "transaction_id.total.Basket pricing calculated..quantity"
    assert var_8 == "transaction_id.total.Basket pricing calculated..quantity"
    var_7.redeem_points(
        email=var_8,
        requested_points="].R-zV",
        basket_value=250,
        checkout_successful=1.2,
    )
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
    var_12 = "yDA1S\x0c|zx'&)E"
    assert var_12 == "yDA1S\x0c|zx'&)E"
    var_13 = var_11.update_membership_tier(email=var_12)
    var_11.award_points(email="&l8[>", transaction=var_13)
    var_15 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_15).__module__}.{type(var_15).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_15.customers == {}
    var_16 = loyalty_.LoyaltyAccounts(accounts=var_15)
    assert var_15.awarded_transactions == set()
    assert isinstance(var_16, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_16.accounts).__module__}.{type(var_16.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_16.awarded_transactions == set()
    var_17 = "&wf/U\\m1Y^"
    assert var_17 == "&wf/U\\m1Y^"
    var_16.update_membership_tier(email=var_17)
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
    var_21 = "&wf/U\\m1Y^"
    assert var_21 == "&wf/U\\m1Y^"
    var_20.update_membership_tier(email=var_21)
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
    var_25 = "#hAh\nc"
    assert var_25 == "#hAh\nc"
    var_24.update_membership_tier(email=var_25)
    var_27 = loyalty_.LoyaltyAccounts(accounts=var_23)
    assert isinstance(var_27, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_27.accounts).__module__}.{type(var_27.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_27.awarded_transactions == set()
    var_28 = loyalty_.LoyaltyAccounts(accounts=var_19)
    assert isinstance(var_28, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_28.accounts).__module__}.{type(var_28.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_28.awarded_transactions == set()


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "&wf/U\\m1Y^"
    assert var_2 == "&wf/U\\m1Y^"
    var_1.update_membership_tier(email=var_2)
    var_4 = "(2:;\x0cYuz5;F"
    assert var_4 == "(2:;\x0cYuz5;F"
    var_1.update_membership_tier(email=var_4)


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "transaction_id.total.Basket pricing calculated..quantity"
    assert var_2 == "transaction_id.total.Basket pricing calculated..quantity"
    var_1.redeem_points(
        email=var_2,
        requested_points="].R-zV",
        basket_value=250,
        checkout_successful=1.2,
    )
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
    var_6 = "&wf/U\\m1Y^"
    assert var_6 == "&wf/U\\m1Y^"
    var_5.update_membership_tier(email=var_6)
    var_8 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_8).__module__}.{type(var_8).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.customers == {}
    var_9 = loyalty_.LoyaltyAccounts(accounts=var_8)
    assert var_8.awarded_transactions == set()
    assert isinstance(var_9, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_9.accounts).__module__}.{type(var_9.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_9.awarded_transactions == set()
    var_10 = "#hAh\nc"
    assert var_10 == "#hAh\nc"
    var_9.update_membership_tier(email=var_10)
    var_12 = loyalty_.LoyaltyAccounts(accounts=var_8)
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
    var_15 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_15).__module__}.{type(var_15).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_15.customers == {}
    var_16 = loyalty_.LoyaltyAccounts(accounts=var_15)
    assert var_15.awarded_transactions == set()
    assert isinstance(var_16, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_16.accounts).__module__}.{type(var_16.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_16.awarded_transactions == set()
    var_17 = "#hAh\nc"
    assert var_17 == "#hAh\nc"
    var_16.update_membership_tier(email=var_17)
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
    var_21 = "&wf/U\\m1Y^"
    assert var_21 == "&wf/U\\m1Y^"
    var_20.update_membership_tier(email=var_21)
    var_23 = "(2:;\x0cYuz5;F"
    assert var_23 == "(2:;\x0cYuz5;F"
    var_20.update_membership_tier(email=var_23)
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
    var_27 = "yDA1S\x0c|zx'&)E"
    assert var_27 == "yDA1S\x0c|zx'&)E"
    var_28 = var_26.update_membership_tier(email=var_27)
    var_26.award_points(email="&l8[>", transaction=var_28)
    var_30 = "Invalid product priceGift card has expiredDiscount cannot be more than subtotal"
    assert (
        var_30
        == "Invalid product priceGift card has expiredDiscount cannot be more than subtotal"
    )
    var_9.update_membership_tier(email=var_30)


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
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
    var_4 = "#hAh\nc"
    assert var_4 == "#hAh\nc"
    var_3.update_membership_tier(email=var_4)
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
    var_8 = "&wf/U\\m1Y^"
    assert var_8 == "&wf/U\\m1Y^"
    var_7.update_membership_tier(email=var_8)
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
    var_12 = "&wf/U\\m1Y^"
    assert var_12 == "&wf/U\\m1Y^"
    var_11.update_membership_tier(email=var_12)
    var_14 = "(2:;\x0cYuz5;F"
    assert var_14 == "(2:;\x0cYuz5;F"
    var_11.update_membership_tier(email=var_14)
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
    var_18 = "&wf/U\\m1Y^"
    assert var_18 == "&wf/U\\m1Y^"
    var_17.update_membership_tier(email=var_18)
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
    var_22 = "#hAh\nc"
    assert var_22 == "#hAh\nc"
    var_21.update_membership_tier(email=var_22)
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
    var_27 = "transaction_id.total.Basket pricing calculated..quantity"
    assert var_27 == "transaction_id.total.Basket pricing calculated..quantity"
    var_26.redeem_points(
        email=var_27,
        requested_points="].R-zV",
        basket_value=250,
        checkout_successful=1.2,
    )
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
    var_31 = "yDA1S\x0c|zx'&)E"
    assert var_31 == "yDA1S\x0c|zx'&)E"
    var_32 = var_30.update_membership_tier(email=var_31)
    var_30.award_points(email="&l8[>", transaction=var_32)
    var_34 = "U{^Px2"
    assert var_34 == "U{^Px2"
    var_35 = 1048
    assert var_35 == 1048
    var_36 = 1.2
    assert var_36 == pytest.approx(1.2, abs=0.01, rel=0.01)
    var_11.redeem_points(
        email=var_34,
        requested_points=var_35,
        basket_value=var_36,
        checkout_successful=var_25,
    )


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "&wf/U\\m1Y^"
    assert var_2 == "&wf/U\\m1Y^"
    var_1.update_membership_tier(email=var_2)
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
    var_6 = "#hAh\nc"
    assert var_6 == "#hAh\nc"
    var_5.update_membership_tier(email=var_6)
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
    var_11 = "&wf/U\\m1Y^"
    assert var_11 == "&wf/U\\m1Y^"
    var_10.update_membership_tier(email=var_11)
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
    var_15 = "&wf/U\\m1Y^"
    assert var_15 == "&wf/U\\m1Y^"
    var_14.update_membership_tier(email=var_15)
    var_17 = "(2:;\x0cYuz5;F"
    assert var_17 == "(2:;\x0cYuz5;F"
    var_14.update_membership_tier(email=var_17)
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
    var_21 = "#hAh\nc"
    assert var_21 == "#hAh\nc"
    var_20.update_membership_tier(email=var_21)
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
    var_25 = "transaction_id.total.Basket pricing calculated..quantity"
    assert var_25 == "transaction_id.total.Basket pricing calculated..quantity"
    var_24.redeem_points(
        email=var_25,
        requested_points="].R-zV",
        basket_value=250,
        checkout_successful=1.2,
    )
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
    var_29 = "Multibuy promotion configuration and management module.\n\nUser Story: BPP-05 (#25)\nModule: Multibuy Promotion Configuration and Management\n4' created."
    assert (
        var_29
        == "Multibuy promotion configuration and management module.\n\nUser Story: BPP-05 (#25)\nModule: Multibuy Promotion Configuration and Management\n4' created."
    )
    var_10.update_membership_tier(email=var_29)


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "&wf/U\\m1Y^"
    assert var_2 == "&wf/U\\m1Y^"
    var_1.update_membership_tier(email=var_2)
    var_4 = 'zs1"J$Hb9'
    assert var_4 == 'zs1"J$Hb9'
    var_1.update_membership_tier(email=var_4)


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "yDA1S\x0c|zx'&)E"
    assert var_2 == "yDA1S\x0c|zx'&)E"
    var_3 = var_1.update_membership_tier(email=var_2)
    var_1.award_points(email="&l8[>", transaction=var_3)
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
    var_7 = "&wf/U\\m1Y^"
    assert var_7 == "&wf/U\\m1Y^"
    var_6.update_membership_tier(email=var_7)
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
    var_13 = "&wf/U\\m1Y^"
    assert var_13 == "&wf/U\\m1Y^"
    var_12.update_membership_tier(email=var_13)
    var_15 = 'zs1"J$Hb9'
    assert var_15 == 'zs1"J$Hb9'
    var_12.update_membership_tier(email=var_15)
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
    var_19 = "&wf/U\\m1Y^"
    assert var_19 == "&wf/U\\m1Y^"
    var_18.update_membership_tier(email=var_19)
    var_21 = "(2:;\x0cYuz5;F"
    assert var_21 == "(2:;\x0cYuz5;F"
    var_18.update_membership_tier(email=var_21)
    var_23 = '"te^NNX$X+'
    assert var_23 == '"te^NNX$X+'
    var_10.award_points(email=var_23, transaction=set())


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "tUAK"
    assert var_2 == "tUAK"
    var_1.update_membership_tier(email=var_2)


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "transaction_id.total.Basket pricing calculated..quantity"
    assert var_2 == "transaction_id.total.Basket pricing calculated..quantity"
    var_1.redeem_points(
        email=var_2,
        requested_points="].R-zV",
        basket_value=250,
        checkout_successful=1.2,
    )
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
    var_6 = "&wf/U\\m1Y^"
    assert var_6 == "&wf/U\\m1Y^"
    var_5.update_membership_tier(email=var_6)
    var_8 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_8).__module__}.{type(var_8).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.customers == {}
    var_9 = loyalty_.LoyaltyAccounts(accounts=var_8)
    assert var_8.awarded_transactions == set()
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
    var_12 = "&wf/U\\m1Y^"
    assert var_12 == "&wf/U\\m1Y^"
    var_11.update_membership_tier(email=var_12)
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
    var_16 = "#hAh\nc"
    assert var_16 == "#hAh\nc"
    var_15.update_membership_tier(email=var_16)
    var_18 = loyalty_.LoyaltyAccounts(accounts=var_14)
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
    assert var_19.awarded_transactions == set()
    assert isinstance(var_20, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_20.accounts).__module__}.{type(var_20.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_20.awarded_transactions == set()
    var_21 = "#hAh\nc"
    assert var_21 == "#hAh\nc"
    var_20.update_membership_tier(email=var_21)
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
    var_25 = "yDA1S\x0c|zx'&)E"
    assert var_25 == "yDA1S\x0c|zx'&)E"
    var_26 = var_24.update_membership_tier(email=var_25)
    var_24.award_points(email="&l8[>", transaction=var_26)
    var_28 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_28).__module__}.{type(var_28).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_28.customers == {}
    var_29 = loyalty_.LoyaltyAccounts(accounts=var_28)
    assert var_28.awarded_transactions == set()
    assert isinstance(var_29, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_29.accounts).__module__}.{type(var_29.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_29.awarded_transactions == set()
    var_30 = "&wf/U\\m1Y^"
    assert var_30 == "&wf/U\\m1Y^"
    var_29.update_membership_tier(email=var_30)
    var_32 = 'zs1"J$Hb9'
    assert var_32 == 'zs1"J$Hb9'
    var_29.update_membership_tier(email=var_32)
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
    var_36 = "tUAK"
    assert var_36 == "tUAK"
    var_35.update_membership_tier(email=var_36)
    var_38 = object
    var_1.award_points(email=var_12, transaction=var_38)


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "&wf/U\\m1Y^"
    assert var_2 == "&wf/U\\m1Y^"
    var_1.update_membership_tier(email=var_2)
    var_4 = "(2:;\x0cYuz5;F"
    assert var_4 == "(2:;\x0cYuz5;F"
    var_1.update_membership_tier(email=var_4)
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
    var_8 = "&wf/U\\m1Y^"
    assert var_8 == "&wf/U\\m1Y^"
    var_7.update_membership_tier(email=var_8)
    var_10 = 'zs1"J$Hb9'
    assert var_10 == 'zs1"J$Hb9'
    var_7.update_membership_tier(email=var_10)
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
    var_14 = "yDA1S\x0c|zx'&)E"
    assert var_14 == "yDA1S\x0c|zx'&)E"
    var_15 = var_13.update_membership_tier(email=var_14)
    var_13.award_points(email="&l8[>", transaction=var_15)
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
    var_21 = "&wf/U\\m1Y^"
    assert var_21 == "&wf/U\\m1Y^"
    var_20.update_membership_tier(email=var_21)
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
    var_25 = "#hAh\nc"
    assert var_25 == "#hAh\nc"
    var_24.update_membership_tier(email=var_25)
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
    var_29 = "&wf/U\\m1Y^"
    assert var_29 == "&wf/U\\m1Y^"
    var_28.update_membership_tier(email=var_29)
    var_31 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_31).__module__}.{type(var_31).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_31.customers == {}
    var_32 = loyalty_.LoyaltyAccounts(accounts=var_31)
    assert var_31.awarded_transactions == set()
    assert isinstance(var_32, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_32.accounts).__module__}.{type(var_32.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_32.awarded_transactions == set()
    var_33 = "#hAh\nc"
    assert var_33 == "#hAh\nc"
    var_32.update_membership_tier(email=var_33)
    var_35 = loyalty_.LoyaltyAccounts(accounts=var_31)
    assert isinstance(var_35, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_35.accounts).__module__}.{type(var_35.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_35.awarded_transactions == set()
    var_36 = 1000
    assert var_36 == 1000
    var_37 = False
    assert var_37 is False
    var_18.redeem_points(
        email=var_2,
        requested_points=var_36,
        basket_value=complex(1464.1, -975.9),
        checkout_successful=var_37,
    )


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "tUAK"
    assert var_2 == "tUAK"
    var_1.update_membership_tier(email=var_2)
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
    var_6 = "yDA1S\x0c|zx'&)E"
    assert var_6 == "yDA1S\x0c|zx'&)E"
    var_7 = var_5.update_membership_tier(email=var_6)
    var_5.award_points(email="&l8[>", transaction=var_7)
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
    var_11 = "transaction_id.total.Basket pricing calculated..quantity"
    assert var_11 == "transaction_id.total.Basket pricing calculated..quantity"
    var_10.redeem_points(
        email=var_11,
        requested_points="].R-zV",
        basket_value=250,
        checkout_successful=1.2,
    )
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
    var_15 = "&wf/U\\m1Y^"
    assert var_15 == "&wf/U\\m1Y^"
    var_14.update_membership_tier(email=var_15)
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
    var_21 = "#hAh\nc"
    assert var_21 == "#hAh\nc"
    var_20.update_membership_tier(email=var_21)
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
    var_25 = "&wf/U\\m1Y^"
    assert var_25 == "&wf/U\\m1Y^"
    var_24.update_membership_tier(email=var_25)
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
    var_29 = "#hAh\nc"
    assert var_29 == "#hAh\nc"
    var_28.update_membership_tier(email=var_29)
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
    assert var_32.awarded_transactions == set()
    assert isinstance(var_33, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_33.accounts).__module__}.{type(var_33.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_33.awarded_transactions == set()
    var_34 = "&wf/U\\m1Y^"
    assert var_34 == "&wf/U\\m1Y^"
    var_33.update_membership_tier(email=var_34)
    var_36 = "(2:;\x0cYuz5;F"
    assert var_36 == "(2:;\x0cYuz5;F"
    var_33.update_membership_tier(email=var_36)
    var_38 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_38).__module__}.{type(var_38).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_38.customers == {}
    var_39 = loyalty_.LoyaltyAccounts(accounts=var_38)
    assert var_38.awarded_transactions == set()
    assert isinstance(var_39, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_39.accounts).__module__}.{type(var_39.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_39.awarded_transactions == set()
    var_40 = "&wf/U\\m1Y^"
    assert var_40 == "&wf/U\\m1Y^"
    var_39.update_membership_tier(email=var_40)
    var_42 = 'zs1"J$Hb9'
    assert var_42 == 'zs1"J$Hb9'
    var_39.update_membership_tier(email=var_42)
    var_44 = loyalty_.LoyaltyAccounts(accounts=var_23)
    assert isinstance(var_44, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_44.accounts).__module__}.{type(var_44.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_44.awarded_transactions == set()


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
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
    var_4 = "yDA1S\x0c|zx'&)E"
    assert var_4 == "yDA1S\x0c|zx'&)E"
    var_5 = var_3.update_membership_tier(email=var_4)
    var_3.award_points(email="&l8[>", transaction=var_5)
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
    var_9 = "#hAh\nc"
    assert var_9 == "#hAh\nc"
    var_8.update_membership_tier(email=var_9)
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
    var_13 = "&wf/U\\m1Y^"
    assert var_13 == "&wf/U\\m1Y^"
    var_14 = var_12.update_membership_tier(email=var_13)
    var_15 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_15).__module__}.{type(var_15).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_15.customers == {}
    var_16 = loyalty_.LoyaltyAccounts(accounts=var_15)
    assert var_15.awarded_transactions == set()
    assert isinstance(var_16, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_16.accounts).__module__}.{type(var_16.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_16.awarded_transactions == set()
    var_17 = "#hAh\nc"
    assert var_17 == "#hAh\nc"
    var_16.update_membership_tier(email=var_17)
    var_19 = loyalty_.LoyaltyAccounts(accounts=var_15)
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
    assert var_20.awarded_transactions == set()
    assert isinstance(var_21, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_21.accounts).__module__}.{type(var_21.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_21.awarded_transactions == set()
    var_22 = "&wf/U\\m1Y^"
    assert var_22 == "&wf/U\\m1Y^"
    var_21.update_membership_tier(email=var_22)
    var_24 = 'zs1"J$Hb9'
    assert var_24 == 'zs1"J$Hb9'
    var_21.update_membership_tier(email=var_24)
    var_12.redeem_points(
        email=var_9,
        requested_points=var_22,
        basket_value=[],
        checkout_successful=var_14,
    )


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "&wf/U\\m1Y^"
    assert var_2 == "&wf/U\\m1Y^"
    var_1.update_membership_tier(email=var_2)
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
    var_6 = "tUAK"
    assert var_6 == "tUAK"
    var_5.update_membership_tier(email=var_6)
    var_8 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_8).__module__}.{type(var_8).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.customers == {}
    var_9 = loyalty_.LoyaltyAccounts(accounts=var_8)
    assert var_8.awarded_transactions == set()
    assert isinstance(var_9, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_9.accounts).__module__}.{type(var_9.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_9.awarded_transactions == set()
    var_10 = "&wf/U\\m1Y^"
    assert var_10 == "&wf/U\\m1Y^"
    var_9.update_membership_tier(email=var_10)
    var_12 = 'zs1"J$Hb9'
    assert var_12 == 'zs1"J$Hb9'
    var_9.update_membership_tier(email=var_12)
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
    var_18 = "transaction_id.total.Basket pricing calculated..quantity"
    assert var_18 == "transaction_id.total.Basket pricing calculated..quantity"
    var_17.redeem_points(
        email=var_18,
        requested_points="].R-zV",
        basket_value=250,
        checkout_successful=1.2,
    )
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
    var_22 = "yDA1S\x0c|zx'&)E"
    assert var_22 == "yDA1S\x0c|zx'&)E"
    var_23 = var_21.update_membership_tier(email=var_22)
    var_21.award_points(email="&l8[>", transaction=var_23)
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
    var_27 = "&wf/U\\m1Y^"
    assert var_27 == "&wf/U\\m1Y^"
    var_26.update_membership_tier(email=var_27)
    var_29 = "(2:;\x0cYuz5;F"
    assert var_29 == "(2:;\x0cYuz5;F"
    var_26.update_membership_tier(email=var_29)
    var_31 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_31).__module__}.{type(var_31).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_31.customers == {}
    var_32 = loyalty_.LoyaltyAccounts(accounts=var_31)
    assert var_31.awarded_transactions == set()
    assert isinstance(var_32, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_32.accounts).__module__}.{type(var_32.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_32.awarded_transactions == set()
    var_33 = "#hAh\nc"
    assert var_33 == "#hAh\nc"
    var_32.update_membership_tier(email=var_33)
    var_35 = "VbR#'Qfa.XF"
    assert var_35 == "VbR#'Qfa.XF"
    var_36 = 8
    assert var_36 == 8
    var_5.redeem_points(
        email=var_35,
        requested_points=var_36,
        basket_value=var_18,
        checkout_successful=640,
    )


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "&wf/U\\m1Y^"
    assert var_2 == "&wf/U\\m1Y^"
    var_1.update_membership_tier(email=var_2)
    var_4 = "(2:;\x0cYuz5;F"
    assert var_4 == "(2:;\x0cYuz5;F"
    var_1.update_membership_tier(email=var_4)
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
    var_8 = "&wf/U\\m1Y^"
    assert var_8 == "&wf/U\\m1Y^"
    var_7.update_membership_tier(email=var_8)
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
    var_12 = "#hAh\nc"
    assert var_12 == "#hAh\nc"
    var_11.update_membership_tier(email=var_12)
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
    assert var_15.awarded_transactions == set()
    assert isinstance(var_16, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_16.accounts).__module__}.{type(var_16.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_16.awarded_transactions == set()
    var_17 = "yDA1S\x0c|zx'&)E"
    assert var_17 == "yDA1S\x0c|zx'&)E"
    var_18 = var_16.update_membership_tier(email=var_17)
    var_16.award_points(email="&l8[>", transaction=var_18)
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
    var_22 = "&wf/U\\m1Y^"
    assert var_22 == "&wf/U\\m1Y^"
    var_21.update_membership_tier(email=var_22)
    var_24 = 'zs1"J$Hb9'
    assert var_24 == 'zs1"J$Hb9'
    var_21.update_membership_tier(email=var_24)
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
    var_28 = "transaction_id.total.Basket pricing calculated..quantity"
    assert var_28 == "transaction_id.total.Basket pricing calculated..quantity"
    var_27.redeem_points(
        email=var_28,
        requested_points="].R-zV",
        basket_value=250,
        checkout_successful=1.2,
    )
    var_30 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_30).__module__}.{type(var_30).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_30.customers == {}
    var_31 = loyalty_.LoyaltyAccounts(accounts=var_30)
    assert var_30.awarded_transactions == set()
    assert isinstance(var_31, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_31.accounts).__module__}.{type(var_31.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_31.awarded_transactions == set()
    var_32 = "tUAK"
    assert var_32 == "tUAK"
    var_31.update_membership_tier(email=var_32)
    var_27.update_membership_tier(email="xTCW@&6~ow")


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "o|7HhE[\tz!Z:Gy?9W\nk"
    assert var_2 == "o|7HhE[\tz!Z:Gy?9W\nk"
    var_1.award_points(email=var_2, transaction=var_2)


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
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
    var_4 = "&wf/U\\m1Y^"
    assert var_4 == "&wf/U\\m1Y^"
    var_3.update_membership_tier(email=var_4)
    var_6 = "(2:;\x0cYuz5;F"
    assert var_6 == "(2:;\x0cYuz5;F"
    var_3.update_membership_tier(email=var_6)
    var_8 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_8).__module__}.{type(var_8).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.customers == {}
    var_9 = loyalty_.LoyaltyAccounts(accounts=var_8)
    assert var_8.awarded_transactions == set()
    assert isinstance(var_9, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_9.accounts).__module__}.{type(var_9.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_9.awarded_transactions == set()
    var_10 = "o|7HhE[\tz!Z:Gy?9W\nk"
    assert var_10 == "o|7HhE[\tz!Z:Gy?9W\nk"
    var_9.award_points(email=var_10, transaction=var_10)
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
    var_14 = "yDA1S\x0c|zx'&)E"
    assert var_14 == "yDA1S\x0c|zx'&)E"
    var_15 = var_13.update_membership_tier(email=var_14)
    var_13.award_points(email="&l8[>", transaction=var_15)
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
    var_19 = "tUAK"
    assert var_19 == "tUAK"
    var_18.update_membership_tier(email=var_19)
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
    var_23 = "#hAh\nc"
    assert var_23 == "#hAh\nc"
    var_22.update_membership_tier(email=var_23)
    var_25 = "xze>J$'915:1\x0c"
    assert var_25 == "xze>J$'915:1\x0c"
    var_18.update_membership_tier(email=var_25)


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "&wf/U\\m1Y^"
    assert var_2 == "&wf/U\\m1Y^"
    var_1.update_membership_tier(email=var_2)
    var_4 = "(2:;\x0cYuz5;F"
    assert var_4 == "(2:;\x0cYuz5;F"
    var_1.update_membership_tier(email=var_4)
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
    var_8 = "tUAK"
    assert var_8 == "tUAK"
    var_7.update_membership_tier(email=var_8)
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
    var_12 = "#hAh\nc"
    assert var_12 == "#hAh\nc"
    var_11.update_membership_tier(email=var_12)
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
    var_16 = "yDA1S\x0c|zx'&)E"
    assert var_16 == "yDA1S\x0c|zx'&)E"
    var_17 = var_15.update_membership_tier(email=var_16)
    var_15.award_points(email="&l8[>", transaction=var_17)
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
    var_21 = "&wf/U\\m1Y^"
    assert var_21 == "&wf/U\\m1Y^"
    var_20.update_membership_tier(email=var_21)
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
    var_25 = "&wf/U\\m1Y^"
    assert var_25 == "&wf/U\\m1Y^"
    var_24.update_membership_tier(email=var_25)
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
    var_29 = "#hAh\nc"
    assert var_29 == "#hAh\nc"
    var_28.update_membership_tier(email=var_29)
    var_31 = loyalty_.LoyaltyAccounts(accounts=var_27)
    assert isinstance(var_31, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_31.accounts).__module__}.{type(var_31.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_31.awarded_transactions == set()
    var_32 = 0
    assert var_32 == 0
    var_33 = bytes
    var_11.redeem_points(
        email=var_12,
        requested_points=var_32,
        basket_value=complex(263.66, 935.10687),
        checkout_successful=var_33,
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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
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
    var_4 = "#hAh\nc"
    assert var_4 == "#hAh\nc"
    var_3.update_membership_tier(email=var_4)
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
    var_8 = "&wf/U\\m1Y^"
    assert var_8 == "&wf/U\\m1Y^"
    var_7.update_membership_tier(email=var_8)
    var_10 = 'zs1"J$Hb9'
    assert var_10 == 'zs1"J$Hb9'
    var_7.update_membership_tier(email=var_10)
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
    var_14 = "&wf/U\\m1Y^"
    assert var_14 == "&wf/U\\m1Y^"
    var_13.update_membership_tier(email=var_14)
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
    var_18 = "#hAh\nc"
    assert var_18 == "#hAh\nc"
    var_17.update_membership_tier(email=var_18)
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
    assert var_21.awarded_transactions == set()
    assert isinstance(var_22, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_22.accounts).__module__}.{type(var_22.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_22.awarded_transactions == set()
    var_23 = "yDA1S\x0c|zx'&)E"
    assert var_23 == "yDA1S\x0c|zx'&)E"
    var_24 = var_22.update_membership_tier(email=var_23)
    var_22.award_points(email="&l8[>", transaction=var_24)
    var_26 = "</\\m;UE-FT+\x0b=i"
    assert var_26 == "</\\m;UE-FT+\x0b=i"
    var_3.update_membership_tier(email=var_26)


@pytest.mark.xfail(strict=True)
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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = -969.51
    assert var_2 == pytest.approx(-969.51, abs=0.01, rel=0.01)
    var_3 = hash
    var_1.redeem_points(
        email=var_0, requested_points=916, basket_value=var_2, checkout_successful=var_3
    )


def test_33():
    with pytest.raises(TypeError):
        loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")


@pytest.mark.xfail(strict=True)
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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_1.update_membership_tier(email=var_1)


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "&wf/U\\m1Y^"
    assert var_2 == "&wf/U\\m1Y^"
    var_1.update_membership_tier(email=var_2)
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
    var_6 = 1.2
    assert var_6 == pytest.approx(1.2, abs=0.01, rel=0.01)
    var_7 = lambda *args, **kwargs: []
    var_5.redeem_points(
        email=var_4,
        requested_points=-2551.67,
        basket_value=var_6,
        checkout_successful=var_7,
    )


@pytest.mark.xfail(strict=True)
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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_1.update_membership_tier(email={1522, False, 505})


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "#hAh\nc"
    assert var_2 == "#hAh\nc"
    var_1.update_membership_tier(email=var_2)
    with pytest.raises(TypeError):
        loyalty_.LoyaltyAccounts(accounts=var_1)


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_1.update_membership_tier(email=var_1)


def test_39():
    with pytest.raises(TypeError):
        loyalty_.LoyaltyAccounts(accounts=(-1221.39,))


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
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
    var_4 = "&wf/U\\m1Y^"
    assert var_4 == "&wf/U\\m1Y^"
    var_3.update_membership_tier(email=var_4)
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
    var_8 = "#hAh\nc"
    assert var_8 == "#hAh\nc"
    var_7.update_membership_tier(email=var_8)
    var_10 = lambda *args, **kwargs: False
    var_1.update_membership_tier(email=var_10)


def test_41():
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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "#hAh\nc"
    assert var_2 == "#hAh\nc"
    var_1.update_membership_tier(email=var_2)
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
    var_6 = "&wf/U\\m1Y^"
    assert var_6 == "&wf/U\\m1Y^"
    var_5.update_membership_tier(email=var_6)
    var_8 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_8).__module__}.{type(var_8).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.customers == {}
    var_9 = loyalty_.LoyaltyAccounts(accounts=var_8)
    assert var_8.awarded_transactions == set()
    assert isinstance(var_9, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_9.accounts).__module__}.{type(var_9.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_9.awarded_transactions == set()
    var_10 = "transaction_id.total.Basket pricing calculated..quantity"
    assert var_10 == "transaction_id.total.Basket pricing calculated..quantity"
    var_11 = var_9.redeem_points(
        email=var_10,
        requested_points="].R-zV",
        basket_value=250,
        checkout_successful=1.2,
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
    var_14 = "CRdc*ZYHHf"
    assert var_14 == "CRdc*ZYHHf"
    var_15 = bytes
    var_5.redeem_points(
        email=var_14,
        requested_points=var_11,
        basket_value=var_15,
        checkout_successful=b"2\xbf8",
    )


@pytest.mark.xfail(strict=True)
def test_42():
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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = list
    var_3 = 245.01
    assert var_3 == pytest.approx(245.01, abs=0.01, rel=0.01)
    var_1.redeem_points(
        email=var_2,
        requested_points=var_2,
        basket_value=var_3,
        checkout_successful=var_2,
    )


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "transaction_id.total.Basket pricing calculated..quantity"
    assert var_2 == "transaction_id.total.Basket pricing calculated..quantity"
    var_1.redeem_points(
        email=var_2,
        requested_points="].R-zV",
        basket_value=250,
        checkout_successful=1.2,
    )
    var_1.update_membership_tier(email=var_2)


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "#hAh\nc"
    assert var_2 == "#hAh\nc"
    var_1.update_membership_tier(email=var_2)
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
    var_6 = "&wf/U\\m1Y^"
    assert var_6 == "&wf/U\\m1Y^"
    var_5.update_membership_tier(email=var_6)
    var_8 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_8).__module__}.{type(var_8).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.customers == {}
    var_9 = loyalty_.LoyaltyAccounts(accounts=var_8)
    assert var_8.awarded_transactions == set()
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
    var_12 = "transaction_id.total.Basket pricing calculated..quantity"
    assert var_12 == "transaction_id.total.Basket pricing calculated..quantity"
    var_13 = var_11.redeem_points(
        email=var_12,
        requested_points="].R-zV",
        basket_value=250,
        checkout_successful=1.2,
    )
    with pytest.raises(TypeError):
        loyalty_.LoyaltyAccounts(accounts=var_13)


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "&wf/U\\m1Y^"
    assert var_2 == "&wf/U\\m1Y^"
    var_1.update_membership_tier(email=var_2)
    var_1.award_points(email={}, transaction=[0])


@pytest.mark.xfail(strict=True)
def test_46():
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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "&wf/U\\m1Y^"
    assert var_2 == "&wf/U\\m1Y^"
    var_1.update_membership_tier(email=var_2)
    var_4 = -2223
    assert var_4 == -2223
    var_5 = 1334.34
    assert var_5 == pytest.approx(1334.34, abs=0.01, rel=0.01)
    var_6 = True
    assert var_6 is True
    var_1.redeem_points(
        email=2154.97,
        requested_points=var_4,
        basket_value=var_5,
        checkout_successful=var_6,
    )


@pytest.mark.xfail(strict=True)
def test_47():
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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "#hAh\nc"
    assert var_2 == "#hAh\nc"
    var_3 = var_1.update_membership_tier(email=var_2)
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
    var_6 = "&wf/U\\m1Y^"
    assert var_6 == "&wf/U\\m1Y^"
    var_5.update_membership_tier(email=var_6)
    var_1.update_membership_tier(email=var_3)


def test_48():
    with pytest.raises(TypeError):
        loyalty_.LoyaltyAccounts(accounts=-1)


def test_49():
    with pytest.raises(TypeError):
        loyalty_.LoyaltyAccounts(accounts=complex(3316.9, -3176.781))


def test_50():
    with pytest.raises(TypeError):
        loyalty_.LoyaltyAccounts(
            accounts="Price per kilogram must be greater than zero."
        )


@pytest.mark.xfail(strict=True)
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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = lambda *args, **kwargs: "Pn\x0bRTmvWH%iJX="
    var_3 = 469
    assert var_3 == 469
    var_4 = True
    assert var_4 is True
    var_1.redeem_points(
        email=var_2,
        requested_points=var_3,
        basket_value=var_2,
        checkout_successful=var_4,
    )


@pytest.mark.xfail(strict=True)
def test_52():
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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "#hAh\nc"
    assert var_2 == "#hAh\nc"
    var_1.update_membership_tier(email=var_2)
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
    var_0.register_customer(
        name=var_0,
        email=var_2,
        phone=complex(1071.87, -1280.181),
        password=-1997.46,
        confirm_password=var_2,
    )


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "&wf/U\\m1Y^"
    assert var_2 == "&wf/U\\m1Y^"
    var_3 = var_1.update_membership_tier(email=var_2)
    var_1.update_membership_tier(email=var_3)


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "&wf/U\\m1Y^"
    assert var_2 == "&wf/U\\m1Y^"
    var_1.update_membership_tier(email=var_2)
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
    var_8 = "#hAh\nc"
    assert var_8 == "#hAh\nc"
    var_7.update_membership_tier(email=var_8)
    var_1.update_membership_tier(email=var_6)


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "#hAh\nc"
    assert var_2 == "#hAh\nc"
    var_1.update_membership_tier(email=var_2)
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
    var_1.award_points(email=var_2, transaction="W!w{YrHy556kI0B@0h")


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "transaction_id.total.Basket pricing calculated..quantity"
    assert var_2 == "transaction_id.total.Basket pricing calculated..quantity"
    var_3 = var_1.redeem_points(
        email=var_2,
        requested_points="].R-zV",
        basket_value=250,
        checkout_successful=1.2,
    )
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
    var_6 = "&wf/U\\m1Y^"
    assert var_6 == "&wf/U\\m1Y^"
    var_5.update_membership_tier(email=var_6)
    var_8 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_8).__module__}.{type(var_8).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.customers == {}
    var_9 = loyalty_.LoyaltyAccounts(accounts=var_8)
    assert var_8.awarded_transactions == set()
    assert isinstance(var_9, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_9.accounts).__module__}.{type(var_9.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_9.awarded_transactions == set()
    var_10 = "#hAh\nc"
    assert var_10 == "#hAh\nc"
    var_9.update_membership_tier(email=var_10)
    var_9.award_points(email=var_6, transaction=var_3)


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "&wf/U\\m1Y^"
    assert var_2 == "&wf/U\\m1Y^"
    var_1.update_membership_tier(email=var_2)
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
    var_6 = "transaction_id.total.Basket pricing calculated..quantity"
    assert var_6 == "transaction_id.total.Basket pricing calculated..quantity"
    var_5.redeem_points(
        email=var_6,
        requested_points="].R-zV",
        basket_value=250,
        checkout_successful=1.2,
    )
    var_1.update_membership_tier(email=var_1)


def test_58():
    with pytest.raises(TypeError):
        loyalty_.LoyaltyAccounts(accounts=None)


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "&wf/U\\m1Y^"
    assert var_2 == "&wf/U\\m1Y^"
    var_1.update_membership_tier(email=var_2)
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
    var_6 = "#hAh\nc"
    assert var_6 == "#hAh\nc"
    var_5.update_membership_tier(email=var_6)
    var_8 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_8).__module__}.{type(var_8).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.customers == {}
    var_9 = loyalty_.LoyaltyAccounts(accounts=var_8)
    assert var_8.awarded_transactions == set()
    assert isinstance(var_9, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_9.accounts).__module__}.{type(var_9.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_9.awarded_transactions == set()
    with pytest.raises(TypeError):
        loyalty_.LoyaltyAccounts(accounts=[])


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "transaction_id.total.Basket pricing calculated..quantity"
    assert var_2 == "transaction_id.total.Basket pricing calculated..quantity"
    var_1.redeem_points(
        email=var_2,
        requested_points="].R-zV",
        basket_value=250,
        checkout_successful=1.2,
    )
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
    var_8 = "&wf/U\\m1Y^"
    assert var_8 == "&wf/U\\m1Y^"
    var_7.update_membership_tier(email=var_8)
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
    var_12 = "#hAh\nc"
    assert var_12 == "#hAh\nc"
    var_11.update_membership_tier(email=var_12)
    var_14 = -537.44
    assert var_14 == pytest.approx(-537.44, abs=0.01, rel=0.01)
    var_15 = True
    assert var_15 is True
    var_11.redeem_points(
        email=None,
        requested_points=1.2,
        basket_value=var_14,
        checkout_successful=var_15,
    )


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = var_1.award_points(email=b"\x86", transaction=var_1)
    var_1.award_points(email=complex(-2519.3, 917.3635961), transaction=var_2)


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "#hAh\nc"
    assert var_2 == "#hAh\nc"
    var_1.update_membership_tier(email=var_2)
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
    var_6 = "&wf/U\\m1Y^"
    assert var_6 == "&wf/U\\m1Y^"
    var_5.update_membership_tier(email=var_6)
    var_8 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_8).__module__}.{type(var_8).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.customers == {}
    var_9 = loyalty_.LoyaltyAccounts(accounts=var_8)
    assert var_8.awarded_transactions == set()
    assert isinstance(var_9, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_9.accounts).__module__}.{type(var_9.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_9.awarded_transactions == set()
    with pytest.raises(TypeError):
        loyalty_.LoyaltyAccounts(accounts=var_5)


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = -701.8
    assert var_2 == pytest.approx(-701.8, abs=0.01, rel=0.01)
    var_3 = repr
    var_1.redeem_points(
        email=".  promo_type available",
        requested_points=(),
        basket_value=var_2,
        checkout_successful=var_3,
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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_1.update_membership_tier(email=None)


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "&wf/U\\m1Y^"
    assert var_2 == "&wf/U\\m1Y^"
    var_1.update_membership_tier(email=var_2)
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
    var_6 = "#hAh\nc"
    assert var_6 == "#hAh\nc"
    var_5.update_membership_tier(email=var_6)
    var_8 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_8).__module__}.{type(var_8).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.customers == {}
    var_9 = loyalty_.LoyaltyAccounts(accounts=var_8)
    assert var_8.awarded_transactions == set()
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
    var_12 = "transaction_id.total.Basket pricing calculated..quantity"
    assert var_12 == "transaction_id.total.Basket pricing calculated..quantity"
    var_11.redeem_points(
        email=var_12,
        requested_points="].R-zV",
        basket_value=250,
        checkout_successful=1.2,
    )
    var_1.redeem_points(
        email={
            "5": -2741.01,
            "Age-restricted items have not been verified": "Invalid quantity for \nInsufficient unexpired loyalty points\nCVV must be 3 digits",
            "Receipt created": 0,
        },
        requested_points=var_5,
        basket_value=var_4,
        checkout_successful=var_12,
    )


@pytest.mark.xfail(strict=True)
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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "&wf/U\\m1Y^"
    assert var_2 == "&wf/U\\m1Y^"
    var_1.update_membership_tier(email=var_2)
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
    var_6 = "transaction_id.total.Basket pricing calculated..quantity"
    assert var_6 == "transaction_id.total.Basket pricing calculated..quantity"
    var_5.redeem_points(
        email=var_6,
        requested_points="].R-zV",
        basket_value=250,
        checkout_successful=1.2,
    )
    var_8 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_8).__module__}.{type(var_8).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.customers == {}
    var_9 = loyalty_.LoyaltyAccounts(accounts=var_8)
    assert var_8.awarded_transactions == set()
    assert isinstance(var_9, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_9.accounts).__module__}.{type(var_9.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_9.awarded_transactions == set()
    var_10 = "#hAh\nc"
    assert var_10 == "#hAh\nc"
    var_9.update_membership_tier(email=var_10)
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
    var_16 = "yDA1S\x0c|zx'&)E"
    assert var_16 == "yDA1S\x0c|zx'&)E"
    var_17 = var_15.update_membership_tier(email=var_16)
    var_15.award_points(email="&l8[>", transaction=var_17)
    var_15.award_points(
        email=complex(-1959.0848767, -2110.0), transaction=complex(738.530804, -367.593)
    )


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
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
    var_4 = "#hAh\nc"
    assert var_4 == "#hAh\nc"
    var_3.update_membership_tier(email=var_4)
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
    var_8 = "yDA1S\x0c|zx'&)E"
    assert var_8 == "yDA1S\x0c|zx'&)E"
    var_9 = var_7.update_membership_tier(email=var_8)
    var_7.award_points(email="&l8[>", transaction=var_9)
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
    var_13 = "&wf/U\\m1Y^"
    assert var_13 == "&wf/U\\m1Y^"
    var_12.update_membership_tier(email=var_13)
    var_15 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_15).__module__}.{type(var_15).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_15.customers == {}
    var_16 = loyalty_.LoyaltyAccounts(accounts=var_15)
    assert var_15.awarded_transactions == set()
    assert isinstance(var_16, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_16.accounts).__module__}.{type(var_16.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_16.awarded_transactions == set()
    var_17 = "#hAh\nc"
    assert var_17 == "#hAh\nc"
    var_16.update_membership_tier(email=var_17)
    var_19 = loyalty_.LoyaltyAccounts(accounts=var_15)
    assert isinstance(var_19, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_19.accounts).__module__}.{type(var_19.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_19.awarded_transactions == set()
    var_20 = 2294
    assert var_20 == 2294
    var_21 = 352.95
    assert var_21 == pytest.approx(352.95, abs=0.01, rel=0.01)
    var_22 = loyalty_.LoyaltyAccounts
    var_12.redeem_points(
        email=(),
        requested_points=var_20,
        basket_value=var_21,
        checkout_successful=var_22,
    )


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "yDA1S\x0c|zx'&)E"
    assert var_2 == "yDA1S\x0c|zx'&)E"
    var_3 = var_1.update_membership_tier(email=var_2)
    var_1.award_points(email="&l8[>", transaction=var_3)
    var_5 = int
    with pytest.raises(TypeError):
        loyalty_.LoyaltyAccounts(accounts=var_5)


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "&wf/U\\m1Y^"
    assert var_2 == "&wf/U\\m1Y^"
    var_1.update_membership_tier(email=var_2)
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
    var_6 = "#hAh\nc"
    assert var_6 == "#hAh\nc"
    var_5.update_membership_tier(email=var_6)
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
    var_11 = "#hAh\nc"
    assert var_11 == "#hAh\nc"
    var_10.update_membership_tier(email=var_11)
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
    var_15 = "yDA1S\x0c|zx'&)E"
    assert var_15 == "yDA1S\x0c|zx'&)E"
    var_16 = var_14.update_membership_tier(email=var_15)
    var_14.award_points(email="&l8[>", transaction=var_16)
    var_14.award_points(email=var_14, transaction=b".")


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "&wf/U\\m1Y^"
    assert var_2 == "&wf/U\\m1Y^"
    var_1.update_membership_tier(email=var_2)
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
    var_6 = "#hAh\nc"
    assert var_6 == "#hAh\nc"
    var_5.update_membership_tier(email=var_6)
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
    var_11 = "transaction_id.total.Basket pricing calculated..quantity"
    assert var_11 == "transaction_id.total.Basket pricing calculated..quantity"
    var_10.redeem_points(
        email=var_11,
        requested_points="].R-zV",
        basket_value=250,
        checkout_successful=1.2,
    )
    with pytest.raises(TypeError):
        loyalty_.LoyaltyAccounts(accounts=var_11)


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "\nw]D+WQn3WxoN8Jcf3I"
    assert var_2 == "\nw]D+WQn3WxoN8Jcf3I"
    var_1.update_membership_tier(email=var_2)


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "#hAh\nc"
    assert var_2 == "#hAh\nc"
    var_1.update_membership_tier(email=var_2)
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
    var_6 = "yDA1S\x0c|zx'&)E"
    assert var_6 == "yDA1S\x0c|zx'&)E"
    var_7 = var_5.update_membership_tier(email=var_6)
    var_5.award_points(email="&l8[>", transaction=var_7)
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
    var_11 = "&wf/U\\m1Y^"
    assert var_11 == "&wf/U\\m1Y^"
    var_10.update_membership_tier(email=var_11)
    var_5.update_membership_tier(email=var_1)


def test_73():
    with pytest.raises(TypeError):
        loyalty_.LoyaltyAccounts(accounts=None)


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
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
    var_4 = "#hAh\nc"
    assert var_4 == "#hAh\nc"
    var_3.update_membership_tier(email=var_4)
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
    var_8 = "&wf/U\\m1Y^"
    assert var_8 == "&wf/U\\m1Y^"
    var_7.update_membership_tier(email=var_8)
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
    var_12 = "yDA1S\x0c|zx'&)E"
    assert var_12 == "yDA1S\x0c|zx'&)E"
    var_13 = var_11.update_membership_tier(email=var_12)
    var_11.award_points(email="&l8[>", transaction=var_13)
    var_15 = loyalty_.LoyaltyAccounts
    var_11.award_points(email=var_3, transaction=var_15)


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "&wf/U\\m1Y^"
    assert var_2 == "&wf/U\\m1Y^"
    var_1.update_membership_tier(email=var_2)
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
    var_6 = "#hAh\nc"
    assert var_6 == "#hAh\nc"
    var_5.update_membership_tier(email=var_6)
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
    var_11 = "#hAh\nc"
    assert var_11 == "#hAh\nc"
    var_10.update_membership_tier(email=var_11)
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
    var_15 = "transaction_id.total.Basket pricing calculated..quantity"
    assert var_15 == "transaction_id.total.Basket pricing calculated..quantity"
    var_14.redeem_points(
        email=var_15,
        requested_points="].R-zV",
        basket_value=250,
        checkout_successful=1.2,
    )
    var_0.login_customer(email=True, password=-247)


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "&wf/U\\m1Y^"
    assert var_2 == "&wf/U\\m1Y^"
    var_1.update_membership_tier(email=var_2)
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
    var_6 = "#hAh\nc"
    assert var_6 == "#hAh\nc"
    var_5.update_membership_tier(email=var_6)
    var_8 = loyalty_.LoyaltyAccounts(accounts=var_4)
    assert isinstance(var_8, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_8.accounts).__module__}.{type(var_8.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.awarded_transactions == set()
    var_1.update_membership_tier(email=var_6)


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "yDA1S\x0c|zx'&)E"
    assert var_2 == "yDA1S\x0c|zx'&)E"
    var_3 = var_1.update_membership_tier(email=var_2)
    var_1.award_points(email="&l8[>", transaction=var_3)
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
    var_7 = "transaction_id.total.Basket pricing calculated..quantity"
    assert var_7 == "transaction_id.total.Basket pricing calculated..quantity"
    var_6.redeem_points(
        email=var_7,
        requested_points="].R-zV",
        basket_value=250,
        checkout_successful=1.2,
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
    var_13 = "&wf/U\\m1Y^"
    assert var_13 == "&wf/U\\m1Y^"
    var_12.update_membership_tier(email=var_13)
    var_15 = "(2:;\x0cYuz5;F"
    assert var_15 == "(2:;\x0cYuz5;F"
    var_12.update_membership_tier(email=var_15)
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
    var_19 = "#hAh\nc"
    assert var_19 == "#hAh\nc"
    var_18.update_membership_tier(email=var_19)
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
    var_23 = "&wf/U\\m1Y^"
    assert var_23 == "&wf/U\\m1Y^"
    var_22.update_membership_tier(email=var_23)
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
    var_27 = "#hAh\nc"
    assert var_27 == "#hAh\nc"
    var_26.update_membership_tier(email=var_27)
    var_29 = loyalty_.LoyaltyAccounts(accounts=var_25)
    assert isinstance(var_29, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_29.accounts).__module__}.{type(var_29.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_29.awarded_transactions == set()
    var_30 = lambda *args, **kwargs: 2463
    var_31 = -2258.86
    assert var_31 == pytest.approx(-2258.86, abs=0.01, rel=0.01)
    var_32 = True
    assert var_32 is True
    var_22.redeem_points(
        email=var_5,
        requested_points=var_30,
        basket_value=var_31,
        checkout_successful=var_32,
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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "&wf/U\\m1Y^"
    assert var_2 == "&wf/U\\m1Y^"
    var_1.update_membership_tier(email=var_2)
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
    var_8 = "&wf/U\\m1Y^"
    assert var_8 == "&wf/U\\m1Y^"
    var_7.update_membership_tier(email=var_8)
    var_10 = "(2:;\x0cYuz5;F"
    assert var_10 == "(2:;\x0cYuz5;F"
    var_7.update_membership_tier(email=var_10)
    var_12 = -2295
    assert var_12 == -2295
    var_13 = -1576.36
    assert var_13 == pytest.approx(-1576.36, abs=0.01, rel=0.01)
    var_5.redeem_points(
        email=var_8,
        requested_points=var_12,
        basket_value=var_13,
        checkout_successful=[],
    )


def test_79():
    with pytest.raises(TypeError):
        loyalty_.LoyaltyAccounts(accounts=set())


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "yDA1S\x0c|zx'&)E"
    assert var_2 == "yDA1S\x0c|zx'&)E"
    var_3 = var_1.update_membership_tier(email=var_2)
    var_1.award_points(email="&l8[>", transaction=var_3)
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
    var_7 = "&wf/U\\m1Y^"
    assert var_7 == "&wf/U\\m1Y^"
    var_6.update_membership_tier(email=var_7)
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
    var_11 = "transaction_id.total.Basket pricing calculated..quantity"
    assert var_11 == "transaction_id.total.Basket pricing calculated..quantity"
    var_10.redeem_points(
        email=var_11,
        requested_points="].R-zV",
        basket_value=250,
        checkout_successful=1.2,
    )
    var_1.update_membership_tier(email=[1944.35])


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "&wf/U\\m1Y^"
    assert var_2 == "&wf/U\\m1Y^"
    var_1.update_membership_tier(email=var_2)
    var_4 = 'zs1"J$Hb9'
    assert var_4 == 'zs1"J$Hb9'
    var_1.update_membership_tier(email=var_4)
    var_6 = float
    with pytest.raises(TypeError):
        loyalty_.LoyaltyAccounts(accounts=var_6)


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "transaction_id.total.Basket pricing calculated..quantity"
    assert var_2 == "transaction_id.total.Basket pricing calculated..quantity"
    var_1.redeem_points(
        email=var_2,
        requested_points="].R-zV",
        basket_value=250,
        checkout_successful=1.2,
    )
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
    var_8 = "&wf/U\\m1Y^"
    assert var_8 == "&wf/U\\m1Y^"
    var_7.update_membership_tier(email=var_8)
    var_10 = 'zs1"J$Hb9'
    assert var_10 == 'zs1"J$Hb9'
    var_7.update_membership_tier(email=var_10)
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
    var_14 = "&wf/U\\m1Y^"
    assert var_14 == "&wf/U\\m1Y^"
    var_13.update_membership_tier(email=var_14)
    var_16 = "(2:;\x0cYuz5;F"
    assert var_16 == "(2:;\x0cYuz5;F"
    var_13.update_membership_tier(email=var_16)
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
    var_20 = "yDA1S\x0c|zx'&)E"
    assert var_20 == "yDA1S\x0c|zx'&)E"
    var_21 = var_19.update_membership_tier(email=var_20)
    var_19.award_points(email="&l8[>", transaction=var_21)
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
    var_25 = "#hAh\nc"
    assert var_25 == "#hAh\nc"
    var_24.update_membership_tier(email=var_25)
    var_27 = int
    with pytest.raises(TypeError):
        loyalty_.LoyaltyAccounts(accounts=var_27)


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "#hAh\nc"
    assert var_2 == "#hAh\nc"
    var_1.update_membership_tier(email=var_2)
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
    var_6 = "transaction_id.total.Basket pricing calculated..quantity"
    assert var_6 == "transaction_id.total.Basket pricing calculated..quantity"
    var_5.redeem_points(
        email=var_6,
        requested_points="].R-zV",
        basket_value=250,
        checkout_successful=1.2,
    )
    var_8 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_8).__module__}.{type(var_8).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.customers == {}
    var_9 = loyalty_.LoyaltyAccounts(accounts=var_8)
    assert var_8.awarded_transactions == set()
    assert isinstance(var_9, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_9.accounts).__module__}.{type(var_9.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_9.awarded_transactions == set()
    var_10 = "&wf/U\\m1Y^"
    assert var_10 == "&wf/U\\m1Y^"
    var_9.update_membership_tier(email=var_10)
    var_12 = 'zs1"J$Hb9'
    assert var_12 == 'zs1"J$Hb9'
    var_9.update_membership_tier(email=var_12)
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
    var_16 = "&wf/U\\m1Y^"
    assert var_16 == "&wf/U\\m1Y^"
    var_15.update_membership_tier(email=var_16)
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
    var_20 = "#hAh\nc"
    assert var_20 == "#hAh\nc"
    var_19.update_membership_tier(email=var_20)
    var_22 = loyalty_.LoyaltyAccounts(accounts=var_18)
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
    var_25 = "&wf/U\\m1Y^"
    assert var_25 == "&wf/U\\m1Y^"
    var_24.update_membership_tier(email=var_25)
    var_27 = "(2:;\x0cYuz5;F"
    assert var_27 == "(2:;\x0cYuz5;F"
    var_24.update_membership_tier(email=var_27)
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
    var_31 = "yDA1S\x0c|zx'&)E"
    assert var_31 == "yDA1S\x0c|zx'&)E"
    var_32 = var_30.update_membership_tier(email=var_31)
    var_30.award_points(email="&l8[>", transaction=var_32)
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
    var_36 = "&wf/U\\m1Y^"
    assert var_36 == "&wf/U\\m1Y^"
    var_35.update_membership_tier(email=var_36)
    var_38 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_38).__module__}.{type(var_38).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_38.customers == {}
    var_39 = loyalty_.LoyaltyAccounts(accounts=var_38)
    assert var_38.awarded_transactions == set()
    assert isinstance(var_39, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_39.accounts).__module__}.{type(var_39.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_39.awarded_transactions == set()
    var_1.update_membership_tier(email=var_34)


def test_84():
    with pytest.raises(TypeError):
        loyalty_.LoyaltyAccounts(accounts={-1, True, "q,[EpR$#f*d_"})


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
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
    var_4 = "&wf/U\\m1Y^"
    assert var_4 == "&wf/U\\m1Y^"
    var_3.update_membership_tier(email=var_4)
    var_6 = "(2:;\x0cYuz5;F"
    assert var_6 == "(2:;\x0cYuz5;F"
    var_3.update_membership_tier(email=var_6)
    var_8 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_8).__module__}.{type(var_8).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.customers == {}
    var_9 = loyalty_.LoyaltyAccounts(accounts=var_8)
    assert var_8.awarded_transactions == set()
    assert isinstance(var_9, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_9.accounts).__module__}.{type(var_9.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_9.awarded_transactions == set()
    var_10 = "transaction_id.total.Basket pricing calculated..quantity"
    assert var_10 == "transaction_id.total.Basket pricing calculated..quantity"
    var_9.redeem_points(
        email=var_10,
        requested_points="].R-zV",
        basket_value=250,
        checkout_successful=1.2,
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
    var_14 = "yDA1S\x0c|zx'&)E"
    assert var_14 == "yDA1S\x0c|zx'&)E"
    var_15 = var_13.update_membership_tier(email=var_14)
    var_13.award_points(email="&l8[>", transaction=var_15)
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
    var_19 = "&wf/U\\m1Y^"
    assert var_19 == "&wf/U\\m1Y^"
    var_18.update_membership_tier(email=var_19)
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
    var_23 = "#hAh\nc"
    assert var_23 == "#hAh\nc"
    var_22.update_membership_tier(email=var_23)
    var_25 = loyalty_.LoyaltyAccounts(accounts=var_21)
    assert isinstance(var_25, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_25.accounts).__module__}.{type(var_25.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_25.awarded_transactions == set()
    var_13.award_points(email=var_6, transaction=True)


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "&wf/U\\m1Y^"
    assert var_2 == "&wf/U\\m1Y^"
    var_1.update_membership_tier(email=var_2)
    var_4 = "(2:;\x0cYuz5;F"
    assert var_4 == "(2:;\x0cYuz5;F"
    var_1.update_membership_tier(email=var_4)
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
    var_8 = "yDA1S\x0c|zx'&)E"
    assert var_8 == "yDA1S\x0c|zx'&)E"
    var_9 = var_7.update_membership_tier(email=var_8)
    var_7.award_points(email="&l8[>", transaction=var_9)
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
    with pytest.raises(TypeError):
        loyalty_.LoyaltyAccounts(accounts=var_12)


@pytest.mark.xfail(strict=True)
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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "&wf/U\\m1Y^"
    assert var_2 == "&wf/U\\m1Y^"
    var_1.update_membership_tier(email=var_2)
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
    var_6 = "#hAh\nc"
    assert var_6 == "#hAh\nc"
    var_5.update_membership_tier(email=var_6)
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
    var_11 = "transaction_id.total.Basket pricing calculated..quantity"
    assert var_11 == "transaction_id.total.Basket pricing calculated..quantity"
    var_10.redeem_points(
        email=var_11,
        requested_points="].R-zV",
        basket_value=250,
        checkout_successful=1.2,
    )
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
    var_15 = "#hAh\nc"
    assert var_15 == "#hAh\nc"
    var_14.update_membership_tier(email=var_15)
    var_17 = bytes
    var_5.redeem_points(
        email=var_17,
        requested_points=var_0,
        basket_value=b"\x9d\xcd\xa30\xbe\xd3\x8a\x8a\x0fV\x83\x8d",
        checkout_successful=var_17,
    )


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "#hAh\nc"
    assert var_2 == "#hAh\nc"
    var_1.update_membership_tier(email=var_2)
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
    var_6 = "&wf/U\\m1Y^"
    assert var_6 == "&wf/U\\m1Y^"
    var_7 = var_5.update_membership_tier(email=var_6)
    var_8 = "(2:;\x0cYuz5;F"
    assert var_8 == "(2:;\x0cYuz5;F"
    var_5.update_membership_tier(email=var_8)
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
    var_12 = "&wf/U\\m1Y^"
    assert var_12 == "&wf/U\\m1Y^"
    var_11.update_membership_tier(email=var_12)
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
    var_1.update_membership_tier(email=var_7)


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "&wf/U\\m1Y^"
    assert var_2 == "&wf/U\\m1Y^"
    var_1.update_membership_tier(email=var_2)
    var_4 = "(2:;\x0cYuz5;F"
    assert var_4 == "(2:;\x0cYuz5;F"
    var_1.update_membership_tier(email=var_4)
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
    var_8 = "transaction_id.total.Basket pricing calculated..quantity"
    assert var_8 == "transaction_id.total.Basket pricing calculated..quantity"
    var_9 = var_7.redeem_points(
        email=var_8,
        requested_points="].R-zV",
        basket_value=250,
        checkout_successful=1.2,
    )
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
    var_12 = "&wf/U\\m1Y^"
    assert var_12 == "&wf/U\\m1Y^"
    var_11.update_membership_tier(email=var_12)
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
    var_16 = "#hAh\nc"
    assert var_16 == "#hAh\nc"
    var_15.update_membership_tier(email=var_16)
    var_18 = loyalty_.LoyaltyAccounts(accounts=var_14)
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
    assert var_19.awarded_transactions == set()
    assert isinstance(var_20, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_20.accounts).__module__}.{type(var_20.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_20.awarded_transactions == set()
    var_21 = "&wf/U\\m1Y^"
    assert var_21 == "&wf/U\\m1Y^"
    var_20.update_membership_tier(email=var_21)
    var_23 = 'zs1"J$Hb9'
    assert var_23 == 'zs1"J$Hb9'
    var_20.update_membership_tier(email=var_23)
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
    var_27 = "&wf/U\\m1Y^"
    assert var_27 == "&wf/U\\m1Y^"
    var_26.update_membership_tier(email=var_27)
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
    var_31 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_31).__module__}.{type(var_31).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_31.customers == {}
    var_32 = loyalty_.LoyaltyAccounts(accounts=var_31)
    assert var_31.awarded_transactions == set()
    assert isinstance(var_32, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_32.accounts).__module__}.{type(var_32.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_32.awarded_transactions == set()
    var_33 = "yDA1S\x0c|zx'&)E"
    assert var_33 == "yDA1S\x0c|zx'&)E"
    var_34 = var_32.update_membership_tier(email=var_33)
    var_32.award_points(email="&l8[>", transaction=var_34)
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
    var_38 = "tUAK"
    assert var_38 == "tUAK"
    var_37.update_membership_tier(email=var_38)
    var_40 = 234.28
    assert var_40 == pytest.approx(234.28, abs=0.01, rel=0.01)
    var_26.redeem_points(
        email=var_9,
        requested_points=["^l\tv&\x0cC{ 2}Wp7QlM#", -83.95, 1.2],
        basket_value=var_40,
        checkout_successful=-184.56,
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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "transaction_id.total.Basket pricing calculated..quantity"
    assert var_2 == "transaction_id.total.Basket pricing calculated..quantity"
    var_1.redeem_points(
        email=var_2,
        requested_points="].R-zV",
        basket_value=250,
        checkout_successful=1.2,
    )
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
    var_8 = "&wf/U\\m1Y^"
    assert var_8 == "&wf/U\\m1Y^"
    var_7.update_membership_tier(email=var_8)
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
    var_12 = "#hAh\nc"
    assert var_12 == "#hAh\nc"
    var_11.update_membership_tier(email=var_12)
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
    assert var_15.awarded_transactions == set()
    assert isinstance(var_16, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_16.accounts).__module__}.{type(var_16.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_16.awarded_transactions == set()
    var_17 = "tUAK"
    assert var_17 == "tUAK"
    var_16.update_membership_tier(email=var_17)
    var_16.update_membership_tier(email={})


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "tUAK"
    assert var_2 == "tUAK"
    var_1.update_membership_tier(email=var_2)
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
    var_6 = "&wf/U\\m1Y^"
    assert var_6 == "&wf/U\\m1Y^"
    var_5.update_membership_tier(email=var_6)
    var_8 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_8).__module__}.{type(var_8).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_8.customers == {}
    var_9 = loyalty_.LoyaltyAccounts(accounts=var_8)
    assert var_8.awarded_transactions == set()
    assert isinstance(var_9, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_9.accounts).__module__}.{type(var_9.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_9.awarded_transactions == set()
    var_10 = "#hAh\nc"
    assert var_10 == "#hAh\nc"
    var_9.update_membership_tier(email=var_10)
    var_12 = loyalty_.LoyaltyAccounts(accounts=var_8)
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
    var_15 = "#hAh\nc"
    assert var_15 == "#hAh\nc"
    var_14.update_membership_tier(email=var_15)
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
    var_19 = "&wf/U\\m1Y^"
    assert var_19 == "&wf/U\\m1Y^"
    var_18.update_membership_tier(email=var_19)
    var_21 = 'zs1"J$Hb9'
    assert var_21 == 'zs1"J$Hb9'
    var_18.update_membership_tier(email=var_21)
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
    var_25 = "transaction_id.total.Basket pricing calculated..quantity"
    assert var_25 == "transaction_id.total.Basket pricing calculated..quantity"
    var_24.redeem_points(
        email=var_25,
        requested_points="].R-zV",
        basket_value=250,
        checkout_successful=1.2,
    )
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
    var_31 = "&wf/U\\m1Y^"
    assert var_31 == "&wf/U\\m1Y^"
    var_30.update_membership_tier(email=var_31)
    var_33 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_33).__module__}.{type(var_33).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_33.customers == {}
    var_34 = loyalty_.LoyaltyAccounts(accounts=var_33)
    assert var_33.awarded_transactions == set()
    assert isinstance(var_34, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_34.accounts).__module__}.{type(var_34.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_34.awarded_transactions == set()
    var_35 = "yDA1S\x0c|zx'&)E"
    assert var_35 == "yDA1S\x0c|zx'&)E"
    var_36 = var_34.update_membership_tier(email=var_35)
    var_34.award_points(email="&l8[>", transaction=var_36)
    var_38 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_38).__module__}.{type(var_38).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_38.customers == {}
    var_39 = loyalty_.LoyaltyAccounts(accounts=var_38)
    assert var_38.awarded_transactions == set()
    assert isinstance(var_39, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_39.accounts).__module__}.{type(var_39.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_39.awarded_transactions == set()
    var_40 = "&wf/U\\m1Y^"
    assert var_40 == "&wf/U\\m1Y^"
    var_39.update_membership_tier(email=var_40)
    var_42 = "(2:;\x0cYuz5;F"
    assert var_42 == "(2:;\x0cYuz5;F"
    var_39.update_membership_tier(email=var_42)
    var_14.award_points(email=-1695.14, transaction=var_21)


def test_92():
    with pytest.raises(TypeError):
        loyalty_.LoyaltyAccounts(accounts=False)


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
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
    var_4 = "yDA1S\x0c|zx'&)E"
    assert var_4 == "yDA1S\x0c|zx'&)E"
    var_5 = var_3.update_membership_tier(email=var_4)
    var_3.award_points(email="&l8[>", transaction=var_5)
    var_3.award_points(email={}, transaction=b"\xb3\x06\xc4,")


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "&wf/U\\m1Y^"
    assert var_2 == "&wf/U\\m1Y^"
    var_1.update_membership_tier(email=var_2)
    var_4 = "(2:;\x0cYuz5;F"
    assert var_4 == "(2:;\x0cYuz5;F"
    var_1.update_membership_tier(email=var_4)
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
    var_8 = "&wf/U\\m1Y^"
    assert var_8 == "&wf/U\\m1Y^"
    var_7.update_membership_tier(email=var_8)
    var_10 = 'zs1"J$Hb9'
    assert var_10 == 'zs1"J$Hb9'
    var_7.update_membership_tier(email=var_10)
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
    var_14 = "#hAh\nc"
    assert var_14 == "#hAh\nc"
    var_13.update_membership_tier(email=var_14)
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
    var_20 = "yDA1S\x0c|zx'&)E"
    assert var_20 == "yDA1S\x0c|zx'&)E"
    var_21 = var_19.update_membership_tier(email=var_20)
    var_19.award_points(email="&l8[>", transaction=var_21)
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
    var_25 = "transaction_id.total.Basket pricing calculated..quantity"
    assert var_25 == "transaction_id.total.Basket pricing calculated..quantity"
    var_24.redeem_points(
        email=var_25,
        requested_points="].R-zV",
        basket_value=250,
        checkout_successful=1.2,
    )
    with pytest.raises(TypeError):
        loyalty_.LoyaltyAccounts(accounts={})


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "yDA1S\x0c|zx'&)E"
    assert var_2 == "yDA1S\x0c|zx'&)E"
    var_3 = var_1.update_membership_tier(email=var_2)
    var_1.award_points(email="&l8[>", transaction=var_3)
    with pytest.raises(TypeError):
        loyalty_.LoyaltyAccounts(accounts=None)


@pytest.mark.xfail(strict=True)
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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "&wf/U\\m1Y^"
    assert var_2 == "&wf/U\\m1Y^"
    var_1.update_membership_tier(email=var_2)
    var_4 = "(2:;\x0cYuz5;F"
    assert var_4 == "(2:;\x0cYuz5;F"
    var_1.update_membership_tier(email=var_4)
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
    var_8 = "o|7HhE[\tz!Z:Gy?9W\nk"
    assert var_8 == "o|7HhE[\tz!Z:Gy?9W\nk"
    var_7.award_points(email=var_8, transaction=var_8)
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
    var_12 = "&wf/U\\m1Y^"
    assert var_12 == "&wf/U\\m1Y^"
    var_11.update_membership_tier(email=var_12)
    var_14 = 'zs1"J$Hb9'
    assert var_14 == 'zs1"J$Hb9'
    var_11.update_membership_tier(email=var_14)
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
    var_18 = "&wf/U\\m1Y^"
    assert var_18 == "&wf/U\\m1Y^"
    var_17.update_membership_tier(email=var_18)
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
    var_22 = "#hAh\nc"
    assert var_22 == "#hAh\nc"
    var_21.update_membership_tier(email=var_22)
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
    var_27 = "&wf/U\\m1Y^"
    assert var_27 == "&wf/U\\m1Y^"
    var_26.update_membership_tier(email=var_27)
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
    var_31 = "tUAK"
    assert var_31 == "tUAK"
    var_30.update_membership_tier(email=var_31)
    var_33 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_33).__module__}.{type(var_33).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_33.customers == {}
    var_34 = loyalty_.LoyaltyAccounts(accounts=var_33)
    assert var_33.awarded_transactions == set()
    assert isinstance(var_34, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_34.accounts).__module__}.{type(var_34.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_34.awarded_transactions == set()
    var_35 = "#hAh\nc"
    assert var_35 == "#hAh\nc"
    var_34.update_membership_tier(email=var_35)
    var_37 = lambda *args, **kwargs: False
    var_38 = -382
    assert var_38 == -382
    var_39 = -3072.6
    assert var_39 == pytest.approx(-3072.6, abs=0.01, rel=0.01)
    var_17.redeem_points(
        email=var_37,
        requested_points=var_38,
        basket_value=var_39,
        checkout_successful=var_39,
    )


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "yDA1S\x0c|zx'&)E"
    assert var_2 == "yDA1S\x0c|zx'&)E"
    var_3 = var_1.update_membership_tier(email=var_2)
    var_1.award_points(email="&l8[>", transaction=var_3)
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
    var_7 = "o|7HhE[\tz!Z:Gy?9W\nk"
    assert var_7 == "o|7HhE[\tz!Z:Gy?9W\nk"
    var_6.award_points(email=var_7, transaction=var_7)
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
    var_11 = "#hAh\nc"
    assert var_11 == "#hAh\nc"
    var_10.update_membership_tier(email=var_11)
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
    var_15 = "transaction_id.total.Basket pricing calculated..quantity"
    assert var_15 == "transaction_id.total.Basket pricing calculated..quantity"
    var_14.redeem_points(
        email=var_15,
        requested_points="].R-zV",
        basket_value=250,
        checkout_successful=1.2,
    )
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
    var_19 = "&wf/U\\m1Y^"
    assert var_19 == "&wf/U\\m1Y^"
    var_18.update_membership_tier(email=var_19)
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
    var_23 = "#hAh\nc"
    assert var_23 == "#hAh\nc"
    var_22.update_membership_tier(email=var_23)
    var_25 = loyalty_.LoyaltyAccounts(accounts=var_21)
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
    assert var_26.awarded_transactions == set()
    assert isinstance(var_27, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_27.accounts).__module__}.{type(var_27.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_27.awarded_transactions == set()
    var_28 = "&wf/U\\m1Y^"
    assert var_28 == "&wf/U\\m1Y^"
    var_27.update_membership_tier(email=var_28)
    var_30 = 'zs1"J$Hb9'
    assert var_30 == 'zs1"J$Hb9'
    var_27.update_membership_tier(email=var_30)
    with pytest.raises(TypeError):
        loyalty_.LoyaltyAccounts(
            accounts=b"[\n\xf1].WD|{\xc1\xea\xe1\xf2k\x00\xcf\xa5\xc5<"
        )


@pytest.mark.xfail(strict=True)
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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "yDA1S\x0c|zx'&)E"
    assert var_2 == "yDA1S\x0c|zx'&)E"
    var_3 = var_1.update_membership_tier(email=var_2)
    var_1.award_points(email="&l8[>", transaction=var_3)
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
    var_7 = "&wf/U\\m1Y^"
    assert var_7 == "&wf/U\\m1Y^"
    var_6.update_membership_tier(email=var_7)
    var_9 = "(2:;\x0cYuz5;F"
    assert var_9 == "(2:;\x0cYuz5;F"
    var_6.update_membership_tier(email=var_9)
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
    var_13 = "&wf/U\\m1Y^"
    assert var_13 == "&wf/U\\m1Y^"
    var_12.update_membership_tier(email=var_13)
    var_15 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_15).__module__}.{type(var_15).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_15.customers == {}
    var_16 = loyalty_.LoyaltyAccounts(accounts=var_15)
    assert var_15.awarded_transactions == set()
    assert isinstance(var_16, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_16.accounts).__module__}.{type(var_16.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_16.awarded_transactions == set()
    var_17 = "#hAh\nc"
    assert var_17 == "#hAh\nc"
    var_16.update_membership_tier(email=var_17)
    var_19 = loyalty_.LoyaltyAccounts(accounts=var_15)
    assert isinstance(var_19, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_19.accounts).__module__}.{type(var_19.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_19.awarded_transactions == set()
    var_6.update_membership_tier(email=0)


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
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "yDA1S\x0c|zx'&)E"
    assert var_2 == "yDA1S\x0c|zx'&)E"
    var_3 = var_1.update_membership_tier(email=var_2)
    var_1.award_points(email="&l8[>", transaction=var_3)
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
    var_7 = "&wf/U\\m1Y^"
    assert var_7 == "&wf/U\\m1Y^"
    var_6.update_membership_tier(email=var_7)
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
    var_11 = "transaction_id.total.Basket pricing calculated..quantity"
    assert var_11 == "transaction_id.total.Basket pricing calculated..quantity"
    var_10.redeem_points(
        email=var_11,
        requested_points="].R-zV",
        basket_value=250,
        checkout_successful=1.2,
    )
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
    var_15 = "&wf/U\\m1Y^"
    assert var_15 == "&wf/U\\m1Y^"
    var_14.update_membership_tier(email=var_15)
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
    var_19 = "#hAh\nc"
    assert var_19 == "#hAh\nc"
    var_18.update_membership_tier(email=var_19)
    var_21 = loyalty_.LoyaltyAccounts(accounts=var_17)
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
    var_24 = "tUAK"
    assert var_24 == "tUAK"
    var_23.update_membership_tier(email=var_24)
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
    var_28 = "&wf/U\\m1Y^"
    assert var_28 == "&wf/U\\m1Y^"
    var_27.update_membership_tier(email=var_28)
    var_30 = 'zs1"J$Hb9'
    assert var_30 == 'zs1"J$Hb9'
    var_27.update_membership_tier(email=var_30)
    var_32 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_32).__module__}.{type(var_32).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_32.customers == {}
    var_33 = loyalty_.LoyaltyAccounts(accounts=var_32)
    assert var_32.awarded_transactions == set()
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
    assert var_34.awarded_transactions == set()
    assert isinstance(var_35, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_35.accounts).__module__}.{type(var_35.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_35.awarded_transactions == set()
    var_36 = "&wf/U\\m1Y^"
    assert var_36 == "&wf/U\\m1Y^"
    var_35.update_membership_tier(email=var_36)
    var_38 = "(2:;\x0cYuz5;F"
    assert var_38 == "(2:;\x0cYuz5;F"
    var_35.update_membership_tier(email=var_38)
    var_40 = loyalty_.CustomerAccounts()
    assert (
        f"{type(var_40).__module__}.{type(var_40).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_40.customers == {}
    var_41 = loyalty_.LoyaltyAccounts(accounts=var_40)
    assert var_40.awarded_transactions == set()
    assert isinstance(var_41, loyalty_.LoyaltyAccounts)
    assert (
        f"{type(var_41.accounts).__module__}.{type(var_41.accounts).__qualname__}"
        == "source.accounts.customers.CustomerAccounts"
    )
    assert var_41.awarded_transactions == set()
    var_42 = "o|7HhE[\tz!Z:Gy?9W\nk"
    assert var_42 == "o|7HhE[\tz!Z:Gy?9W\nk"
    var_41.award_points(email=var_42, transaction=var_42)
    var_44 = lambda *args, **kwargs: 2170
    var_33.award_points(email=var_44, transaction=-978)
