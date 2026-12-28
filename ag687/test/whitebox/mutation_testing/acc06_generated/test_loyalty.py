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
    assert var_0.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "#hAh\nc"
    var_1.update_membership_tier(email=var_2)


def test_1():
    var_0 = loyalty_.CustomerAccounts()
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "transaction_id.total.Basket pricing calculated..quantity"
    var_1.redeem_points(
        email=var_2,
        requested_points="].R-zV",
        basket_value=250,
        checkout_successful=1.2,
    )


def test_2():
    var_0 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }


def test_3():
    var_0 = loyalty_.CustomerAccounts()
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "&wf/U\\m1Y^"
    var_1.update_membership_tier(email=var_2)


def test_4():
    var_0 = loyalty_.CustomerAccounts()
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "#hAh\nc"
    var_1.update_membership_tier(email=var_2)
    var_4 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_4)
    var_8 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_8)
    var_10 = loyalty_.CustomerAccounts()
    var_11 = loyalty_.LoyaltyAccounts(accounts=var_10)
    var_12 = "transaction_id.total.Basket pricing calculated..quantity"
    var_11.redeem_points(
        email=var_12,
        requested_points="].R-zV",
        basket_value=250,
        checkout_successful=1.2,
    )
    loyalty_.LoyaltyAccounts(accounts=var_4)


def test_5():
    var_0 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = loyalty_.CustomerAccounts()
    var_3 = loyalty_.LoyaltyAccounts(accounts=var_2)
    var_4 = "transaction_id.total.Basket pricing calculated..quantity"
    var_3.redeem_points(
        email=var_4,
        requested_points="].R-zV",
        basket_value=250,
        checkout_successful=1.2,
    )
    var_6 = loyalty_.CustomerAccounts()
    var_7 = loyalty_.LoyaltyAccounts(accounts=var_6)
    var_8 = "&wf/U\\m1Y^"
    var_7.update_membership_tier(email=var_8)
    loyalty_.LoyaltyAccounts(accounts=var_0)


def test_6():
    var_0 = loyalty_.CustomerAccounts()
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "&wf/U\\m1Y^"
    var_1.update_membership_tier(email=var_2)
    var_4 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_4)
    var_8 = loyalty_.CustomerAccounts()
    var_9 = loyalty_.LoyaltyAccounts(accounts=var_8)
    var_10 = "transaction_id.total.Basket pricing calculated..quantity"
    var_9.redeem_points(
        email=var_10,
        requested_points="].R-zV",
        basket_value=250,
        checkout_successful=1.2,
    )
    var_12 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_12)
    loyalty_.LoyaltyAccounts(accounts=var_8)


def test_7():
    var_0 = loyalty_.CustomerAccounts()
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "#hAh\nc"
    var_1.update_membership_tier(email=var_2)
    var_4 = loyalty_.CustomerAccounts()
    var_5 = loyalty_.LoyaltyAccounts(accounts=var_4)
    var_6 = "transaction_id.total.Basket pricing calculated..quantity"
    var_5.redeem_points(
        email=var_6,
        requested_points="].R-zV",
        basket_value=250,
        checkout_successful=1.2,
    )


def test_8():
    var_0 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = loyalty_.CustomerAccounts()
    var_3 = loyalty_.LoyaltyAccounts(accounts=var_2)
    var_4 = "#hAh\nc"
    var_3.update_membership_tier(email=var_4)
    var_6 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_6)
    var_10 = loyalty_.CustomerAccounts()
    var_11 = loyalty_.LoyaltyAccounts(accounts=var_10)
    var_12 = "transaction_id.total.Basket pricing calculated..quantity"
    var_11.redeem_points(
        email=var_12,
        requested_points="].R-zV",
        basket_value=250,
        checkout_successful=1.2,
    )


def test_9():
    var_0 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }


def test_10():
    with pytest.raises(TypeError):
        loyalty_.LoyaltyAccounts(accounts=b"\t\x9b\x051")


def test_11():
    var_0 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }


def test_12():
    var_0 = loyalty_.CustomerAccounts()
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "&wf/U\\m1Y^"
    var_1.update_membership_tier(email=var_2)
    var_4 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_4)


def test_13():
    var_0 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }


def test_14():
    var_0 = loyalty_.CustomerAccounts()
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "#hAh\nc"
    var_1.update_membership_tier(email=var_2)
    with pytest.raises(TypeError):
        loyalty_.LoyaltyAccounts(accounts=var_1)


def test_15():
    var_0 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }


def test_16():
    with pytest.raises(TypeError):
        loyalty_.LoyaltyAccounts(accounts=(-1221.39,))


def test_17():
    var_0 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = loyalty_.CustomerAccounts()
    var_3 = loyalty_.LoyaltyAccounts(accounts=var_2)
    var_4 = "&wf/U\\m1Y^"
    var_3.update_membership_tier(email=var_4)
    var_6 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_6)


def test_18():
    var_0 = loyalty_.CustomerAccounts()
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "#hAh\nc"
    var_1.update_membership_tier(email=var_2)
    var_4 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_4)
    var_8 = loyalty_.CustomerAccounts()
    var_9 = loyalty_.LoyaltyAccounts(accounts=var_8)
    var_10 = "transaction_id.total.Basket pricing calculated..quantity"
    var_9.redeem_points(
        email=var_10,
        requested_points="].R-zV",
        basket_value=250,
        checkout_successful=1.2,
    )
    var_12 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_12)


def test_19():
    var_0 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }


def test_20():
    var_0 = loyalty_.CustomerAccounts()
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "transaction_id.total.Basket pricing calculated..quantity"
    var_1.redeem_points(
        email=var_2,
        requested_points="].R-zV",
        basket_value=250,
        checkout_successful=1.2,
    )
    var_1.update_membership_tier(email=var_2)


def test_21():
    var_0 = loyalty_.CustomerAccounts()
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "#hAh\nc"
    var_1.update_membership_tier(email=var_2)
    var_4 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_4)
    var_8 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_8)
    var_10 = loyalty_.CustomerAccounts()
    var_11 = loyalty_.LoyaltyAccounts(accounts=var_10)
    var_12 = "transaction_id.total.Basket pricing calculated..quantity"
    var_13 = var_11.redeem_points(
        email=var_12,
        requested_points="].R-zV",
        basket_value=250,
        checkout_successful=1.2,
    )
    with pytest.raises(TypeError):
        loyalty_.LoyaltyAccounts(accounts=var_13)


def test_22():
    var_0 = loyalty_.CustomerAccounts()
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "&wf/U\\m1Y^"
    var_1.update_membership_tier(email=var_2)


def test_23():
    var_0 = loyalty_.CustomerAccounts()
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "&wf/U\\m1Y^"
    var_1.update_membership_tier(email=var_2)


def test_24():
    var_0 = loyalty_.CustomerAccounts()
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "#hAh\nc"
    var_1.update_membership_tier(email=var_2)
    var_4 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_4)


def test_25():
    with pytest.raises(TypeError):
        loyalty_.LoyaltyAccounts(accounts=-1)


def test_26():
    with pytest.raises(TypeError):
        loyalty_.LoyaltyAccounts(accounts=complex(3316.9, -3176.781))


def test_27():
    with pytest.raises(TypeError):
        loyalty_.LoyaltyAccounts(
            accounts="Price per kilogram must be greater than zero."
        )


def test_28():
    var_0 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }


@pytest.mark.xfail(strict=True)
def test_29():
    var_0 = loyalty_.CustomerAccounts()
    var_1 = loyalty_.LoyaltyAccounts(accounts=var_0)
    assert var_0.awarded_transactions == set()
    assert loyalty_.LoyaltyAccounts.EARNING_RATES == {
        "Bronze": 1,
        "Silver": 2,
        "Gold": 3,
        "Platinum": 4,
    }
    assert loyalty_.LoyaltyAccounts.MINIMUM_REDEMPTION == 100
    assert loyalty_.LoyaltyAccounts.TIER_REQUIREMENTS == {
        "Bronze": (0, 0),
        "Silver": (250, 5),
        "Gold": (500, 10),
        "Platinum": (1000, 20),
    }
    var_2 = "#hAh\nc"
    var_1.update_membership_tier(email=var_2)
    var_4 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_4)
    var_0.register_customer(
        name=var_0,
        email=var_2,
        phone=complex(1071.87, -1280.181),
        password=-1997.46,
        confirm_password=var_2,
    )
