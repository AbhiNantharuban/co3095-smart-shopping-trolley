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
    var_51 = customers_.CustomerAccounts()
    var_51.register_customer(
        name="y",
        email="Checkout complete",
        phone="Qod",
        password="\x0c8",
        confirm_password="Invalid supplier information",
    )


def test_1():
    var_51 = customers_.CustomerAccounts()
    var_51.login_customer(email=">d~Gs0\x0c>ef>g\x0cvA;", password=-1477)


def test_2():
    var_51 = customers_.CustomerAccounts()
    var_51.update_customer(
        email=b"T\x19\xb6O\xdd\xcf\xdf",
        current_password=[],
        new_name=complex(651.7415598, -438.02),
        new_email="Expiry month must be between 01 and 12",
        new_phone=b"\xaa=\xeau\xab\xd3\xcb\x80\xeb\n\x8c\x0ebZ\r\xa6\x04",
        confirm_password=var_51,
    )


def test_3():
    customers_.CustomerAccounts()


def test_4():
    var_7 = "Contactless payment accepted,Weight must be greater than zero."
    var_9 = customers_.CustomerAccounts()
    var_10 = ""
    var_9.register_customer(
        name=var_10,
        email=var_7,
        phone=var_7,
        password="K\ny4h0`LUA[\n+D`=Gm",
        confirm_password=var_10,
    )


def test_5():
    var_0 = customers_.CustomerAccounts()
    var_42 = ""
    var_0.login_customer(email=b"\x0b\xb1\xe5\xa58\xa7\x81\xec[", password=var_42)


def test_6():
    var_58 = "\r "
    var_84 = customers_.CustomerAccounts()
    var_85 = list
    var_84.login_customer(email=var_58, password=var_85)
