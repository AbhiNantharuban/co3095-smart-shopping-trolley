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
    var_2 = "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))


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
    var_2 = "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    loyalty_.LoyaltyAccounts(accounts=var_0)


def test_2():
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
    var_2 = "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = -669
    var_5 = False
    var_1.redeem_points(
        email=var_2, requested_points=var_4, basket_value=1.2, checkout_successful=var_5
    )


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
    var_2 = "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = loyalty_.CustomerAccounts()
    var_5 = loyalty_.LoyaltyAccounts(accounts=var_4)
    var_6 = "Invalid unit price."
    var_8 = -669
    var_9 = False
    var_5.redeem_points(
        email=var_6, requested_points=var_8, basket_value=1.2, checkout_successful=var_9
    )
    loyalty_.LoyaltyAccounts(accounts=var_4)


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
    var_2 = "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    loyalty_.LoyaltyAccounts(accounts=var_0)
    var_5 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_5)
    var_9 = loyalty_.CustomerAccounts()
    var_10 = loyalty_.LoyaltyAccounts(accounts=var_9)
    var_11 = "Invalid unit price."
    var_13 = -669
    var_14 = False
    var_10.redeem_points(
        email=var_11,
        requested_points=var_13,
        basket_value=1.2,
        checkout_successful=var_14,
    )


def test_5():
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
    var_2 = "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = -669
    var_5 = False
    var_1.redeem_points(
        email=var_2, requested_points=var_4, basket_value=1.2, checkout_successful=var_5
    )
    var_7 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_7)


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
    var_2 = "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = loyalty_.LoyaltyAccounts(accounts=var_0)
    var_5 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_5)
    var_10 = "Invalid monetary amount./' applied./Item /available"
    var_11 = 13
    var_12 = lambda *args, **kwargs: False
    var_4.redeem_points(
        email=var_10,
        requested_points=var_11,
        basket_value=var_11,
        checkout_successful=var_12,
    )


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
    var_2 = "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    loyalty_.LoyaltyAccounts(accounts=var_0)
    var_5 = loyalty_.CustomerAccounts()
    var_6 = loyalty_.LoyaltyAccounts(accounts=var_5)
    var_7 = "Invalid unit price."
    var_9 = -669
    var_10 = False
    var_6.redeem_points(
        email=var_7,
        requested_points=var_9,
        basket_value=1.2,
        checkout_successful=var_10,
    )
    var_12 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_12)
    loyalty_.LoyaltyAccounts(accounts=var_12)


def test_8():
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
    var_2 = "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_4)
    loyalty_.LoyaltyAccounts(accounts=var_4)
    var_9 = loyalty_.CustomerAccounts()
    var_10 = loyalty_.LoyaltyAccounts(accounts=var_9)
    var_11 = "Invalid unit price."
    var_13 = -669
    var_14 = False
    var_10.redeem_points(
        email=var_11,
        requested_points=var_13,
        basket_value=1.2,
        checkout_successful=var_14,
    )


@pytest.mark.xfail(strict=True)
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
    var_4 = loyalty_.CustomerAccounts()
    var_5 = loyalty_.LoyaltyAccounts(accounts=var_4)
    var_6 = "Invalid unit price."
    var_5.award_points(email=var_6, transaction=(-933, -2119))
    loyalty_.LoyaltyAccounts(accounts=var_4)
    var_9 = lambda *args, **kwargs: True
    var_10 = "items.Maximum redemption limit exceeded"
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


def test_10():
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
    var_2 = "start_date.Email and password are required"
    var_3 = 2
    var_4 = 400.99
    var_5 = abs
    var_1.redeem_points(
        email=var_2,
        requested_points=var_3,
        basket_value=var_4,
        checkout_successful=var_5,
    )


def test_11():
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
    var_2 = "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = -669
    var_5 = False
    var_1.redeem_points(
        email=var_2, requested_points=var_4, basket_value=1.2, checkout_successful=var_5
    )


def test_12():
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


def test_13():
    with pytest.raises(TypeError):
        loyalty_.LoyaltyAccounts(accounts=(769.68,))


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
    var_2 = "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    loyalty_.LoyaltyAccounts(accounts=var_0)


def test_15():
    var_0 = list
    with pytest.raises(TypeError):
        loyalty_.LoyaltyAccounts(accounts=var_0)


def test_16():
    with pytest.raises(TypeError):
        loyalty_.LoyaltyAccounts(accounts=set())


def test_17():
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
    var_2 = "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = -669
    var_5 = False
    var_1.redeem_points(
        email=var_2, requested_points=var_4, basket_value=1.2, checkout_successful=var_5
    )
    with pytest.raises(TypeError):
        loyalty_.LoyaltyAccounts(accounts="\nqB'/RZN:.t2[")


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
    var_2 = "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    loyalty_.LoyaltyAccounts(accounts=var_0)
    var_5 = tuple
    with pytest.raises(TypeError):
        loyalty_.LoyaltyAccounts(accounts=var_5)


def test_19():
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
    var_2 = "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    loyalty_.LoyaltyAccounts(accounts=var_0)
    var_5 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_5)
    var_9 = loyalty_.CustomerAccounts()
    var_10 = loyalty_.LoyaltyAccounts(accounts=var_9)
    var_11 = "Invalid unit price."
    var_13 = -669
    var_14 = False
    var_10.redeem_points(
        email=var_11,
        requested_points=var_13,
        basket_value=1.2,
        checkout_successful=var_14,
    )


def test_20():
    with pytest.raises(TypeError):
        loyalty_.LoyaltyAccounts(accounts=b"1b\xc8\xc6\xc7}\x1c\xe1\x0f\x9c\xb3w")


def test_21():
    with pytest.raises(TypeError):
        loyalty_.LoyaltyAccounts(accounts=(-1685,))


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
    var_2 = "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = -669
    var_5 = False
    var_1.redeem_points(
        email=var_2, requested_points=var_4, basket_value=1.2, checkout_successful=var_5
    )
    var_7 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_7)
    loyalty_.LoyaltyAccounts(accounts=var_7)
    var_12 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_12)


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
    var_2 = "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = loyalty_.CustomerAccounts()
    var_5 = loyalty_.LoyaltyAccounts(accounts=var_4)
    var_6 = "Invalid unit price."
    var_8 = -669
    var_9 = False
    var_5.redeem_points(
        email=var_6, requested_points=var_8, basket_value=1.2, checkout_successful=var_9
    )
    var_0.login_customer(email=var_6, password=var_2)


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
    var_2 = "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = loyalty_.CustomerAccounts()
    var_5 = loyalty_.LoyaltyAccounts(accounts=var_4)
    var_6 = "Invalid unit price."
    var_8 = -669
    var_9 = False
    var_5.redeem_points(
        email=var_6, requested_points=var_8, basket_value=1.2, checkout_successful=var_9
    )


def test_25():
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
    var_2 = "Invalid unit price."
    var_4 = -669
    var_5 = False
    var_1.redeem_points(
        email=var_2, requested_points=var_4, basket_value=1.2, checkout_successful=var_5
    )
    var_7 = loyalty_.CustomerAccounts()
    var_8 = loyalty_.LoyaltyAccounts(accounts=var_7)
    var_9 = "Invalid unit price."
    var_10 = var_8.award_points(email=var_9, transaction=(-933, -2119))
    loyalty_.LoyaltyAccounts(accounts=var_7)
    var_12 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_12)
    with pytest.raises(TypeError):
        loyalty_.LoyaltyAccounts(accounts=var_10)


def test_26():
    with pytest.raises(TypeError):
        loyalty_.LoyaltyAccounts(accounts=4)


def test_27():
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
    var_2 = "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = -669
    var_5 = False
    var_1.redeem_points(
        email=var_2, requested_points=var_4, basket_value=1.2, checkout_successful=var_5
    )
    var_7 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_7)
    loyalty_.LoyaltyAccounts(accounts=var_7)
    var_12 = loyalty_.CustomerAccounts()
    loyalty_.LoyaltyAccounts(accounts=var_12)


def test_28():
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
    var_2 = "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    var_4 = loyalty_.CustomerAccounts()
    var_5 = loyalty_.LoyaltyAccounts(accounts=var_4)
    var_6 = "Invalid unit price."
    var_8 = -669
    var_9 = False
    var_5.redeem_points(
        email=var_6, requested_points=var_8, basket_value=1.2, checkout_successful=var_9
    )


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
    var_2 = "Invalid unit price."
    var_1.award_points(email=var_2, transaction=(-933, -2119))
    loyalty_.LoyaltyAccounts(accounts=var_0)
    var_5 = loyalty_.CustomerAccounts()
    var_6 = loyalty_.LoyaltyAccounts(accounts=var_5)
    var_7 = "Invalid unit price."
    var_9 = -669
    var_10 = False
    var_6.redeem_points(
        email=var_7,
        requested_points=var_9,
        basket_value=1.2,
        checkout_successful=var_10,
    )
    var_13 = '91W"}U6Q"WUfaauc\r'
    var_14 = list
    var_15 = "5nv!sgzJETd*"
    var_5.update_customer(
        email=[],
        current_password=var_13,
        new_name=var_14,
        new_email=var_15,
        new_phone="yt2f;|cm",
        new_password=var_7,
        confirm_password=True,
    )
