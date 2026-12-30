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
    var_8 = "Duplicate barcode in removal request."
    var_0.register_customer(
        name=var_8, email=var_8, phone=var_8, password="U(8 r", confirm_password=var_8
    )


def test_1():
    var_0 = customers_.CustomerAccounts()
    var_0.update_customer(
        email="Expiry date is required",
        current_password=1153,
        new_name=[1334, 3316.92, "55"],
        new_email=(-1685,),
        new_phone=(),
    )


def test_2():
    customers_.CustomerAccounts()


def test_3():
    var_0 = customers_.CustomerAccounts()
    var_0.update_customer(
        email="Expiry date is required",
        current_password=1153,
        new_name=[1334, 3316.92, "55"],
        new_email=(-1685,),
        new_phone=(),
    )
    var_8 = ']#\r`4ql8{EM]"O<&P4.E'
    var_9 = bool
    var_0.register_customer(
        name=var_8, email=var_8, phone=var_8, password=var_9, confirm_password=var_9
    )
    var_0.login_customer(email=var_8, password=var_8)
    var_24 = ""
    var_0.register_customer(
        name=var_24,
        email=var_24,
        phone=b"G\x84EI\x04",
        password=complex(336.413, -678.2870049),
        confirm_password=var_9,
    )


def test_4():
    var_20 = customers_.CustomerAccounts()
    var_20.login_customer(email=b"\xfcz.\xd9", password=var_20)


def test_5():
    var_0 = customers_.CustomerAccounts()
    var_31 = "3"
    var_0.login_customer(email=var_31, password=None)


def test_6():
    var_0 = customers_.CustomerAccounts()
    var_31 = ""
    var_36 = "Dupli{ate barcode in removal request."
    var_0.login_customer(email=var_31, password=var_36)
