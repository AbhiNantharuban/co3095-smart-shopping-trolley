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
import source.accounts.customers

customers_ = sys.modules["source.accounts.customers"]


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
    var_0 = customers_.CustomerAccounts()
    var_0.register_customer(
        name="jW8(M\t",
        email="eVqm~\tE k/0`|CTR",
        phone="max_stock",
        password=" tW_}",
        confirm_password="r-NobcfP",
    )


def test_1():
    var_20 = customers_.CustomerAccounts()
    var_20.login_customer(email="qLR8m%sGFQ", password="Card details are required")


def test_2():
    var_20 = customers_.CustomerAccounts()
    var_20.update_customer(
        email="X,cY%c ",
        current_password="1VcT7[\x0bs_1v",
        new_name="ygzQ3JZ\rPwcN",
        new_email="",
        new_phone=".m)d-:a\x0b.+\\^X",
    )


def test_3():
    customers_.CustomerAccounts()


def test_4():
    var_0 = customers_.CustomerAccounts()
    var_3 = ""
    var_0.login_customer(email=var_3, password=var_3)


def test_5():
    var_20 = customers_.CustomerAccounts()
    var_20.register_customer(
        name="6",
        email="membership_tiercardCannot create receipt for unpaid transactionTransaction: ",
        phone="v3",
        password="Transaction not found",
        confirm_password="cvv-Invalid expiry date-product-partially refunded",
    )
    var_44 = "N"
    var_20.login_customer(email=var_44, password=None)


def test_6():
    var_10 = "4a"
    var_39 = customers_.CustomerAccounts()
    var_40 = ""
    var_41 = 'g+M\x0b"'
    var_42 = hash
    var_39.register_customer(
        name=var_40,
        email=var_10,
        phone=var_41,
        password=var_42,
        confirm_password=("/ $zM8,1`QMc~dVX", "8g3"),
    )
