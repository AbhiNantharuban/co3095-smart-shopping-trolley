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
    customers_.CustomerAccounts()


def test_1():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )


def test_2():
    var_0 = customers_.CustomerAccounts()
    var_1 = "e7;`X;=H@f^|<Bg"
    var_0.login_customer(email=var_1, password=b"\t\xc8dq_\xc10")


def test_3():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")


def test_4():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)


def test_5():
    var_1 = customers_.CustomerAccounts()
    var_2 = "e7;`X;=H@f^|<Bg"
    var_1.login_customer(email=var_2, password=b"\t\xc8dq_\xc10")
    var_4 = customers_.CustomerAccounts()
    var_5 = "N:.t2[0 nC#+wG8"
    var_4.update_customer(
        email=var_5,
        current_password=[],
        new_name=-2460.95,
        new_email=var_5,
        new_phone=4220,
    )


def test_6():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")


def test_7():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "e7;`X;=H@f^|<Bg"
    var_3.login_customer(email=var_4, password=b"\t\xc8dq_\xc10")


def test_8():
    var_1 = customers_.CustomerAccounts()
    var_2 = "N:.t2[0 nC#+wG8"
    var_1.update_customer(
        email=var_2,
        current_password=[],
        new_name=-2460.95,
        new_email=var_2,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")


def test_9():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")


def test_10():
    var_1 = customers_.CustomerAccounts()
    var_2 = "e7;`X;=H@f^|<Bg"
    var_1.login_customer(email=var_2, password=b"\t\xc8dq_\xc10")
    var_4 = customers_.CustomerAccounts()
    var_5 = "N:.t2[0 nC#+wG8"
    var_4.update_customer(
        email=var_5,
        current_password=[],
        new_name=-2460.95,
        new_email=var_5,
        new_phone=4220,
    )


def test_11():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")


def test_12():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")


def test_13():
    var_0 = customers_.CustomerAccounts()
    var_1 = "e7;`X;=H@f^|<Bg"
    var_0.login_customer(email=var_1, password=b"\t\xc8dq_\xc10")
    var_3 = customers_.CustomerAccounts()
    var_4 = "N:.t2[0 nC#+wG8"
    var_3.update_customer(
        email=var_4,
        current_password=[],
        new_name=-2460.95,
        new_email=var_4,
        new_phone=4220,
    )


def test_14():
    var_1 = customers_.CustomerAccounts()
    var_2 = "e7;`X;=H@f^|<Bg"
    var_1.login_customer(email=var_2, password=b"\t\xc8dq_\xc10")
    var_4 = customers_.CustomerAccounts()
    var_5 = "N:.t2[0 nC#+wG8"
    var_4.update_customer(
        email=var_5,
        current_password=[],
        new_name=-2460.95,
        new_email=var_5,
        new_phone=4220,
    )


def test_15():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")


def test_16():
    var_0 = customers_.CustomerAccounts()
    var_1 = "sha256/available/Payment amount must be greater than 0"
    var_2 = "a*"
    var_3 = "x%Wj\nV)j"
    var_4 = float
    var_0.register_customer(
        name=var_1, email=var_2, phone=var_3, password=var_4, confirm_password=None
    )


def test_17():
    var_0 = customers_.CustomerAccounts()
    var_1 = "sha256/available/Payment amount must be greater than 0"
    var_2 = "a*"
    var_3 = "x%Wj\nV)j"
    var_4 = float
    var_0.register_customer(
        name=var_1, email=var_2, phone=var_3, password=var_4, confirm_password=None
    )
    var_6 = customers_.CustomerAccounts()
    var_7 = "S+Sa"
    var_6.login_customer(email=var_7, password=var_7)
    var_9 = customers_.CustomerAccounts()
    var_10 = "N:.t2[0 nC#+wG8"
    var_9.update_customer(
        email=var_10,
        current_password=[],
        new_name=-2460.95,
        new_email=var_10,
        new_phone=4220,
    )


def test_18():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = "e7;`X;=H@f^|<Bg"
    var_7.login_customer(email=var_8, password=b"\t\xc8dq_\xc10")


def test_19():
    var_1 = customers_.CustomerAccounts()
    var_2 = "N:.t2[0 nC#+wG8"
    var_1.update_customer(
        email=var_2,
        current_password=[],
        new_name=-2460.95,
        new_email=var_2,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "S+Sa"
    var_4.login_customer(email=var_5, password=var_5)
    var_7 = customers_.CustomerAccounts()
    var_8 = "sha256/available/Payment amount must be greater than 0"
    var_9 = "a*"
    var_10 = "x%Wj\nV)j"
    var_11 = float
    var_7.register_customer(
        name=var_8, email=var_9, phone=var_10, password=var_11, confirm_password=None
    )


def test_20():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")
    var_11 = customers_.CustomerAccounts()
    var_12 = "sha256/available/Payment amount must be greater than 0"
    var_13 = "a*"
    var_14 = "x%Wj\nV)j"
    var_15 = float
    var_11.register_customer(
        name=var_12, email=var_13, phone=var_14, password=var_15, confirm_password=None
    )


def test_21():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = "sha256/available/Payment amount must be greater than 0"
    var_5 = "a*"
    var_6 = "x%Wj\nV)j"
    var_7 = float
    var_3.register_customer(
        name=var_4, email=var_5, phone=var_6, password=var_7, confirm_password=None
    )
    var_12 = customers_.CustomerAccounts()
    var_13 = "N:.t2[0 nC#+wG8"
    var_12.update_customer(
        email=var_13,
        current_password=[],
        new_name=-2460.95,
        new_email=var_13,
        new_phone=4220,
    )


def test_22():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")


def test_23():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "e7;`X;=H@f^|<Bg"
    var_3.login_customer(email=var_4, password=b"\t\xc8dq_\xc10")


def test_24():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_6 = customers_.CustomerAccounts()
    var_7 = "e7;`X;=H@f^|<Bg"
    var_6.login_customer(email=var_7, password=b"\t\xc8dq_\xc10")


def test_25():
    var_1 = customers_.CustomerAccounts()
    var_2 = "S+Sa"
    var_1.login_customer(email=var_2, password=var_2)
    var_4 = customers_.CustomerAccounts()
    var_5 = "N:.t2[0 nC#+wG8"
    var_4.update_customer(
        email=var_5,
        current_password=[],
        new_name=-2460.95,
        new_email=var_5,
        new_phone=4220,
    )


def test_26():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "S+Sa"
    var_3.login_customer(email=var_4, password=var_4)
    var_27 = customers_.CustomerAccounts()
    var_28 = "sha256/available/Payment amount must be greater than 0"
    var_29 = "a*"
    var_30 = "x%Wj\nV)j"
    var_31 = float
    var_27.register_customer(
        name=var_28, email=var_29, phone=var_30, password=var_31, confirm_password=None
    )


def test_27():
    var_1 = customers_.CustomerAccounts()
    var_2 = "N:.t2[0 nC#+wG8"
    var_1.update_customer(
        email=var_2,
        current_password=[],
        new_name=-2460.95,
        new_email=var_2,
        new_phone=4220,
    )
    var_8 = customers_.CustomerAccounts()
    var_9 = "e7;`X;=H@f^|<Bg"
    var_8.login_customer(email=var_9, password=b"\t\xc8dq_\xc10")
    var_27 = customers_.CustomerAccounts()
    var_28 = "sha256/available/Payment amount must be greater than 0"
    var_29 = "a*"
    var_30 = "x%Wj\nV)j"
    var_31 = float
    var_27.register_customer(
        name=var_28, email=var_29, phone=var_30, password=var_31, confirm_password=None
    )


def test_28():
    var_1 = customers_.CustomerAccounts()
    var_2 = "N:.t2[0 nC#+wG8"
    var_1.update_customer(
        email=var_2,
        current_password=[],
        new_name=-2460.95,
        new_email=var_2,
        new_phone=4220,
    )
    var_8 = customers_.CustomerAccounts()
    var_9 = "e7;`X;=H@f^|<Bg"
    var_8.login_customer(email=var_9, password=b"\t\xc8dq_\xc10")
    var_12 = customers_.CustomerAccounts()
    var_13 = "sha256/available/Payment amount must be greater than 0"
    var_14 = "a*"
    var_15 = "x%Wj\nV)j"
    var_16 = float
    var_12.register_customer(
        name=var_13, email=var_14, phone=var_15, password=var_16, confirm_password=None
    )


def test_29():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "e7;`X;=H@f^|<Bg"
    var_3.login_customer(email=var_4, password=b"\t\xc8dq_\xc10")
    var_17 = customers_.CustomerAccounts()
    var_18 = "sha256/available/Payment amount must be greater than 0"
    var_19 = "a*"
    var_20 = "x%Wj\nV)j"
    var_21 = float
    var_17.register_customer(
        name=var_18, email=var_19, phone=var_20, password=var_21, confirm_password=None
    )


def test_30():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")
    var_9 = customers_.CustomerAccounts()
    var_10 = "sha256/available/Payment amount must be greater than 0"
    var_11 = "a*"
    var_12 = "x%Wj\nV)j"
    var_13 = float
    var_9.register_customer(
        name=var_10, email=var_11, phone=var_12, password=var_13, confirm_password=None
    )


def test_31():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = "N:.t2[0 nC#+wG8"
    var_3.update_customer(
        email=var_4,
        current_password=[],
        new_name=-2460.95,
        new_email=var_4,
        new_phone=4220,
    )


def test_32():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "e7;`X;=H@f^|<Bg"
    var_3.login_customer(email=var_4, password=b"\t\xc8dq_\xc10")


def test_33():
    var_0 = customers_.CustomerAccounts()
    var_1 = "e7;`X;=H@f^|<Bg"
    var_0.login_customer(email=var_1, password=b"\t\xc8dq_\xc10")
    var_3 = customers_.CustomerAccounts()
    var_4 = "N:.t2[0 nC#+wG8"
    var_3.update_customer(
        email=var_4,
        current_password=[],
        new_name=-2460.95,
        new_email=var_4,
        new_phone=4220,
    )
    var_35 = customers_.CustomerAccounts()
    var_36 = "sha256/available/Payment amount must be greater than 0"
    var_37 = "a*"
    var_38 = "x%Wj\nV)j"
    var_39 = float
    var_35.register_customer(
        name=var_36, email=var_37, phone=var_38, password=var_39, confirm_password=None
    )


def test_34():
    var_0 = customers_.CustomerAccounts()
    var_1 = "sha256/available/Payment amount must be greater than 0"
    var_2 = "a*"
    var_3 = "x%Wj\nV)j"
    var_4 = float
    var_0.register_customer(
        name=var_1, email=var_2, phone=var_3, password=var_4, confirm_password=None
    )
    var_6 = customers_.CustomerAccounts()
    var_7 = "e7;`X;=H@f^|<Bg"
    var_6.login_customer(email=var_7, password=b"\t\xc8dq_\xc10")
    var_9 = customers_.CustomerAccounts()
    var_10 = "N:.t2[0 nC#+wG8"
    var_9.update_customer(
        email=var_10,
        current_password=[],
        new_name=-2460.95,
        new_email=var_10,
        new_phone=4220,
    )


def test_35():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "e7;`X;=H@f^|<Bg"
    var_3.login_customer(email=var_4, password=b"\t\xc8dq_\xc10")
    var_17 = customers_.CustomerAccounts()
    var_18 = "sha256/available/Payment amount must be greater than 0"
    var_19 = "a*"
    var_20 = "x%Wj\nV)j"
    var_21 = float
    var_17.register_customer(
        name=var_18, email=var_19, phone=var_20, password=var_21, confirm_password=None
    )


def test_36():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")


def test_37():
    var_0 = customers_.CustomerAccounts()
    var_1 = "e7;`X;=H@f^|<Bg"
    var_0.login_customer(email=var_1, password=b"\t\xc8dq_\xc10")
    var_3 = customers_.CustomerAccounts()
    var_4 = "N:.t2[0 nC#+wG8"
    var_3.update_customer(
        email=var_4,
        current_password=[],
        new_name=-2460.95,
        new_email=var_4,
        new_phone=4220,
    )


def test_38():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = "N:.t2[0 nC#+wG8"
    var_3.update_customer(
        email=var_4,
        current_password=[],
        new_name=-2460.95,
        new_email=var_4,
        new_phone=4220,
    )
    var_6 = customers_.CustomerAccounts()
    var_7 = "sha256/available/Payment amount must be greater than 0"
    var_8 = "a*"
    var_9 = "x%Wj\nV)j"
    var_10 = float
    var_6.register_customer(
        name=var_7, email=var_8, phone=var_9, password=var_10, confirm_password=None
    )


def test_39():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")


def test_40():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")
    var_32 = customers_.CustomerAccounts()
    var_33 = "sha256/available/Payment amount must be greater than 0"
    var_34 = "a*"
    var_35 = "x%Wj\nV)j"
    var_36 = float
    var_32.register_customer(
        name=var_33, email=var_34, phone=var_35, password=var_36, confirm_password=None
    )


def test_41():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)


def test_42():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")


def test_43():
    var_0 = customers_.CustomerAccounts()
    var_1 = "e7;`X;=H@f^|<Bg"
    var_0.login_customer(email=var_1, password=b"\t\xc8dq_\xc10")
    var_4 = customers_.CustomerAccounts()
    var_5 = "N:.t2[0 nC#+wG8"
    var_4.update_customer(
        email=var_5,
        current_password=[],
        new_name=-2460.95,
        new_email=var_5,
        new_phone=4220,
    )
    var_12 = customers_.CustomerAccounts()
    var_30 = "S+Sa"
    var_35 = customers_.CustomerAccounts()
    var_36 = "sha256/available/Payment amount must be greater than 0"
    var_37 = "a*"
    var_38 = "x%Wj\nV)j"
    var_39 = float
    var_35.register_customer(
        name=var_36, email=var_37, phone=var_38, password=var_39, confirm_password=None
    )
    var_41 = ""
    var_42 = "V{$`A84bIM?QM"
    var_43 = "!P)0=T>A]"
    var_12.register_customer(
        name=var_41,
        email=var_42,
        phone=var_43,
        password=var_30,
        confirm_password=(3115.51, True),
    )


def test_44():
    var_1 = customers_.CustomerAccounts()
    var_2 = "N:.t2[0 nC#+wG8"
    var_1.update_customer(
        email=var_2,
        current_password=[],
        new_name=-2460.95,
        new_email=var_2,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")
    var_17 = customers_.CustomerAccounts()
    var_18 = "sha256/available/Payment amount must be greater than 0"
    var_19 = "a*"
    var_20 = "x%Wj\nV)j"
    var_21 = float
    var_17.register_customer(
        name=var_18, email=var_19, phone=var_20, password=var_21, confirm_password=None
    )


def test_45():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )


def test_46():
    var_0 = customers_.CustomerAccounts()
    var_1 = "sha256/available/Payment amount must be greater than 0"
    var_2 = "a*"
    var_3 = "x%Wj\nV)j"
    var_4 = float
    var_0.register_customer(
        name=var_1, email=var_2, phone=var_3, password=var_4, confirm_password=None
    )
    var_6 = customers_.CustomerAccounts()
    var_7 = "N:.t2[0 nC#+wG8"
    var_6.update_customer(
        email=var_7,
        current_password=[],
        new_name=-2460.95,
        new_email=var_7,
        new_phone=4220,
    )
    var_10 = customers_.CustomerAccounts()
    var_11 = "e7;`X;=H@f^|<Bg"
    var_10.login_customer(email=var_11, password=b"\t\xc8dq_\xc10")


def test_47():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_4 = customers_.CustomerAccounts()
    var_5 = "N:.t2[0 nC#+wG8"
    var_4.update_customer(
        email=var_5,
        current_password=[],
        new_name=-2460.95,
        new_email=var_5,
        new_phone=4220,
    )
    var_20 = customers_.CustomerAccounts()
    var_21 = "sha256/available/Payment amount must be greater than 0"
    var_22 = "a*"
    var_23 = "x%Wj\nV)j"
    var_24 = float
    var_20.register_customer(
        name=var_21, email=var_22, phone=var_23, password=var_24, confirm_password=None
    )


def test_48():
    var_1 = customers_.CustomerAccounts()
    var_2 = "N:.t2[0 nC#+wG8"
    var_1.update_customer(
        email=var_2,
        current_password=[],
        new_name=-2460.95,
        new_email=var_2,
        new_phone=4220,
    )
    var_5 = customers_.CustomerAccounts()
    var_6 = "e7;`X;=H@f^|<Bg"
    var_5.login_customer(email=var_6, password=b"\t\xc8dq_\xc10")
    var_9 = customers_.CustomerAccounts()
    var_10 = "sha256/available/Payment amount must be greater than 0"
    var_11 = "a*"
    var_12 = "x%Wj\nV)j"
    var_13 = float
    var_9.register_customer(
        name=var_10, email=var_11, phone=var_12, password=var_13, confirm_password=None
    )


def test_49():
    var_0 = customers_.CustomerAccounts()
    var_1 = "e7;`X;=H@f^|<Bg"
    var_0.login_customer(email=var_1, password=b"\t\xc8dq_\xc10")
    var_4 = customers_.CustomerAccounts()
    var_5 = "N:.t2[0 nC#+wG8"
    var_4.update_customer(
        email=var_5,
        current_password=[],
        new_name=-2460.95,
        new_email=var_5,
        new_phone=4220,
    )
    var_35 = customers_.CustomerAccounts()
    var_36 = "sha256/available/Payment amount must be greater than 0"
    var_37 = "a*"
    var_38 = "x%Wj\nV)j"
    var_39 = float
    var_35.register_customer(
        name=var_36, email=var_37, phone=var_38, password=var_39, confirm_password=None
    )


def test_50():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")


def test_51():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)


def test_52():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = "e7;`X;=H@f^|<Bg"
    var_7.login_customer(email=var_8, password=b"\t\xc8dq_\xc10")


def test_53():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "S+Sa"
    var_4.login_customer(email=var_5, password=var_5)


def test_54():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)


def test_55():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )


def test_56():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_8 = customers_.CustomerAccounts()
    var_9 = "N:.t2[0 nC#+wG8"
    var_8.update_customer(
        email=var_9,
        current_password=[],
        new_name=-2460.95,
        new_email=var_9,
        new_phone=4220,
    )


def test_57():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = "sha256/available/Payment amount must be greater than 0"
    var_5 = "a*"
    var_6 = "x%Wj\nV)j"
    var_7 = float
    var_3.register_customer(
        name=var_4, email=var_5, phone=var_6, password=var_7, confirm_password=None
    )
    var_9 = customers_.CustomerAccounts()
    var_10 = "N:.t2[0 nC#+wG8"
    var_9.update_customer(
        email=var_10,
        current_password=[],
        new_name=-2460.95,
        new_email=var_10,
        new_phone=4220,
    )


def test_58():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_5 = customers_.CustomerAccounts()
    var_6 = "N:.t2[0 nC#+wG8"
    var_5.update_customer(
        email=var_6,
        current_password=[],
        new_name=-2460.95,
        new_email=var_6,
        new_phone=4220,
    )


def test_59():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "e7;`X;=H@f^|<Bg"
    var_3.login_customer(email=var_4, password=b"\t\xc8dq_\xc10")


def test_60():
    var_0 = customers_.CustomerAccounts()
    var_1 = "e7;`X;=H@f^|<Bg"
    var_0.login_customer(email=var_1, password=b"\t\xc8dq_\xc10")
    var_3 = customers_.CustomerAccounts()
    var_4 = "N:.t2[0 nC#+wG8"
    var_3.update_customer(
        email=var_4,
        current_password=[],
        new_name=-2460.95,
        new_email=var_4,
        new_phone=4220,
    )


def test_61():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")


def test_62():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_9 = customers_.CustomerAccounts()
    var_10 = "e7;`X;=H@f^|<Bg"
    var_9.login_customer(email=var_10, password=b"\t\xc8dq_\xc10")


def test_63():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)


def test_64():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_8 = customers_.CustomerAccounts()
    var_9 = "N:.t2[0 nC#+wG8"
    var_8.update_customer(
        email=var_9,
        current_password=[],
        new_name=-2460.95,
        new_email=var_9,
        new_phone=4220,
    )


def test_65():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_3 = customers_.CustomerAccounts()
    var_4 = "N:.t2[0 nC#+wG8"
    var_3.update_customer(
        email=var_4,
        current_password=[],
        new_name=-2460.95,
        new_email=var_4,
        new_phone=4220,
    )


def test_66():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_5 = int
    var_3.register_customer(
        name=var_4,
        email=var_4,
        phone=var_4,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_5,
    )


def test_67():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_5 = int
    var_3.register_customer(
        name=var_4,
        email=var_4,
        phone=var_4,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_5,
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = "S+Sa"
    var_7.login_customer(email=var_8, password=var_8)


def test_68():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "S+Sa"
    var_4.login_customer(email=var_5, password=var_5)
    var_7 = customers_.CustomerAccounts()
    var_8 = "sha256/available/Payment amount must be greater than 0"
    var_9 = "a*"
    var_10 = "x%Wj\nV)j"
    var_11 = float
    var_7.register_customer(
        name=var_8, email=var_9, phone=var_10, password=var_11, confirm_password=None
    )


def test_69():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "e7;`X;=H@f^|<Bg"
    var_3.login_customer(email=var_4, password=b"\t\xc8dq_\xc10")


def test_70():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "e7;`X;=H@f^|<Bg"
    var_3.login_customer(email=var_4, password=b"\t\xc8dq_\xc10")


def test_71():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_5 = int
    var_3.register_customer(
        name=var_4,
        email=var_4,
        phone=var_4,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_5,
    )
    var_13 = customers_.CustomerAccounts()
    var_14 = "S+Sa"
    var_13.login_customer(email=var_14, password=var_14)


def test_72():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_3 = customers_.CustomerAccounts()
    var_4 = "N:.t2[0 nC#+wG8"
    var_3.update_customer(
        email=var_4,
        current_password=[],
        new_name=-2460.95,
        new_email=var_4,
        new_phone=4220,
    )


def test_73():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "e7;`X;=H@f^|<Bg"
    var_3.login_customer(email=var_4, password=b"\t\xc8dq_\xc10")
    var_26 = customers_.CustomerAccounts()
    var_27 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_28 = int
    var_26.register_customer(
        name=var_27,
        email=var_27,
        phone=var_27,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_28,
    )


def test_74():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "e7;`X;=H@f^|<Bg"
    var_3.login_customer(email=var_4, password=b"\t\xc8dq_\xc10")


def test_75():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_17 = customers_.CustomerAccounts()
    var_18 = "e7;`X;=H@f^|<Bg"
    var_17.login_customer(email=var_18, password=b"\t\xc8dq_\xc10")
    var_22 = customers_.CustomerAccounts()
    var_23 = "sha256/available/Payment amount must be greater than 0"
    var_24 = "a*"
    var_25 = "x%Wj\nV)j"
    var_26 = float
    var_22.register_customer(
        name=var_23, email=var_24, phone=var_25, password=var_26, confirm_password=None
    )


def test_76():
    var_0 = customers_.CustomerAccounts()
    var_1 = "e7;`X;=H@f^|<Bg"
    var_0.login_customer(email=var_1, password=b"\t\xc8dq_\xc10")
    var_3 = customers_.CustomerAccounts()
    var_4 = "N:.t2[0 nC#+wG8"
    var_3.update_customer(
        email=var_4,
        current_password=[],
        new_name=-2460.95,
        new_email=var_4,
        new_phone=4220,
    )


def test_77():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_4 = customers_.CustomerAccounts()
    var_5 = "N:.t2[0 nC#+wG8"
    var_4.update_customer(
        email=var_5,
        current_password=[],
        new_name=-2460.95,
        new_email=var_5,
        new_phone=4220,
    )


def test_78():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_8 = customers_.CustomerAccounts()
    var_9 = "e7;`X;=H@f^|<Bg"
    var_8.login_customer(email=var_9, password=b"\t\xc8dq_\xc10")


def test_79():
    var_0 = customers_.CustomerAccounts()
    var_1 = "sha256/available/Payment amount must be greater than 0"
    var_2 = "a*"
    var_3 = "x%Wj\nV)j"
    var_4 = float
    var_0.register_customer(
        name=var_1, email=var_2, phone=var_3, password=var_4, confirm_password=None
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = "S+Sa"
    var_7.login_customer(email=var_8, password=var_8)
    var_11 = customers_.CustomerAccounts()
    var_12 = "N:.t2[0 nC#+wG8"
    var_11.update_customer(
        email=var_12,
        current_password=[],
        new_name=-2460.95,
        new_email=var_12,
        new_phone=4220,
    )


def test_80():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_17 = customers_.CustomerAccounts()
    var_18 = "N:.t2[0 nC#+wG8"
    var_17.update_customer(
        email=var_18,
        current_password=[],
        new_name=-2460.95,
        new_email=var_18,
        new_phone=4220,
    )
    var_37 = customers_.CustomerAccounts()
    var_38 = "sha256/available/Payment amount must be greater than 0"
    var_39 = "a*"
    var_40 = "x%Wj\nV)j"
    var_41 = float
    var_37.register_customer(
        name=var_38, email=var_39, phone=var_40, password=var_41, confirm_password=None
    )


def test_81():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_4 = customers_.CustomerAccounts()
    var_5 = "N:.t2[0 nC#+wG8"
    var_4.update_customer(
        email=var_5,
        current_password=[],
        new_name=-2460.95,
        new_email=var_5,
        new_phone=4220,
    )


def test_82():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = "N:.t2[0 nC#+wG8"
    var_3.update_customer(
        email=var_4,
        current_password=[],
        new_name=-2460.95,
        new_email=var_4,
        new_phone=4220,
    )
    var_6 = customers_.CustomerAccounts()
    var_7 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_8 = int
    var_6.register_customer(
        name=var_7,
        email=var_7,
        phone=var_7,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_8,
    )


def test_83():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")
    var_7 = customers_.CustomerAccounts()
    var_10 = "N:.t2[0 nC#+wG8"
    var_21 = "dQxG|/*&=xd"
    var_45 = "e7;`X;=H@f^|<Bg"
    var_47 = 'gVp"<"d'
    var_7.register_customer(
        name=var_45,
        email=var_47,
        phone=var_21,
        password=var_10,
        confirm_password=complex(-2243.7375, -498.732),
    )


def test_84():
    var_0 = customers_.CustomerAccounts()
    var_1 = "j/1}Pwv25"
    var_0.update_customer(
        email=var_1,
        current_password={
            "meat and fish": True,
            "Discount cannot be more than subtotal": -2520,
            "Invalid basket data.": 3611,
        },
        new_name=var_1,
        new_email=var_1,
        new_phone=complex(-493.041, -298.8166024),
        confirm_password=var_1,
    )


def test_85():
    var_0 = customers_.CustomerAccounts()
    var_1 = "sha256/available/Payment amount must be greater than 0"
    var_2 = "a*"
    var_3 = "x%Wj\nV)j"
    var_4 = float
    var_0.register_customer(
        name=var_1, email=var_2, phone=var_3, password=var_4, confirm_password=None
    )
    var_6 = customers_.CustomerAccounts()
    var_7 = "j/1}Pwv25"
    var_6.update_customer(
        email=var_7,
        current_password={
            "meat and fish": True,
            "Discount cannot be more than subtotal": -2520,
            "Invalid basket data.": 3611,
        },
        new_name=var_7,
        new_email=var_7,
        new_phone=complex(-493.041, -298.8166024),
        confirm_password=var_7,
    )
    var_17 = customers_.CustomerAccounts()
    var_18 = "e7;`X;=H@f^|<Bg"
    var_17.login_customer(email=var_18, password=b"\t\xc8dq_\xc10")


def test_86():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_11 = customers_.CustomerAccounts()
    var_12 = "N:.t2[0 nC#+wG8"
    var_11.update_customer(
        email=var_12,
        current_password=[],
        new_name=-2460.95,
        new_email=var_12,
        new_phone=4220,
    )


def test_87():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_3 = customers_.CustomerAccounts()
    var_4 = "N:.t2[0 nC#+wG8"
    var_3.update_customer(
        email=var_4,
        current_password=[],
        new_name=-2460.95,
        new_email=var_4,
        new_phone=4220,
    )


def test_88():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_9 = int
    var_7.register_customer(
        name=var_8,
        email=var_8,
        phone=var_8,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_9,
    )
    var_15 = customers_.CustomerAccounts()
    var_16 = "e7;`X;=H@f^|<Bg"
    var_15.login_customer(email=var_16, password=b"\t\xc8dq_\xc10")


def test_89():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")


def test_90():
    var_1 = customers_.CustomerAccounts()
    var_2 = "dQxG|/*&=xd"
    var_1.login_customer(email=var_2, password=var_1)
    var_7 = customers_.CustomerAccounts()
    var_8 = "N:.t2[0 nC#+wG8"
    var_7.update_customer(
        email=var_8,
        current_password=[],
        new_name=-2460.95,
        new_email=var_8,
        new_phone=4220,
    )
    var_22 = customers_.CustomerAccounts()
    var_23 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_24 = int
    var_22.register_customer(
        name=var_23,
        email=var_23,
        phone=var_23,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_24,
    )


def test_91():
    var_1 = customers_.CustomerAccounts()
    var_2 = "sha256/available/Payment amount must be greater than 0"
    var_3 = "a*"
    var_4 = "x%Wj\nV)j"
    var_5 = float
    var_1.register_customer(
        name=var_2, email=var_3, phone=var_4, password=var_5, confirm_password=None
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = "N:.t2[0 nC#+wG8"
    var_7.update_customer(
        email=var_8,
        current_password=[],
        new_name=-2460.95,
        new_email=var_8,
        new_phone=4220,
    )
    var_14 = customers_.CustomerAccounts()
    var_15 = "dQxG|/*&=xd"
    var_14.login_customer(email=var_15, password=var_14)


def test_92():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_3 = customers_.CustomerAccounts()
    var_4 = "N:.t2[0 nC#+wG8"
    var_3.update_customer(
        email=var_4,
        current_password=[],
        new_name=-2460.95,
        new_email=var_4,
        new_phone=4220,
    )


def test_93():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "e7;`X;=H@f^|<Bg"
    var_3.login_customer(email=var_4, password=b"\t\xc8dq_\xc10")


def test_94():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_8 = customers_.CustomerAccounts()
    var_9 = "e7;`X;=H@f^|<Bg"
    var_8.login_customer(email=var_9, password=b"\t\xc8dq_\xc10")
    var_25 = customers_.CustomerAccounts()
    var_30 = ",lE<k"
    var_25.login_customer(email=var_30, password=())


def test_95():
    var_0 = customers_.CustomerAccounts()
    var_1 = "e7;`X;=H@f^|<Bg"
    var_0.login_customer(email=var_1, password=b"\t\xc8dq_\xc10")
    var_3 = customers_.CustomerAccounts()
    var_4 = "N:.t2[0 nC#+wG8"
    var_3.update_customer(
        email=var_4,
        current_password=[],
        new_name=-2460.95,
        new_email=var_4,
        new_phone=4220,
    )


def test_96():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "e7;`X;=H@f^|<Bg"
    var_3.login_customer(email=var_4, password=b"\t\xc8dq_\xc10")
    var_19 = customers_.CustomerAccounts()
    var_20 = "sha256/available/Payment amount must be greater than 0"
    var_21 = "a*"
    var_22 = "x%Wj\nV)j"
    var_23 = float
    var_19.register_customer(
        name=var_20, email=var_21, phone=var_22, password=var_23, confirm_password=None
    )


def test_97():
    var_0 = customers_.CustomerAccounts()
    var_1 = "j/1}Pwv25"
    var_0.update_customer(
        email=var_1,
        current_password={
            "meat and fish": True,
            "Discount cannot be more than subtotal": -2520,
            "Invalid basket data.": 3611,
        },
        new_name=var_1,
        new_email=var_1,
        new_phone=complex(-493.041, -298.8166024),
        confirm_password=var_1,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "S+Sa"
    var_3.login_customer(email=var_4, password=var_4)


def test_98():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)


def test_99():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")
    var_16 = customers_.CustomerAccounts()
    var_17 = "sha256/available/Payment amount must be greater than 0"
    var_18 = "a*"
    var_19 = "x%Wj\nV)j"
    var_20 = float
    var_16.register_customer(
        name=var_17, email=var_18, phone=var_19, password=var_20, confirm_password=None
    )


def test_100():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")


def test_101():
    var_1 = customers_.CustomerAccounts()
    var_2 = "j/1}Pwv25"
    var_1.update_customer(
        email=var_2,
        current_password={
            "meat and fish": True,
            "Discount cannot be more than subtotal": -2520,
            "Invalid basket data.": 3611,
        },
        new_name=var_2,
        new_email=var_2,
        new_phone=complex(-493.041, -298.8166024),
        confirm_password=var_2,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "dQxG|/*&=xd"
    var_4.login_customer(email=var_5, password=var_4)
    var_7 = customers_.CustomerAccounts()
    var_20 = "Invalid product barcode"
    var_21 = int
    var_7.register_customer(
        name=b",\xc81\xf1",
        email=var_20,
        phone="meat and fish:Password must contain a number",
        password=var_21,
        confirm_password={},
    )


def test_102():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "e7;`X;=H@f^|<Bg"
    var_3.login_customer(email=var_4, password=b"\t\xc8dq_\xc10")


def test_103():
    var_0 = customers_.CustomerAccounts()
    var_1 = "I=-?"
    var_2 = lambda *args, **kwargs: True
    var_0.login_customer(email=var_1, password=var_2)


def test_104():
    var_0 = customers_.CustomerAccounts()
    var_1 = "I=-?"
    var_2 = lambda *args, **kwargs: True
    var_0.login_customer(email=var_1, password=var_2)
    var_7 = customers_.CustomerAccounts()
    var_8 = "N:.t2[0 nC#+wG8"
    var_7.update_customer(
        email=var_8,
        current_password=[],
        new_name=-2460.95,
        new_email=var_8,
        new_phone=4220,
    )
    var_23 = customers_.CustomerAccounts()
    var_24 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_25 = int
    var_23.register_customer(
        name=var_24,
        email=var_24,
        phone=var_24,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_25,
    )


def test_105():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")


def test_106():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_12 = customers_.CustomerAccounts()
    var_13 = "N:.t2[0 nC#+wG8"
    var_12.update_customer(
        email=var_13,
        current_password=[],
        new_name=-2460.95,
        new_email=var_13,
        new_phone=4220,
    )


def test_107():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_6 = customers_.CustomerAccounts()
    var_7 = customers_.CustomerAccounts()
    var_8 = "N:.t2[0 nC#+wG8"
    var_7.update_customer(
        email=var_8,
        current_password=[],
        new_name=-2460.95,
        new_email=var_8,
        new_phone=4220,
    )
    var_15 = "Invalid product price\ngift card\nInvalid product category"
    var_16 = "Perishable item contactless"
    var_17 = "'u{!&"
    var_18 = "|Gy$MUd+0@\nQaIB("
    var_19 = "Items must be a list or tuple.,snacks"
    var_6.register_customer(
        name=var_15,
        email=var_16,
        phone=var_17,
        password=var_18,
        confirm_password=var_19,
    )


def test_108():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")
    var_17 = customers_.CustomerAccounts()
    var_18 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_19 = int
    var_17.register_customer(
        name=var_18,
        email=var_18,
        phone=var_18,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_19,
    )


def test_109():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)


def test_110():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_4 = customers_.CustomerAccounts()
    var_5 = "N:.t2[0 nC#+wG8"
    var_4.update_customer(
        email=var_5,
        current_password=[],
        new_name=-2460.95,
        new_email=var_5,
        new_phone=4220,
    )
    var_16 = "dQxG|/*&=xd"
    var_18 = customers_.CustomerAccounts()
    var_23 = "e7;`X;=H@f^|<Bg"
    var_28 = "e7;`X;=H@f^|<Bg"
    var_18.register_customer(
        name=var_16,
        email=var_28,
        phone=var_23,
        password="R{2EnP}_&|C4`\x0cF]\t1",
        confirm_password=var_1,
    )


def test_111():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_6 = customers_.CustomerAccounts()
    var_7 = "e7;`X;=H@f^|<Bg"
    var_6.login_customer(email=var_7, password=b"\t\xc8dq_\xc10")


def test_112():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")


def test_113():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_7 = customers_.CustomerAccounts()
    var_8 = "N:.t2[0 nC#+wG8"
    var_7.update_customer(
        email=var_8,
        current_password=[],
        new_name=-2460.95,
        new_email=var_8,
        new_phone=4220,
    )
    var_34 = customers_.CustomerAccounts()
    var_35 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_36 = int
    var_34.register_customer(
        name=var_35,
        email=var_35,
        phone=var_35,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_36,
    )


def test_114():
    var_0 = customers_.CustomerAccounts()
    var_1 = "sha256/available/Payment amount must be greater than 0"
    var_2 = "a*"
    var_3 = "x%Wj\nV)j"
    var_4 = float
    var_0.register_customer(
        name=var_1, email=var_2, phone=var_3, password=var_4, confirm_password=None
    )
    var_6 = customers_.CustomerAccounts()
    var_7 = "N:.t2[0 nC#+wG8"
    var_6.update_customer(
        email=var_7,
        current_password=[],
        new_name=-2460.95,
        new_email=var_7,
        new_phone=4220,
    )


def test_115():
    var_0 = customers_.CustomerAccounts()
    var_1 = "sha256/available/Payment amount must be greater than 0"
    var_2 = "a*"
    var_3 = "x%Wj\nV)j"
    var_4 = float
    var_0.register_customer(
        name=var_1, email=var_2, phone=var_3, password=var_4, confirm_password=None
    )
    var_6 = customers_.CustomerAccounts()
    var_7 = "N:.t2[0 nC#+wG8"
    var_6.update_customer(
        email=var_7,
        current_password=[],
        new_name=-2460.95,
        new_email=var_7,
        new_phone=4220,
    )
    var_15 = customers_.CustomerAccounts()
    var_16 = "e7;`X;=H@f^|<Bg"
    var_15.login_customer(email=var_16, password=b"\t\xc8dq_\xc10")


def test_116():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)


def test_117():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_8 = customers_.CustomerAccounts()
    var_9 = "j/1}Pwv25"
    var_8.update_customer(
        email=var_9,
        current_password={
            "meat and fish": True,
            "Discount cannot be more than subtotal": -2520,
            "Invalid basket data.": 3611,
        },
        new_name=var_9,
        new_email=var_9,
        new_phone=complex(-493.041, -298.8166024),
        confirm_password=var_9,
    )


def test_118():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")
    var_22 = customers_.CustomerAccounts()
    var_23 = "sha256/available/Payment amount must be greater than 0"
    var_24 = "a*"
    var_25 = "x%Wj\nV)j"
    var_26 = float
    var_22.register_customer(
        name=var_23, email=var_24, phone=var_25, password=var_26, confirm_password=None
    )


def test_119():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_4 = customers_.CustomerAccounts()
    var_5 = "N:.t2[0 nC#+wG8"
    var_4.update_customer(
        email=var_5,
        current_password=[],
        new_name=-2460.95,
        new_email=var_5,
        new_phone=4220,
    )
    var_44 = customers_.CustomerAccounts()
    var_45 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_46 = int
    var_44.register_customer(
        name=var_45,
        email=var_45,
        phone=var_45,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_46,
    )


def test_120():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_8 = customers_.CustomerAccounts()
    var_11 = dict
    var_0.update_customer(
        email=b"\xb8\x9c\x94\xbc\x93\xc2\xd3\t\xe2gQ\x96\xb4c",
        current_password=False,
        new_name=var_1,
        new_email=var_11,
        new_phone={"Discount: -£": 2931.59},
        new_password=var_8,
    )


def test_121():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_4 = customers_.CustomerAccounts()
    var_5 = "N:.t2[0 nC#+wG8"
    var_4.update_customer(
        email=var_5,
        current_password=[],
        new_name=-2460.95,
        new_email=var_5,
        new_phone=4220,
    )
    var_15 = customers_.CustomerAccounts()
    var_16 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_17 = int
    var_15.register_customer(
        name=var_16,
        email=var_16,
        phone=var_16,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_17,
    )


def test_122():
    var_0 = customers_.CustomerAccounts()
    var_1 = "I=-?"
    var_2 = lambda *args, **kwargs: True
    var_0.login_customer(email=var_1, password=var_2)
    var_4 = customers_.CustomerAccounts()
    var_5 = "N:.t2[0 nC#+wG8"
    var_4.update_customer(
        email=var_5,
        current_password=[],
        new_name=-2460.95,
        new_email=var_5,
        new_phone=4220,
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_9 = int
    var_7.register_customer(
        name=var_8,
        email=var_8,
        phone=var_8,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_9,
    )


def test_123():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_4 = customers_.CustomerAccounts()
    var_5 = "N:.t2[0 nC#+wG8"
    var_4.update_customer(
        email=var_5,
        current_password=[],
        new_name=-2460.95,
        new_email=var_5,
        new_phone=4220,
    )


def test_124():
    var_1 = customers_.CustomerAccounts()
    var_2 = "dQxG|/*&=xd"
    var_1.login_customer(email=var_2, password=var_1)
    var_12 = customers_.CustomerAccounts()
    var_13 = "N:.t2[0 nC#+wG8"
    var_12.update_customer(
        email=var_13,
        current_password=[],
        new_name=-2460.95,
        new_email=var_13,
        new_phone=4220,
    )
    var_26 = customers_.CustomerAccounts()
    var_27 = "sha256/available/Payment amount must be greater than 0"
    var_28 = "a*"
    var_29 = "x%Wj\nV)j"
    var_30 = float
    var_26.register_customer(
        name=var_27, email=var_28, phone=var_29, password=var_30, confirm_password=None
    )


def test_125():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")
    var_16 = customers_.CustomerAccounts()
    var_17 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_18 = int
    var_16.register_customer(
        name=var_17,
        email=var_17,
        phone=var_17,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_18,
    )


def test_126():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = "e7;`X;=H@f^|<Bg"
    var_7.login_customer(email=var_8, password=b"\t\xc8dq_\xc10")
    var_43 = customers_.CustomerAccounts()
    var_44 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_45 = int
    var_43.register_customer(
        name=var_44,
        email=var_44,
        phone=var_44,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_45,
    )


def test_127():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_9 = customers_.CustomerAccounts()
    var_10 = "e7;`X;=H@f^|<Bg"
    var_9.login_customer(email=var_10, password=b"\t\xc8dq_\xc10")
    var_20 = customers_.CustomerAccounts()
    var_21 = "sha256/available/Payment amount must be greater than 0"
    var_22 = "a*"
    var_23 = "x%Wj\nV)j"
    var_24 = float
    var_20.register_customer(
        name=var_21, email=var_22, phone=var_23, password=var_24, confirm_password=None
    )


def test_128():
    var_0 = customers_.CustomerAccounts()
    var_1 = "j/1}Pwv25"
    var_0.update_customer(
        email=var_1,
        current_password={
            "meat and fish": True,
            "Discount cannot be more than subtotal": -2520,
            "Invalid basket data.": 3611,
        },
        new_name=var_1,
        new_email=var_1,
        new_phone=complex(-493.041, -298.8166024),
        confirm_password=var_1,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "dQxG|/*&=xd"
    var_3.login_customer(email=var_4, password=var_3)
    var_29 = customers_.CustomerAccounts()
    var_30 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_31 = int
    var_29.register_customer(
        name=var_30,
        email=var_30,
        phone=var_30,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_31,
    )


def test_129():
    var_0 = customers_.CustomerAccounts()
    var_1 = "j/1}Pwv25"
    var_0.update_customer(
        email=var_1,
        current_password={
            "meat and fish": True,
            "Discount cannot be more than subtotal": -2520,
            "Invalid basket data.": 3611,
        },
        new_name=var_1,
        new_email=var_1,
        new_phone=complex(-493.041, -298.8166024),
        confirm_password=var_1,
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = "e7;`X;=H@f^|<Bg"
    var_7.login_customer(email=var_8, password=b"\t\xc8dq_\xc10")


def test_130():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_8 = customers_.CustomerAccounts()
    var_9 = "N:.t2[0 nC#+wG8"
    var_8.update_customer(
        email=var_9,
        current_password=[],
        new_name=-2460.95,
        new_email=var_9,
        new_phone=4220,
    )
    var_40 = customers_.CustomerAccounts()
    var_41 = "sha256/available/Payment amount must be greater than 0"
    var_42 = "a*"
    var_43 = "x%Wj\nV)j"
    var_44 = float
    var_40.register_customer(
        name=var_41, email=var_42, phone=var_43, password=var_44, confirm_password=None
    )


def test_131():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "S+Sa"
    var_4.login_customer(email=var_5, password=var_5)


def test_132():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")


def test_133():
    var_0 = customers_.CustomerAccounts()
    var_1 = '+1cW]-"J;'
    var_2 = lambda *args, **kwargs: 0
    var_3 = "az yT,ZEiLd;$rq)>ng"
    var_0.update_customer(
        email=var_1,
        current_password=var_0,
        new_name=var_2,
        new_email=var_0,
        new_phone=var_3,
        new_password=var_2,
    )


def test_134():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "e7;`X;=H@f^|<Bg"
    var_3.login_customer(email=var_4, password=b"\t\xc8dq_\xc10")


def test_135():
    var_0 = customers_.CustomerAccounts()
    var_1 = '+1cW]-"J;'
    var_2 = lambda *args, **kwargs: 0
    var_3 = "az yT,ZEiLd;$rq)>ng"
    var_0.update_customer(
        email=var_1,
        current_password=var_0,
        new_name=var_2,
        new_email=var_0,
        new_phone=var_3,
        new_password=var_2,
    )


def test_136():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)


def test_137():
    var_0 = customers_.CustomerAccounts()
    var_1 = "sha256/available/Payment amount must be greater than 0"
    var_2 = "a*"
    var_3 = "x%Wj\nV)j"
    var_4 = float
    var_0.register_customer(
        name=var_1, email=var_2, phone=var_3, password=var_4, confirm_password=None
    )
    var_6 = customers_.CustomerAccounts()
    var_7 = "S+Sa"
    var_6.login_customer(email=var_7, password=var_7)


def test_138():
    var_1 = customers_.CustomerAccounts()
    var_2 = '+1cW]-"J;'
    var_3 = lambda *args, **kwargs: 0
    var_4 = "az yT,ZEiLd;$rq)>ng"
    var_1.update_customer(
        email=var_2,
        current_password=var_1,
        new_name=var_3,
        new_email=var_1,
        new_phone=var_4,
        new_password=var_3,
    )
    var_10 = customers_.CustomerAccounts()
    var_11 = "e7;`X;=H@f^|<Bg"
    var_10.login_customer(email=var_11, password=b"\t\xc8dq_\xc10")


def test_139():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")
    var_47 = customers_.CustomerAccounts()
    var_48 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_49 = int
    var_47.register_customer(
        name=var_48,
        email=var_48,
        phone=var_48,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_49,
    )


def test_140():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_5 = int
    var_3.register_customer(
        name=var_4,
        email=var_4,
        phone=var_4,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_5,
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = "S+Sa"
    var_7.login_customer(email=var_8, password=var_8)


def test_141():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")
    var_8 = customers_.CustomerAccounts()
    var_9 = "sha256/available/Payment amount must be greater than 0"
    var_10 = "a*"
    var_11 = "x%Wj\nV)j"
    var_12 = float
    var_8.register_customer(
        name=var_9, email=var_10, phone=var_11, password=var_12, confirm_password=None
    )


def test_142():
    var_0 = customers_.CustomerAccounts()
    var_1 = "j/1}Pwv25"
    var_0.update_customer(
        email=var_1,
        current_password={
            "meat and fish": True,
            "Discount cannot be more than subtotal": -2520,
            "Invalid basket data.": 3611,
        },
        new_name=var_1,
        new_email=var_1,
        new_phone=complex(-493.041, -298.8166024),
        confirm_password=var_1,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "S+Sa"
    var_3.login_customer(email=var_4, password=var_4)


def test_143():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_5 = customers_.CustomerAccounts()
    var_6 = "N:.t2[0 nC#+wG8"
    var_5.update_customer(
        email=var_6,
        current_password=[],
        new_name=-2460.95,
        new_email=var_6,
        new_phone=4220,
    )


def test_144():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_11 = customers_.CustomerAccounts()
    var_12 = "N:.t2[0 nC#+wG8"
    var_11.update_customer(
        email=var_12,
        current_password=[],
        new_name=-2460.95,
        new_email=var_12,
        new_phone=4220,
    )
    var_14 = customers_.CustomerAccounts()
    var_15 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_16 = int
    var_14.register_customer(
        name=var_15,
        email=var_15,
        phone=var_15,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_16,
    )


def test_145():
    var_0 = customers_.CustomerAccounts()
    var_1 = "e7;`X;=H@f^|<Bg"
    var_0.login_customer(email=var_1, password=b"\t\xc8dq_\xc10")
    var_3 = customers_.CustomerAccounts()
    var_4 = "N:.t2[0 nC#+wG8"
    var_3.update_customer(
        email=var_4,
        current_password=[],
        new_name=-2460.95,
        new_email=var_4,
        new_phone=4220,
    )


def test_146():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = "N:.t2[0 nC#+wG8"
    var_3.update_customer(
        email=var_4,
        current_password=[],
        new_name=-2460.95,
        new_email=var_4,
        new_phone=4220,
    )
    var_6 = customers_.CustomerAccounts()
    var_7 = "sha256/available/Payment amount must be greater than 0"
    var_8 = "a*"
    var_9 = "x%Wj\nV)j"
    var_10 = float
    var_6.register_customer(
        name=var_7, email=var_8, phone=var_9, password=var_10, confirm_password=None
    )


def test_147():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "I=-?"
    var_5 = lambda *args, **kwargs: True
    var_3.login_customer(email=var_4, password=var_5)


def test_148():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_7 = customers_.CustomerAccounts()
    var_8 = "N:.t2[0 nC#+wG8"
    var_7.update_customer(
        email=var_8,
        current_password=[],
        new_name=-2460.95,
        new_email=var_8,
        new_phone=4220,
    )


def test_149():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_5 = customers_.CustomerAccounts()
    var_6 = "N:.t2[0 nC#+wG8"
    var_5.update_customer(
        email=var_6,
        current_password=[],
        new_name=-2460.95,
        new_email=var_6,
        new_phone=4220,
    )
    var_9 = customers_.CustomerAccounts()
    var_10 = "sha256/available/Payment amount must be greater than 0"
    var_11 = "a*"
    var_12 = "x%Wj\nV)j"
    var_13 = float
    var_9.register_customer(
        name=var_10, email=var_11, phone=var_12, password=var_13, confirm_password=None
    )


def test_150():
    var_0 = customers_.CustomerAccounts()
    var_1 = ""
    var_0.update_customer(
        email=var_1,
        current_password="'616xMQP%> qD2",
        new_name=var_1,
        new_email=var_0,
        new_phone=var_1,
        new_password=b"$}@\xc7\xe3\xb3",
        confirm_password=set(),
    )


def test_151():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_4 = customers_.CustomerAccounts()
    var_5 = "N:.t2[0 nC#+wG8"
    var_4.update_customer(
        email=var_5,
        current_password=[],
        new_name=-2460.95,
        new_email=var_5,
        new_phone=4220,
    )


def test_152():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_4 = customers_.CustomerAccounts()
    var_5 = "N:.t2[0 nC#+wG8"
    var_4.update_customer(
        email=var_5,
        current_password=[],
        new_name=-2460.95,
        new_email=var_5,
        new_phone=4220,
    )


def test_153():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_14 = customers_.CustomerAccounts()
    var_15 = "N:.t2[0 nC#+wG8"
    var_14.update_customer(
        email=var_15,
        current_password=[],
        new_name=-2460.95,
        new_email=var_15,
        new_phone=4220,
    )
    var_40 = customers_.CustomerAccounts()
    var_41 = "sha256/available/Payment amount must be greater than 0"
    var_42 = "a*"
    var_43 = "x%Wj\nV)j"
    var_44 = float
    var_40.register_customer(
        name=var_41, email=var_42, phone=var_43, password=var_44, confirm_password=None
    )


def test_154():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "e7;`X;=H@f^|<Bg"
    var_3.login_customer(email=var_4, password=b"\t\xc8dq_\xc10")
    var_14 = customers_.CustomerAccounts()
    var_15 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_16 = int
    var_14.register_customer(
        name=var_15,
        email=var_15,
        phone=var_15,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_16,
    )


def test_155():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_8 = customers_.CustomerAccounts()
    var_9 = "sha256/available/Payment amount must be greater than 0"
    var_10 = "a*"
    var_11 = "x%Wj\nV)j"
    var_12 = float
    var_8.register_customer(
        name=var_9, email=var_10, phone=var_11, password=var_12, confirm_password=None
    )


def test_156():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_8 = customers_.CustomerAccounts()
    var_9 = "N:.t2[0 nC#+wG8"
    var_8.update_customer(
        email=var_9,
        current_password=[],
        new_name=-2460.95,
        new_email=var_9,
        new_phone=4220,
    )


def test_157():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )


def test_158():
    var_0 = customers_.CustomerAccounts()
    var_1 = "sha256/available/Payment amount must be greater than 0"
    var_2 = "a*"
    var_3 = "x%Wj\nV)j"
    var_4 = float
    var_0.register_customer(
        name=var_1, email=var_2, phone=var_3, password=var_4, confirm_password=None
    )
    var_6 = customers_.CustomerAccounts()
    var_7 = "N:.t2[0 nC#+wG8"
    var_6.update_customer(
        email=var_7,
        current_password=[],
        new_name=-2460.95,
        new_email=var_7,
        new_phone=4220,
    )
    var_10 = customers_.CustomerAccounts()
    var_11 = "e7;`X;=H@f^|<Bg"
    var_10.login_customer(email=var_11, password=b"\t\xc8dq_\xc10")


def test_159():
    var_0 = customers_.CustomerAccounts()
    var_1 = "j/1}Pwv25"
    var_0.update_customer(
        email=var_1,
        current_password={
            "meat and fish": True,
            "Discount cannot be more than subtotal": -2520,
            "Invalid basket data.": 3611,
        },
        new_name=var_1,
        new_email=var_1,
        new_phone=complex(-493.041, -298.8166024),
        confirm_password=var_1,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "dQxG|/*&=xd"
    var_3.login_customer(email=var_4, password=var_3)


def test_160():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = "e7;`X;=H@f^|<Bg"
    var_7.login_customer(email=var_8, password=b"\t\xc8dq_\xc10")


def test_161():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_8 = customers_.CustomerAccounts()
    var_9 = ""
    var_8.update_customer(
        email=var_9,
        current_password="'616xMQP%> qD2",
        new_name=var_9,
        new_email=var_8,
        new_phone=var_9,
        new_password=b"$}@\xc7\xe3\xb3",
        confirm_password=set(),
    )


def test_162():
    var_0 = customers_.CustomerAccounts()
    var_1 = '+1cW]-"J;'
    var_2 = lambda *args, **kwargs: 0
    var_3 = "az yT,ZEiLd;$rq)>ng"
    var_0.update_customer(
        email=var_1,
        current_password=var_0,
        new_name=var_2,
        new_email=var_0,
        new_phone=var_3,
        new_password=var_2,
    )
    var_5 = customers_.CustomerAccounts()
    var_6 = "dQxG|/*&=xd"
    var_5.login_customer(email=var_6, password=var_5)


def test_163():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")


def test_164():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_13 = customers_.CustomerAccounts()
    var_14 = "N:.t2[0 nC#+wG8"
    var_13.update_customer(
        email=var_14,
        current_password=[],
        new_name=-2460.95,
        new_email=var_14,
        new_phone=4220,
    )
    var_41 = customers_.CustomerAccounts()
    var_42 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_43 = int
    var_41.register_customer(
        name=var_42,
        email=var_42,
        phone=var_42,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_43,
    )


def test_165():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )


def test_166():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)


def test_167():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_8 = customers_.CustomerAccounts()
    var_9 = "e7;`X;=H@f^|<Bg"
    var_8.login_customer(email=var_9, password=b"\t\xc8dq_\xc10")
    var_50 = customers_.CustomerAccounts()
    var_51 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_52 = int
    var_50.register_customer(
        name=var_51,
        email=var_51,
        phone=var_51,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_52,
    )


def test_168():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")


def test_169():
    var_1 = customers_.CustomerAccounts()
    var_2 = "N:.t2[0 nC#+wG8"
    var_1.update_customer(
        email=var_2,
        current_password=[],
        new_name=-2460.95,
        new_email=var_2,
        new_phone=4220,
    )
    var_11 = customers_.CustomerAccounts()
    var_12 = "e7;`X;=H@f^|<Bg"
    var_11.login_customer(email=var_12, password=b"\t\xc8dq_\xc10")


def test_170():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")


def test_171():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")
    var_10 = customers_.CustomerAccounts()
    var_11 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_12 = int
    var_10.register_customer(
        name=var_11,
        email=var_11,
        phone=var_11,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_12,
    )


def test_172():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_8 = customers_.CustomerAccounts()
    var_9 = ""
    var_8.update_customer(
        email=var_9,
        current_password="'616xMQP%> qD2",
        new_name=var_9,
        new_email=var_8,
        new_phone=var_9,
        new_password=b"$}@\xc7\xe3\xb3",
        confirm_password=set(),
    )


def test_173():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_17 = customers_.CustomerAccounts()
    var_18 = "N:.t2[0 nC#+wG8"
    var_17.update_customer(
        email=var_18,
        current_password=[],
        new_name=-2460.95,
        new_email=var_18,
        new_phone=4220,
    )
    var_38 = customers_.CustomerAccounts()
    var_39 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_40 = int
    var_38.register_customer(
        name=var_39,
        email=var_39,
        phone=var_39,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_40,
    )


def test_174():
    var_1 = customers_.CustomerAccounts()
    var_2 = "S+Sa"
    var_1.login_customer(email=var_2, password=var_2)
    var_8 = customers_.CustomerAccounts()
    var_9 = "N:.t2[0 nC#+wG8"
    var_8.update_customer(
        email=var_9,
        current_password=[],
        new_name=-2460.95,
        new_email=var_9,
        new_phone=4220,
    )


def test_175():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)


def test_176():
    var_0 = customers_.CustomerAccounts()
    var_1 = "^H$msWoL\x0c:39e8M*t"
    var_2 = "4\x0c@:?aEZ5"
    var_0.update_customer(
        email=var_1,
        current_password=var_1,
        new_name=var_1,
        new_email=var_1,
        new_phone=var_2,
    )


def test_177():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_8 = "Invalid phone number,Expiry month must be between 01 and 12"
    var_0.login_customer(email=var_8, password=())


def test_178():
    var_0 = customers_.CustomerAccounts()
    var_1 = '+1cW]-"J;'
    var_2 = lambda *args, **kwargs: 0
    var_3 = "az yT,ZEiLd;$rq)>ng"
    var_0.update_customer(
        email=var_1,
        current_password=var_0,
        new_name=var_2,
        new_email=var_0,
        new_phone=var_3,
        new_password=var_2,
    )
    var_8 = customers_.CustomerAccounts()
    var_9 = "e7;`X;=H@f^|<Bg"
    var_8.login_customer(email=var_9, password=b"\t\xc8dq_\xc10")


def test_179():
    var_0 = customers_.CustomerAccounts()
    var_1 = "I=-?"
    var_2 = lambda *args, **kwargs: True
    var_0.login_customer(email=var_1, password=var_2)
    var_4 = customers_.CustomerAccounts()
    var_5 = "N:.t2[0 nC#+wG8"
    var_4.update_customer(
        email=var_5,
        current_password=[],
        new_name=-2460.95,
        new_email=var_5,
        new_phone=4220,
    )


def test_180():
    var_0 = customers_.CustomerAccounts()
    var_1 = "^H$msWoL\x0c:39e8M*t"
    var_2 = "4\x0c@:?aEZ5"
    var_0.update_customer(
        email=var_1,
        current_password=var_1,
        new_name=var_1,
        new_email=var_1,
        new_phone=var_2,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "S+Sa"
    var_4.login_customer(email=var_5, password=var_5)


def test_181():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "a"
    var_5 = 'kKf"]!c#?8]\\Ixfk'
    var_3.register_customer(
        name=var_4, email=var_4, phone=var_4, password=var_1, confirm_password=var_5
    )


def test_182():
    var_0 = customers_.CustomerAccounts()
    var_1 = "e7;`X;=H@f^|<Bg"
    var_0.login_customer(email=var_1, password=b"\t\xc8dq_\xc10")
    var_3 = customers_.CustomerAccounts()
    var_4 = "N:.t2[0 nC#+wG8"
    var_3.update_customer(
        email=var_4,
        current_password=[],
        new_name=-2460.95,
        new_email=var_4,
        new_phone=4220,
    )


def test_183():
    var_0 = customers_.CustomerAccounts()
    var_1 = "e7;`X;=H@f^|<Bg"
    var_0.login_customer(email=var_1, password=b"\t\xc8dq_\xc10")
    var_4 = "dQxG|/*&=xd"
    var_6 = customers_.CustomerAccounts()
    var_7 = "e7;`X;=H@f^|<Bg"
    var_10 = "Invalid item data.-Account locked after 3 failed attempts"
    var_11 = "Invalid product information."
    var_6.register_customer(
        name=var_10, email=var_4, phone=var_7, password=var_11, confirm_password=var_4
    )


def test_184():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_5 = int
    var_3.register_customer(
        name=var_4,
        email=var_4,
        phone=var_4,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_5,
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = "dQxG|/*&=xd"
    var_7.login_customer(email=var_8, password=var_7)


def test_185():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")


def test_186():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "dQxG|/*&=xd"
    var_3.login_customer(email=var_4, password=var_3)


def test_187():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_4 = customers_.CustomerAccounts()
    var_5 = "N:.t2[0 nC#+wG8"
    var_4.update_customer(
        email=var_5,
        current_password=[],
        new_name=-2460.95,
        new_email=var_5,
        new_phone=4220,
    )
    var_19 = customers_.CustomerAccounts()
    var_20 = "sha256/available/Payment amount must be greater than 0"
    var_21 = "a*"
    var_22 = "x%Wj\nV)j"
    var_23 = float
    var_19.register_customer(
        name=var_20, email=var_21, phone=var_22, password=var_23, confirm_password=None
    )


def test_188():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "a"
    var_5 = 'kKf"]!c#?8]\\Ixfk'
    var_3.register_customer(
        name=var_4, email=var_4, phone=var_4, password=var_1, confirm_password=var_5
    )
    var_7 = "[\\w.+-]+@[\\w.-]+\\.[A-Za-z]{2,}:Maximum stock must be a positive integer:max_quantity"
    var_3.login_customer(email=var_1, password=var_7)


def test_189():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_8 = customers_.CustomerAccounts()
    var_9 = "N:.t2[0 nC#+wG8"
    var_8.update_customer(
        email=var_9,
        current_password=[],
        new_name=-2460.95,
        new_email=var_9,
        new_phone=4220,
    )
    var_26 = customers_.CustomerAccounts()
    var_27 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_28 = int
    var_26.register_customer(
        name=var_27,
        email=var_27,
        phone=var_27,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_28,
    )


def test_190():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_14 = customers_.CustomerAccounts()
    var_15 = "e7;`X;=H@f^|<Bg"
    var_14.login_customer(email=var_15, password=b"\t\xc8dq_\xc10")


def test_191():
    var_0 = customers_.CustomerAccounts()
    var_1 = "^H$msWoL\x0c:39e8M*t"
    var_2 = "4\x0c@:?aEZ5"
    var_0.update_customer(
        email=var_1,
        current_password=var_1,
        new_name=var_1,
        new_email=var_1,
        new_phone=var_2,
    )
    var_5 = "N:.t2[0 nC#+wG8"
    var_7 = customers_.CustomerAccounts()
    var_8 = "a"
    var_9 = 'kKf"]!c#?8]\\Ixfk'
    var_7.register_customer(
        name=var_8, email=var_8, phone=var_8, password=var_5, confirm_password=var_9
    )


def test_192():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_7 = customers_.CustomerAccounts()
    var_8 = "N:.t2[0 nC#+wG8"
    var_7.update_customer(
        email=var_8,
        current_password=[],
        new_name=-2460.95,
        new_email=var_8,
        new_phone=4220,
    )
    var_10 = customers_.CustomerAccounts()
    var_11 = "a"
    var_12 = 'kKf"]!c#?8]\\Ixfk'
    var_10.register_customer(
        name=var_11, email=var_11, phone=var_11, password=var_8, confirm_password=var_12
    )


def test_193():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = '+1cW]-"J;'
    var_5 = lambda *args, **kwargs: 0
    var_6 = "az yT,ZEiLd;$rq)>ng"
    var_3.update_customer(
        email=var_4,
        current_password=var_3,
        new_name=var_5,
        new_email=var_3,
        new_phone=var_6,
        new_password=var_5,
    )
    var_20 = "N:.t2[0 nC#+wG8"
    var_22 = customers_.CustomerAccounts()
    var_23 = "a"
    var_24 = 'kKf"]!c#?8]\\Ixfk'
    var_22.register_customer(
        name=var_23,
        email=var_23,
        phone=var_23,
        password=var_20,
        confirm_password=var_24,
    )


def test_194():
    var_0 = customers_.CustomerAccounts()
    var_1 = "I=-?"
    var_2 = lambda *args, **kwargs: True
    var_0.login_customer(email=var_1, password=var_2)
    var_7 = customers_.CustomerAccounts()
    var_8 = '+1cW]-"J;'
    var_9 = lambda *args, **kwargs: 0
    var_10 = "az yT,ZEiLd;$rq)>ng"
    var_7.update_customer(
        email=var_8,
        current_password=var_7,
        new_name=var_9,
        new_email=var_7,
        new_phone=var_10,
        new_password=var_9,
    )


def test_195():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_4 = customers_.CustomerAccounts()
    var_5 = "N:.t2[0 nC#+wG8"
    var_4.update_customer(
        email=var_5,
        current_password=[],
        new_name=-2460.95,
        new_email=var_5,
        new_phone=4220,
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = "a"
    var_9 = 'kKf"]!c#?8]\\Ixfk'
    var_7.register_customer(
        name=var_8, email=var_8, phone=var_8, password=var_5, confirm_password=var_9
    )


def test_196():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "e7;`X;=H@f^|<Bg"
    var_3.login_customer(email=var_4, password=b"\t\xc8dq_\xc10")


def test_197():
    var_0 = customers_.CustomerAccounts()
    var_1 = '^l\x0bzAxwr4.#|"'
    var_2 = "Invalid delivery reference/category/Expiry month must be between 01 and 12/Discount: -£"
    var_3 = '"i1ot'
    var_4 = "damaged,Invalid product barcode"
    var_0.update_customer(
        email=var_1,
        current_password=var_2,
        new_name=var_3,
        new_email=var_1,
        new_phone=var_4,
    )


def test_198():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_3 = customers_.CustomerAccounts()
    var_4 = "N:.t2[0 nC#+wG8"
    var_3.update_customer(
        email=var_4,
        current_password=[],
        new_name=-2460.95,
        new_email=var_4,
        new_phone=4220,
    )
    var_6 = customers_.CustomerAccounts()
    var_7 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_8 = int
    var_6.register_customer(
        name=var_7,
        email=var_7,
        phone=var_7,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_8,
    )


def test_199():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "a"
    var_5 = 'kKf"]!c#?8]\\Ixfk'
    var_3.register_customer(
        name=var_4, email=var_4, phone=var_4, password=var_1, confirm_password=var_5
    )
    var_7 = "[\\w.+-]+@[\\w.-]+\\.[A-Za-z]{2,}:Maximum stock must be a positive integer:max_quantity"
    var_3.login_customer(email=var_1, password=var_7)


def test_200():
    var_0 = customers_.CustomerAccounts()
    var_1 = ""
    var_0.update_customer(
        email=var_1,
        current_password="'616xMQP%> qD2",
        new_name=var_1,
        new_email=var_0,
        new_phone=var_1,
        new_password=b"$}@\xc7\xe3\xb3",
        confirm_password=set(),
    )


def test_201():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_16 = customers_.CustomerAccounts()
    var_17 = "j/1}Pwv25"
    var_16.update_customer(
        email=var_17,
        current_password={
            "meat and fish": True,
            "Discount cannot be more than subtotal": -2520,
            "Invalid basket data.": 3611,
        },
        new_name=var_17,
        new_email=var_17,
        new_phone=complex(-493.041, -298.8166024),
        confirm_password=var_17,
    )


def test_202():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)


def test_203():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_26 = customers_.CustomerAccounts()
    var_27 = "N:.t2[0 nC#+wG8"
    var_26.update_customer(
        email=var_27,
        current_password=[],
        new_name=-2460.95,
        new_email=var_27,
        new_phone=4220,
    )
    var_31 = "N:.t2[0 nC#+wG8"
    var_33 = customers_.CustomerAccounts()
    var_34 = "a"
    var_35 = 'kKf"]!c#?8]\\Ixfk'
    var_33.register_customer(
        name=var_34,
        email=var_34,
        phone=var_34,
        password=var_31,
        confirm_password=var_35,
    )


def test_204():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "a"
    var_5 = 'kKf"]!c#?8]\\Ixfk'
    var_3.register_customer(
        name=var_4, email=var_4, phone=var_4, password=var_1, confirm_password=var_5
    )
    var_7 = "[\\w.+-]+@[\\w.-]+\\.[A-Za-z]{2,}:Maximum stock must be a positive integer:max_quantity"
    var_3.login_customer(email=var_1, password=var_7)


def test_205():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")
    var_37 = "N:.t2[0 nC#+wG8"
    var_39 = customers_.CustomerAccounts()
    var_40 = "a"
    var_41 = 'kKf"]!c#?8]\\Ixfk'
    var_39.register_customer(
        name=var_40,
        email=var_40,
        phone=var_40,
        password=var_37,
        confirm_password=var_41,
    )


def test_206():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_12 = customers_.CustomerAccounts()
    var_13 = '^l\x0bzAxwr4.#|"'
    var_14 = "Invalid delivery reference/category/Expiry month must be between 01 and 12/Discount: -£"
    var_15 = '"i1ot'
    var_16 = "damaged,Invalid product barcode"
    var_12.update_customer(
        email=var_13,
        current_password=var_14,
        new_name=var_15,
        new_email=var_13,
        new_phone=var_16,
    )
    var_31 = customers_.CustomerAccounts()
    var_32 = "sha256/available/Payment amount must be greater than 0"
    var_33 = "a*"
    var_34 = "x%Wj\nV)j"
    var_35 = float
    var_31.register_customer(
        name=var_32, email=var_33, phone=var_34, password=var_35, confirm_password=None
    )


def test_207():
    var_0 = customers_.CustomerAccounts()
    var_1 = ""
    var_0.update_customer(
        email=var_1,
        current_password="'616xMQP%> qD2",
        new_name=var_1,
        new_email=var_0,
        new_phone=var_1,
        new_password=b"$}@\xc7\xe3\xb3",
        confirm_password=set(),
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "I=-?"
    var_5 = lambda *args, **kwargs: True
    var_3.login_customer(email=var_4, password=var_5)
    var_16 = customers_.CustomerAccounts()
    var_17 = "sha256/available/Payment amount must be greater than 0"
    var_18 = "a*"
    var_19 = "x%Wj\nV)j"
    var_20 = float
    var_16.register_customer(
        name=var_17, email=var_18, phone=var_19, password=var_20, confirm_password=None
    )


def test_208():
    var_0 = customers_.CustomerAccounts()
    var_1 = '^l\x0bzAxwr4.#|"'
    var_2 = "Invalid delivery reference/category/Expiry month must be between 01 and 12/Discount: -£"
    var_3 = '"i1ot'
    var_4 = "damaged,Invalid product barcode"
    var_0.update_customer(
        email=var_1,
        current_password=var_2,
        new_name=var_3,
        new_email=var_1,
        new_phone=var_4,
    )


def test_209():
    var_1 = customers_.CustomerAccounts()
    var_2 = "I=-?"
    var_3 = lambda *args, **kwargs: True
    var_1.login_customer(email=var_2, password=var_3)
    var_5 = customers_.CustomerAccounts()
    var_6 = "N:.t2[0 nC#+wG8"
    var_5.update_customer(
        email=var_6,
        current_password=[],
        new_name=-2460.95,
        new_email=var_6,
        new_phone=4220,
    )
    var_15 = "N:.t2[0 nC#+wG8"
    var_17 = customers_.CustomerAccounts()
    var_18 = "a"
    var_19 = 'kKf"]!c#?8]\\Ixfk'
    var_17.register_customer(
        name=var_18,
        email=var_18,
        phone=var_18,
        password=var_15,
        confirm_password=var_19,
    )


def test_210():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")
    var_22 = "N:.t2[0 nC#+wG8"
    var_24 = customers_.CustomerAccounts()
    var_25 = "a"
    var_26 = 'kKf"]!c#?8]\\Ixfk'
    var_24.register_customer(
        name=var_25,
        email=var_25,
        phone=var_25,
        password=var_22,
        confirm_password=var_26,
    )


def test_211():
    var_0 = customers_.CustomerAccounts()
    var_1 = "e7;`X;=H@f^|<Bg"
    var_0.login_customer(email=var_1, password=b"\t\xc8dq_\xc10")
    var_7 = customers_.CustomerAccounts()
    var_8 = ""
    var_7.update_customer(
        email=var_8,
        current_password="'616xMQP%> qD2",
        new_name=var_8,
        new_email=var_7,
        new_phone=var_8,
        new_password=b"$}@\xc7\xe3\xb3",
        confirm_password=set(),
    )


def test_212():
    var_0 = customers_.CustomerAccounts()
    var_1 = "I=-?"
    var_2 = lambda *args, **kwargs: True
    var_0.login_customer(email=var_1, password=var_2)
    var_8 = customers_.CustomerAccounts()
    var_9 = "N:.t2[0 nC#+wG8"
    var_8.update_customer(
        email=var_9,
        current_password=[],
        new_name=-2460.95,
        new_email=var_9,
        new_phone=4220,
    )
    var_11 = customers_.CustomerAccounts()
    var_12 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_13 = int
    var_11.register_customer(
        name=var_12,
        email=var_12,
        phone=var_12,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_13,
    )


def test_213():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)


def test_214():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_24 = customers_.CustomerAccounts()
    var_25 = "N:.t2[0 nC#+wG8"
    var_24.update_customer(
        email=var_25,
        current_password=[],
        new_name=-2460.95,
        new_email=var_25,
        new_phone=4220,
    )


def test_215():
    var_0 = customers_.CustomerAccounts()
    var_1 = '^l\x0bzAxwr4.#|"'
    var_2 = "Invalid delivery reference/category/Expiry month must be between 01 and 12/Discount: -£"
    var_3 = '"i1ot'
    var_4 = "damaged,Invalid product barcode"
    var_0.update_customer(
        email=var_1,
        current_password=var_2,
        new_name=var_3,
        new_email=var_1,
        new_phone=var_4,
    )
    var_8 = "N:.t2[0 nC#+wG8"
    var_10 = customers_.CustomerAccounts()
    var_11 = "a"
    var_12 = 'kKf"]!c#?8]\\Ixfk'
    var_10.register_customer(
        name=var_11, email=var_11, phone=var_11, password=var_8, confirm_password=var_12
    )
    var_14 = "[\\w.+-]+@[\\w.-]+\\.[A-Za-z]{2,}:Maximum stock must be a positive integer:max_quantity"
    var_10.login_customer(email=var_8, password=var_14)


def test_216():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_9 = customers_.CustomerAccounts()
    var_10 = '^l\x0bzAxwr4.#|"'
    var_11 = "Invalid delivery reference/category/Expiry month must be between 01 and 12/Discount: -£"
    var_12 = '"i1ot'
    var_13 = "damaged,Invalid product barcode"
    var_9.update_customer(
        email=var_10,
        current_password=var_11,
        new_name=var_12,
        new_email=var_10,
        new_phone=var_13,
    )


def test_217():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_9 = customers_.CustomerAccounts()
    var_10 = "N:.t2[0 nC#+wG8"
    var_9.update_customer(
        email=var_10,
        current_password=[],
        new_name=-2460.95,
        new_email=var_10,
        new_phone=4220,
    )


def test_218():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_11 = customers_.CustomerAccounts()
    var_12 = "e7;`X;=H@f^|<Bg"
    var_11.login_customer(email=var_12, password=b"\t\xc8dq_\xc10")
    var_24 = customers_.CustomerAccounts()
    var_25 = "sha256/available/Payment amount must be greater than 0"
    var_26 = "a*"
    var_27 = "x%Wj\nV)j"
    var_28 = float
    var_24.register_customer(
        name=var_25, email=var_26, phone=var_27, password=var_28, confirm_password=None
    )


def test_219():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_7 = customers_.CustomerAccounts()
    var_8 = ""
    var_7.update_customer(
        email=var_8,
        current_password="'616xMQP%> qD2",
        new_name=var_8,
        new_email=var_7,
        new_phone=var_8,
        new_password=b"$}@\xc7\xe3\xb3",
        confirm_password=set(),
    )
    var_29 = "N:.t2[0 nC#+wG8"
    var_31 = customers_.CustomerAccounts()
    var_32 = "a"
    var_33 = 'kKf"]!c#?8]\\Ixfk'
    var_31.register_customer(
        name=var_32,
        email=var_32,
        phone=var_32,
        password=var_29,
        confirm_password=var_33,
    )


def test_220():
    var_0 = customers_.CustomerAccounts()
    var_1 = "j/1}Pwv25"
    var_0.update_customer(
        email=var_1,
        current_password={
            "meat and fish": True,
            "Discount cannot be more than subtotal": -2520,
            "Invalid basket data.": 3611,
        },
        new_name=var_1,
        new_email=var_1,
        new_phone=complex(-493.041, -298.8166024),
        confirm_password=var_1,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "S+Sa"
    var_3.login_customer(email=var_4, password=var_4)


def test_221():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "a"
    var_5 = 'kKf"]!c#?8]\\Ixfk'
    var_3.register_customer(
        name=var_4, email=var_4, phone=var_4, password=var_1, confirm_password=var_5
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = "e7;`X;=H@f^|<Bg"
    var_7.login_customer(email=var_8, password=b"\t\xc8dq_\xc10")


def test_222():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")
    var_13 = customers_.CustomerAccounts()
    var_21 = "4Z6o<PRbb(w52Sl7#:Y"
    var_22 = "success"
    var_23 = "<rZ9"
    var_13.register_customer(
        name=var_5, email=var_21, phone=var_22, password=var_23, confirm_password=var_0
    )


def test_223():
    var_0 = customers_.CustomerAccounts()
    var_1 = "gTQ4bX4ui$ZUuP_"
    var_2 = "B,"
    var_0.register_customer(
        name=var_1, email="1M\\lt", phone=var_2, password=var_1, confirm_password=var_2
    )


def test_224():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_5 = customers_.CustomerAccounts()
    var_6 = "N:.t2[0 nC#+wG8"
    var_5.update_customer(
        email=var_6,
        current_password=[],
        new_name=-2460.95,
        new_email=var_6,
        new_phone=4220,
    )
    var_30 = customers_.CustomerAccounts()
    var_31 = "sha256/available/Payment amount must be greater than 0"
    var_32 = "a*"
    var_33 = "x%Wj\nV)j"
    var_34 = float
    var_30.register_customer(
        name=var_31, email=var_32, phone=var_33, password=var_34, confirm_password=None
    )


def test_225():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "e7;`X;=H@f^|<Bg"
    var_3.login_customer(email=var_4, password=b"\t\xc8dq_\xc10")


def test_226():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")


def test_227():
    var_0 = customers_.CustomerAccounts()
    var_1 = ""
    var_0.update_customer(
        email=var_1,
        current_password="'616xMQP%> qD2",
        new_name=var_1,
        new_email=var_0,
        new_phone=var_1,
        new_password=b"$}@\xc7\xe3\xb3",
        confirm_password=set(),
    )
    var_8 = customers_.CustomerAccounts()
    var_9 = "sha256/available/Payment amount must be greater than 0"
    var_10 = "a*"
    var_11 = "x%Wj\nV)j"
    var_12 = float
    var_8.register_customer(
        name=var_9, email=var_10, phone=var_11, password=var_12, confirm_password=None
    )
    var_14 = customers_.CustomerAccounts()
    var_15 = "dQxG|/*&=xd"
    var_14.login_customer(email=var_15, password=var_14)


def test_228():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_6 = customers_.CustomerAccounts()
    var_7 = "dQxG|/*&=xd"
    var_6.login_customer(email=var_7, password=var_6)
    var_16 = "N:.t2[0 nC#+wG8"
    var_18 = customers_.CustomerAccounts()
    var_19 = "a"
    var_20 = 'kKf"]!c#?8]\\Ixfk'
    var_18.register_customer(
        name=var_19,
        email=var_19,
        phone=var_19,
        password=var_16,
        confirm_password=var_20,
    )


def test_229():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = "N:.t2[0 nC#+wG8"
    var_3.update_customer(
        email=var_4,
        current_password=[],
        new_name=-2460.95,
        new_email=var_4,
        new_phone=4220,
    )
    var_23 = customers_.CustomerAccounts()
    var_24 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_25 = int
    var_23.register_customer(
        name=var_24,
        email=var_24,
        phone=var_24,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_25,
    )


def test_230():
    var_0 = customers_.CustomerAccounts()
    var_1 = ""
    var_0.update_customer(
        email=var_1,
        current_password="'616xMQP%> qD2",
        new_name=var_1,
        new_email=var_0,
        new_phone=var_1,
        new_password=b"$}@\xc7\xe3\xb3",
        confirm_password=set(),
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "dQxG|/*&=xd"
    var_3.login_customer(email=var_4, password=var_3)


def test_231():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_6 = customers_.CustomerAccounts()
    var_7 = "sha256/available/Payment amount must be greater than 0"
    var_8 = "a*"
    var_9 = "x%Wj\nV)j"
    var_10 = float
    var_6.register_customer(
        name=var_7, email=var_8, phone=var_9, password=var_10, confirm_password=None
    )
    var_12 = customers_.CustomerAccounts()
    var_13 = "S+Sa"
    var_12.login_customer(email=var_13, password=var_13)


def test_232():
    var_1 = customers_.CustomerAccounts()
    var_2 = "N:.t2[0 nC#+wG8"
    var_1.update_customer(
        email=var_2,
        current_password=[],
        new_name=-2460.95,
        new_email=var_2,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "a"
    var_6 = 'kKf"]!c#?8]\\Ixfk'
    var_4.register_customer(
        name=var_5, email=var_5, phone=var_5, password=var_2, confirm_password=var_6
    )
    var_8 = customers_.CustomerAccounts()
    var_9 = "S+Sa"
    var_8.login_customer(email=var_9, password=var_9)


def test_233():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_5 = int
    var_3.register_customer(
        name=var_4,
        email=var_4,
        phone=var_4,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_5,
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = "dQxG|/*&=xd"
    var_7.login_customer(email=var_8, password=var_7)


def test_234():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_9 = customers_.CustomerAccounts()
    var_10 = "N:.t2[0 nC#+wG8"
    var_9.update_customer(
        email=var_10,
        current_password=[],
        new_name=-2460.95,
        new_email=var_10,
        new_phone=4220,
    )
    var_16 = customers_.CustomerAccounts()
    var_17 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_18 = int
    var_16.register_customer(
        name=var_17,
        email=var_17,
        phone=var_17,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_18,
    )


def test_235():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "a"
    var_5 = 'kKf"]!c#?8]\\Ixfk'
    var_3.register_customer(
        name=var_4, email=var_4, phone=var_4, password=var_1, confirm_password=var_5
    )
    var_11 = customers_.CustomerAccounts()
    var_12 = "e7;`X;=H@f^|<Bg"
    var_11.login_customer(email=var_12, password=b"\t\xc8dq_\xc10")


def test_236():
    var_0 = customers_.CustomerAccounts()
    var_1 = "j/1}Pwv25"
    var_0.update_customer(
        email=var_1,
        current_password={
            "meat and fish": True,
            "Discount cannot be more than subtotal": -2520,
            "Invalid basket data.": 3611,
        },
        new_name=var_1,
        new_email=var_1,
        new_phone=complex(-493.041, -298.8166024),
        confirm_password=var_1,
    )


def test_237():
    var_0 = customers_.CustomerAccounts()
    var_1 = '+1cW]-"J;'
    var_2 = lambda *args, **kwargs: 0
    var_3 = "az yT,ZEiLd;$rq)>ng"
    var_0.update_customer(
        email=var_1,
        current_password=var_0,
        new_name=var_2,
        new_email=var_0,
        new_phone=var_3,
        new_password=var_2,
    )
    var_12 = customers_.CustomerAccounts()
    var_13 = "e7;`X;=H@f^|<Bg"
    var_12.login_customer(email=var_13, password=b"\t\xc8dq_\xc10")
    var_16 = customers_.CustomerAccounts()
    var_17 = "gTQ4bX4ui$ZUuP_"
    var_18 = "B,"
    var_16.register_customer(
        name=var_17,
        email="1M\\lt",
        phone=var_18,
        password=var_17,
        confirm_password=var_18,
    )


def test_238():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)


def test_239():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "e7;`X;=H@f^|<Bg"
    var_3.login_customer(email=var_4, password=b"\t\xc8dq_\xc10")
    var_9 = "N:.t2[0 nC#+wG8"
    var_11 = customers_.CustomerAccounts()
    var_12 = "a"
    var_13 = 'kKf"]!c#?8]\\Ixfk'
    var_11.register_customer(
        name=var_12, email=var_12, phone=var_12, password=var_9, confirm_password=var_13
    )


def test_240():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_6 = customers_.CustomerAccounts()
    var_7 = "e7;`X;=H@f^|<Bg"
    var_10 = "bakery"
    var_12 = "Y"
    var_6.update_customer(
        email=var_10,
        current_password=var_10,
        new_name=var_10,
        new_email=var_7,
        new_phone=var_12,
    )


def test_241():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "e7;`X;=H@f^|<Bg"
    var_3.login_customer(email=var_4, password=b"\t\xc8dq_\xc10")
    var_8 = customers_.CustomerAccounts()
    var_9 = "sha256/available/Payment amount must be greater than 0"
    var_10 = "a*"
    var_11 = "x%Wj\nV)j"
    var_12 = float
    var_8.register_customer(
        name=var_9, email=var_10, phone=var_11, password=var_12, confirm_password=None
    )


def test_242():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_13 = customers_.CustomerAccounts()
    var_14 = "gTQ4bX4ui$ZUuP_"
    var_15 = "B,"
    var_13.register_customer(
        name=var_14,
        email="1M\\lt",
        phone=var_15,
        password=var_14,
        confirm_password=var_15,
    )


def test_243():
    var_0 = customers_.CustomerAccounts()
    var_1 = "e7;`X;=H@f^|<Bg"
    var_0.login_customer(email=var_1, password=b"\t\xc8dq_\xc10")
    var_3 = customers_.CustomerAccounts()
    var_4 = "N:.t2[0 nC#+wG8"
    var_3.update_customer(
        email=var_4,
        current_password=[],
        new_name=-2460.95,
        new_email=var_4,
        new_phone=4220,
    )
    var_6 = customers_.CustomerAccounts()
    var_7 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_8 = int
    var_6.register_customer(
        name=var_7,
        email=var_7,
        phone=var_7,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_8,
    )


def test_244():
    var_0 = customers_.CustomerAccounts()
    var_1 = "j/1}Pwv25"
    var_0.update_customer(
        email=var_1,
        current_password={
            "meat and fish": True,
            "Discount cannot be more than subtotal": -2520,
            "Invalid basket data.": 3611,
        },
        new_name=var_1,
        new_email=var_1,
        new_phone=complex(-493.041, -298.8166024),
        confirm_password=var_1,
    )


def test_245():
    var_0 = customers_.CustomerAccounts()
    var_1 = ""
    var_0.update_customer(
        email=var_1,
        current_password="'616xMQP%> qD2",
        new_name=var_1,
        new_email=var_0,
        new_phone=var_1,
        new_password=b"$}@\xc7\xe3\xb3",
        confirm_password=set(),
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = "S+Sa"
    var_7.login_customer(email=var_8, password=var_8)


def test_246():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_19 = customers_.CustomerAccounts()
    var_20 = "N:.t2[0 nC#+wG8"
    var_19.update_customer(
        email=var_20,
        current_password=[],
        new_name=-2460.95,
        new_email=var_20,
        new_phone=4220,
    )


def test_247():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")
    var_10 = "N:.t2[0 nC#+wG8"
    var_12 = customers_.CustomerAccounts()
    var_13 = "a"
    var_14 = 'kKf"]!c#?8]\\Ixfk'
    var_12.register_customer(
        name=var_13,
        email=var_13,
        phone=var_13,
        password=var_10,
        confirm_password=var_14,
    )


def test_248():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_7 = customers_.CustomerAccounts()
    var_8 = "^H$msWoL\x0c:39e8M*t"
    var_9 = "4\x0c@:?aEZ5"
    var_7.update_customer(
        email=var_8,
        current_password=var_8,
        new_name=var_8,
        new_email=var_8,
        new_phone=var_9,
    )


def test_249():
    var_0 = customers_.CustomerAccounts()
    var_1 = "^H$msWoL\x0c:39e8M*t"
    var_2 = "4\x0c@:?aEZ5"
    var_0.update_customer(
        email=var_1,
        current_password=var_1,
        new_name=var_1,
        new_email=var_1,
        new_phone=var_2,
    )
    var_5 = "N:.t2[0 nC#+wG8"
    var_7 = customers_.CustomerAccounts()
    var_8 = "a"
    var_9 = 'kKf"]!c#?8]\\Ixfk'
    var_7.register_customer(
        name=var_8, email=var_8, phone=var_8, password=var_5, confirm_password=var_9
    )
    var_11 = customers_.CustomerAccounts()
    var_12 = "S+Sa"
    var_11.login_customer(email=var_12, password=var_12)
    var_16 = customers_.CustomerAccounts()
    var_22 = "HEk\x0cd/:UjX\x0c>wT,B"
    var_16.login_customer(email=var_22, password={})


def test_250():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_9 = customers_.CustomerAccounts()
    var_10 = "^H$msWoL\x0c:39e8M*t"
    var_11 = "4\x0c@:?aEZ5"
    var_9.update_customer(
        email=var_10,
        current_password=var_10,
        new_name=var_10,
        new_email=var_10,
        new_phone=var_11,
    )
    var_13 = customers_.CustomerAccounts()
    var_14 = "gTQ4bX4ui$ZUuP_"
    var_15 = "B,"
    var_13.register_customer(
        name=var_14,
        email="1M\\lt",
        phone=var_15,
        password=var_14,
        confirm_password=var_15,
    )


def test_251():
    var_0 = customers_.CustomerAccounts()
    var_1 = "^H$msWoL\x0c:39e8M*t"
    var_2 = "4\x0c@:?aEZ5"
    var_0.update_customer(
        email=var_1,
        current_password=var_1,
        new_name=var_1,
        new_email=var_1,
        new_phone=var_2,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "dQxG|/*&=xd"
    var_4.login_customer(email=var_5, password=var_4)
    var_23 = customers_.CustomerAccounts()
    var_24 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_25 = int
    var_23.register_customer(
        name=var_24,
        email=var_24,
        phone=var_24,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_25,
    )


def test_252():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_10 = customers_.CustomerAccounts()
    var_11 = "dQxG|/*&=xd"
    var_10.login_customer(email=var_11, password=var_10)


def test_253():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "a"
    var_5 = 'kKf"]!c#?8]\\Ixfk'
    var_3.register_customer(
        name=var_4, email=var_4, phone=var_4, password=var_1, confirm_password=var_5
    )
    var_11 = customers_.CustomerAccounts()
    var_12 = "S+Sa"
    var_11.login_customer(email=var_12, password=var_12)


def test_254():
    var_0 = customers_.CustomerAccounts()
    var_1 = "Product not found"
    var_2 = "cC~UytG\x0b>F"
    var_3 = "Invalid basket data."
    var_0.update_customer(
        email=var_1,
        current_password=2497,
        new_name=var_2,
        new_email=var_1,
        new_phone=var_3,
        confirm_password=[30, "Quantity must be a positive integer."],
    )


def test_255():
    var_0 = customers_.CustomerAccounts()
    var_1 = ""
    var_0.update_customer(
        email=var_1,
        current_password="'616xMQP%> qD2",
        new_name=var_1,
        new_email=var_0,
        new_phone=var_1,
        new_password=b"$}@\xc7\xe3\xb3",
        confirm_password=set(),
    )
    var_11 = customers_.CustomerAccounts()
    var_12 = "dQxG|/*&=xd"
    var_11.login_customer(email=var_12, password=var_11)


def test_256():
    var_0 = customers_.CustomerAccounts()
    var_1 = "^H$msWoL\x0c:39e8M*t"
    var_2 = "4\x0c@:?aEZ5"
    var_0.update_customer(
        email=var_1,
        current_password=var_1,
        new_name=var_1,
        new_email=var_1,
        new_phone=var_2,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "S+Sa"
    var_4.login_customer(email=var_5, password=var_5)


def test_257():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_4 = customers_.CustomerAccounts()
    var_5 = "N:.t2[0 nC#+wG8"
    var_4.update_customer(
        email=var_5,
        current_password=[],
        new_name=-2460.95,
        new_email=var_5,
        new_phone=4220,
    )
    var_20 = customers_.CustomerAccounts()
    var_21 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_22 = int
    var_20.register_customer(
        name=var_21,
        email=var_21,
        phone=var_21,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_22,
    )


def test_258():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_8 = customers_.CustomerAccounts()
    var_9 = "N:.t2[0 nC#+wG8"
    var_8.update_customer(
        email=var_9,
        current_password=[],
        new_name=-2460.95,
        new_email=var_9,
        new_phone=4220,
    )


def test_259():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_13 = customers_.CustomerAccounts()
    var_14 = "N:.t2[0 nC#+wG8"
    var_13.update_customer(
        email=var_14,
        current_password=[],
        new_name=-2460.95,
        new_email=var_14,
        new_phone=4220,
    )
    var_28 = customers_.CustomerAccounts()
    var_29 = "sha256/available/Payment amount must be greater than 0"
    var_30 = "a*"
    var_31 = "x%Wj\nV)j"
    var_32 = float
    var_28.register_customer(
        name=var_29, email=var_30, phone=var_31, password=var_32, confirm_password=None
    )


def test_260():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_5 = int
    var_3.register_customer(
        name=var_4,
        email=var_4,
        phone=var_4,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_5,
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = "S+Sa"
    var_7.login_customer(email=var_8, password=var_8)


def test_261():
    var_0 = customers_.CustomerAccounts()
    var_1 = "j/1}Pwv25"
    var_0.update_customer(
        email=var_1,
        current_password={
            "meat and fish": True,
            "Discount cannot be more than subtotal": -2520,
            "Invalid basket data.": 3611,
        },
        new_name=var_1,
        new_email=var_1,
        new_phone=complex(-493.041, -298.8166024),
        confirm_password=var_1,
    )


def test_262():
    var_1 = customers_.CustomerAccounts()
    var_2 = "N:.t2[0 nC#+wG8"
    var_1.update_customer(
        email=var_2,
        current_password=[],
        new_name=-2460.95,
        new_email=var_2,
        new_phone=4220,
    )
    var_9 = customers_.CustomerAccounts()
    var_10 = "dQxG|/*&=xd"
    var_9.login_customer(email=var_10, password=var_9)


def test_263():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_4 = customers_.CustomerAccounts()
    var_5 = ""
    var_4.update_customer(
        email=var_5,
        current_password="'616xMQP%> qD2",
        new_name=var_5,
        new_email=var_4,
        new_phone=var_5,
        new_password=b"$}@\xc7\xe3\xb3",
        confirm_password=set(),
    )
    var_15 = customers_.CustomerAccounts()
    var_31 = ""
    var_34 = "Invalid return quantity for /line_total/salt"
    var_15.login_customer(email=var_34, password=var_31)


def test_264():
    var_0 = customers_.CustomerAccounts()
    var_1 = "Product not found"
    var_2 = "cC~UytG\x0b>F"
    var_3 = "Invalid basket data."
    var_0.update_customer(
        email=var_1,
        current_password=2497,
        new_name=var_2,
        new_email=var_1,
        new_phone=var_3,
        confirm_password=[30, "Quantity must be a positive integer."],
    )
    var_5 = customers_.CustomerAccounts()
    var_6 = "dQxG|/*&=xd"
    var_5.login_customer(email=var_6, password=var_5)
    var_23 = customers_.CustomerAccounts()
    var_24 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_25 = int
    var_23.register_customer(
        name=var_24,
        email=var_24,
        phone=var_24,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_25,
    )


def test_265():
    var_0 = customers_.CustomerAccounts()
    var_1 = "j/1}Pwv25"
    var_0.update_customer(
        email=var_1,
        current_password={
            "meat and fish": True,
            "Discount cannot be more than subtotal": -2520,
            "Invalid basket data.": 3611,
        },
        new_name=var_1,
        new_email=var_1,
        new_phone=complex(-493.041, -298.8166024),
        confirm_password=var_1,
    )


def test_266():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_9 = customers_.CustomerAccounts()
    var_10 = '^l\x0bzAxwr4.#|"'
    var_11 = "Invalid delivery reference/category/Expiry month must be between 01 and 12/Discount: -£"
    var_12 = '"i1ot'
    var_13 = "damaged,Invalid product barcode"
    var_9.update_customer(
        email=var_10,
        current_password=var_11,
        new_name=var_12,
        new_email=var_10,
        new_phone=var_13,
    )


def test_267():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_4 = customers_.CustomerAccounts()
    var_5 = tuple
    var_4.update_customer(
        email=b"\x13\x0f\x02",
        current_password=[],
        new_name=var_1,
        new_email=var_0,
        new_phone=var_5,
    )


def test_268():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_3 = customers_.CustomerAccounts()
    var_4 = "N:.t2[0 nC#+wG8"
    var_3.update_customer(
        email=var_4,
        current_password=[],
        new_name=-2460.95,
        new_email=var_4,
        new_phone=4220,
    )
    var_25 = "N:.t2[0 nC#+wG8"
    var_27 = customers_.CustomerAccounts()
    var_28 = "a"
    var_29 = 'kKf"]!c#?8]\\Ixfk'
    var_27.register_customer(
        name=var_28,
        email=var_28,
        phone=var_28,
        password=var_25,
        confirm_password=var_29,
    )


def test_269():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )


def test_270():
    var_0 = customers_.CustomerAccounts()
    var_1 = '^l\x0bzAxwr4.#|"'
    var_2 = "Invalid delivery reference/category/Expiry month must be between 01 and 12/Discount: -£"
    var_3 = '"i1ot'
    var_4 = "damaged,Invalid product barcode"
    var_0.update_customer(
        email=var_1,
        current_password=var_2,
        new_name=var_3,
        new_email=var_1,
        new_phone=var_4,
    )
    var_6 = "Kc3@mft|YR[^l#)1\x0c6-"
    var_7 = "Gift card payment accepted\nRefund of £"
    var_8 = "Basket pricing calculated."
    var_0.register_customer(
        name=var_6, email=var_7, phone=var_8, password=var_4, confirm_password=var_3
    )


def test_271():
    var_0 = customers_.CustomerAccounts()
    var_1 = "X|;b"
    var_0.login_customer(email=var_1, password=var_1)


def test_272():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_13 = customers_.CustomerAccounts()
    var_14 = "gTQ4bX4ui$ZUuP_"
    var_15 = "B,"
    var_13.register_customer(
        name=var_14,
        email="1M\\lt",
        phone=var_15,
        password=var_14,
        confirm_password=var_15,
    )
    var_20 = customers_.CustomerAccounts()
    var_21 = "e7;`X;=H@f^|<Bg"
    var_20.login_customer(email=var_21, password=b"\t\xc8dq_\xc10")


def test_273():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_6 = "N:.t2[0 nC#+wG8"
    var_8 = customers_.CustomerAccounts()
    var_9 = "a"
    var_10 = 'kKf"]!c#?8]\\Ixfk'
    var_8.register_customer(
        name=var_9, email=var_9, phone=var_9, password=var_6, confirm_password=var_10
    )
    var_16 = customers_.CustomerAccounts()
    var_17 = "e7;`X;=H@f^|<Bg"
    var_16.login_customer(email=var_17, password=b"\t\xc8dq_\xc10")


def test_274():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_5 = int
    var_3.register_customer(
        name=var_4,
        email=var_4,
        phone=var_4,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_5,
    )
    var_19 = customers_.CustomerAccounts()
    var_20 = "dQxG|/*&=xd"
    var_19.login_customer(email=var_20, password=var_19)


def test_275():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")


def test_276():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_2 = var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "dQxG|/*&=xd"
    var_4.login_customer(email=var_5, password=var_4)
    var_7 = customers_.CustomerAccounts()
    var_11 = "Transaction not found\nbarcode"
    var_22 = '+pp[eeEK/7"s]'
    var_23 = "A reason for the return is required-Invalid product price."
    var_7.register_customer(
        name=var_22, email=var_23, phone=var_11, password=var_2, confirm_password=()
    )


def test_277():
    var_0 = customers_.CustomerAccounts()
    var_1 = ""
    var_0.update_customer(
        email=var_1,
        current_password="'616xMQP%> qD2",
        new_name=var_1,
        new_email=var_0,
        new_phone=var_1,
        new_password=b"$}@\xc7\xe3\xb3",
        confirm_password=set(),
    )
    var_3 = "[C&[#["
    var_0.login_customer(email=var_3, password=var_3)


def test_278():
    var_1 = customers_.CustomerAccounts()
    var_2 = "sha256/available/Payment amount must be greater than 0"
    var_3 = "a*"
    var_4 = "x%Wj\nV)j"
    var_5 = float
    var_1.register_customer(
        name=var_2, email=var_3, phone=var_4, password=var_5, confirm_password=None
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = "S+Sa"
    var_7.login_customer(email=var_8, password=var_8)
    var_11 = customers_.CustomerAccounts()
    var_12 = tuple
    var_11.update_customer(
        email=b"\x13\x0f\x02",
        current_password=[],
        new_name=var_8,
        new_email=var_7,
        new_phone=var_12,
    )


def test_279():
    var_0 = customers_.CustomerAccounts()
    var_1 = "@__x"
    var_2 = object
    var_0.update_customer(
        email=var_1,
        current_password=var_2,
        new_name=1.2,
        new_email=var_2,
        new_phone="&MBN>:uWZ}8u",
    )


def test_280():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "e7;`X;=H@f^|<Bg"
    var_3.login_customer(email=var_4, password=b"\t\xc8dq_\xc10")


def test_281():
    var_0 = customers_.CustomerAccounts()
    var_1 = "sha256/available/Payment amount must be greater than 0"
    var_2 = "a*"
    var_3 = "x%Wj\nV)j"
    var_4 = float
    var_0.register_customer(
        name=var_1, email=var_2, phone=var_3, password=var_4, confirm_password=None
    )
    var_6 = customers_.CustomerAccounts()
    var_7 = '^l\x0bzAxwr4.#|"'
    var_8 = "Invalid delivery reference/category/Expiry month must be between 01 and 12/Discount: -£"
    var_9 = '"i1ot'
    var_10 = "damaged,Invalid product barcode"
    var_6.update_customer(
        email=var_7,
        current_password=var_8,
        new_name=var_9,
        new_email=var_7,
        new_phone=var_10,
    )


def test_282():
    var_0 = customers_.CustomerAccounts()
    var_1 = "Product not found"
    var_2 = "cC~UytG\x0b>F"
    var_3 = "Invalid basket data."
    var_0.update_customer(
        email=var_1,
        current_password=2497,
        new_name=var_2,
        new_email=var_1,
        new_phone=var_3,
        confirm_password=[30, "Quantity must be a positive integer."],
    )
    var_5 = customers_.CustomerAccounts()
    var_6 = "dQxG|/*&=xd"
    var_5.login_customer(email=var_6, password=var_5)


def test_283():
    var_0 = customers_.CustomerAccounts()
    var_1 = "@__x"
    var_2 = object
    var_0.update_customer(
        email=var_1,
        current_password=var_2,
        new_name=1.2,
        new_email=var_2,
        new_phone="&MBN>:uWZ}8u",
    )
    var_19 = customers_.CustomerAccounts()
    var_20 = "dQxG|/*&=xd"
    var_19.login_customer(email=var_20, password=var_19)


def test_284():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_5 = int
    var_3.register_customer(
        name=var_4,
        email=var_4,
        phone=var_4,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_5,
    )
    var_10 = customers_.CustomerAccounts()
    var_11 = "dQxG|/*&=xd"
    var_10.login_customer(email=var_11, password=var_10)


def test_285():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_12 = customers_.CustomerAccounts()
    var_13 = "sha256/available/Payment amount must be greater than 0"
    var_14 = "a*"
    var_15 = "x%Wj\nV)j"
    var_16 = float
    var_12.register_customer(
        name=var_13, email=var_14, phone=var_15, password=var_16, confirm_password=None
    )
    var_18 = customers_.CustomerAccounts()
    var_19 = "dQxG|/*&=xd"
    var_18.login_customer(email=var_19, password=var_18)


def test_286():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_5 = customers_.CustomerAccounts()
    var_6 = "N:.t2[0 nC#+wG8"
    var_5.update_customer(
        email=var_6,
        current_password=[],
        new_name=-2460.95,
        new_email=var_6,
        new_phone=4220,
    )


def test_287():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_8 = customers_.CustomerAccounts()
    var_9 = "N:.t2[0 nC#+wG8"
    var_8.update_customer(
        email=var_9,
        current_password=[],
        new_name=-2460.95,
        new_email=var_9,
        new_phone=4220,
    )


def test_288():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_11 = customers_.CustomerAccounts()
    var_12 = "S+Sa"
    var_11.login_customer(email=var_12, password=var_12)


def test_289():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "a"
    var_5 = 'kKf"]!c#?8]\\Ixfk'
    var_3.register_customer(
        name=var_4, email=var_4, phone=var_4, password=var_1, confirm_password=var_5
    )
    var_7 = "[\\w.+-]+@[\\w.-]+\\.[A-Za-z]{2,}:Maximum stock must be a positive integer:max_quantity"
    var_3.login_customer(email=var_1, password=var_7)


def test_290():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = "dQxG|/*&=xd"
    var_7.login_customer(email=var_8, password=var_7)


def test_291():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)


def test_292():
    var_0 = customers_.CustomerAccounts()
    var_1 = "Dc~9"
    var_2 = 'U%x7)1b}P{\\=0;"'
    var_0.update_customer(
        email=var_1,
        current_password=var_1,
        new_name=var_1,
        new_email=var_2,
        new_phone=var_1,
        confirm_password=complex(-794.33854, 269.3471621),
    )


def test_293():
    var_0 = customers_.CustomerAccounts()
    var_1 = "aF;e!.=Gov2"
    var_0.login_customer(email=var_1, password=var_1)


def test_294():
    var_0 = customers_.CustomerAccounts()
    var_1 = "snacks Discount cannot be more than subtotal pantry stock"
    var_0.login_customer(email=var_1, password=False)


def test_295():
    customers_.CustomerAccounts()


def test_296():
    var_0 = customers_.CustomerAccounts()
    var_1 = "Expiry date is required"
    var_0.update_customer(
        email=var_1,
        current_password=var_1,
        new_name=True,
        new_email=var_1,
        new_phone=var_1,
        new_password=var_0,
    )


def test_297():
    var_0 = customers_.CustomerAccounts()
    var_1 = "\t"
    var_2 = customers_.CustomerAccounts
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=var_1,
        new_email=var_1,
        new_phone=var_2,
        new_password=None,
    )


def test_298():
    customers_.CustomerAccounts()


def test_299():
    customers_.CustomerAccounts()


def test_300():
    var_1 = customers_.CustomerAccounts()
    var_2 = "N:.t2[0 nC#+wG8"
    var_1.update_customer(
        email=var_2,
        current_password=[],
        new_name=-2460.95,
        new_email=var_2,
        new_phone=4220,
    )
    var_5 = customers_.CustomerAccounts()
    var_6 = "e7;`X;=H@f^|<Bg"
    var_5.login_customer(email=var_6, password=b"\t\xc8dq_\xc10")


def test_301():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")


def test_302():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")


def test_303():
    var_0 = customers_.CustomerAccounts()
    var_1 = "e7;`X;=H@f^|<Bg"
    var_0.login_customer(email=var_1, password=b"\t\xc8dq_\xc10")
    var_3 = customers_.CustomerAccounts()
    var_4 = "N:.t2[0 nC#+wG8"
    var_3.update_customer(
        email=var_4,
        current_password=[],
        new_name=-2460.95,
        new_email=var_4,
        new_phone=4220,
    )


def test_304():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")


def test_305():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")


def test_306():
    var_1 = customers_.CustomerAccounts()
    var_2 = "N:.t2[0 nC#+wG8"
    var_1.update_customer(
        email=var_2,
        current_password=[],
        new_name=-2460.95,
        new_email=var_2,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "S+Sa"
    var_4.login_customer(email=var_5, password=var_5)


def test_307():
    customers_.CustomerAccounts()


def test_308():
    var_0 = customers_.CustomerAccounts()
    var_1 = "e7;`X;=H@f^|<Bg"
    var_0.login_customer(email=var_1, password=b"\t\xc8dq_\xc10")
    var_3 = customers_.CustomerAccounts()
    var_4 = "N:.t2[0 nC#+wG8"
    var_3.update_customer(
        email=var_4,
        current_password=[],
        new_name=-2460.95,
        new_email=var_4,
        new_phone=4220,
    )


def test_309():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "e7;`X;=H@f^|<Bg"
    var_3.login_customer(email=var_4, password=b"\t\xc8dq_\xc10")


def test_310():
    var_0 = customers_.CustomerAccounts()
    var_1 = "e7;`X;=H@f^|<Bg"
    var_0.login_customer(email=var_1, password=b"\t\xc8dq_\xc10")
    var_3 = customers_.CustomerAccounts()
    var_4 = "N:.t2[0 nC#+wG8"
    var_3.update_customer(
        email=var_4,
        current_password=[],
        new_name=-2460.95,
        new_email=var_4,
        new_phone=4220,
    )


def test_311():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "e7;`X;=H@f^|<Bg"
    var_3.login_customer(email=var_4, password=b"\t\xc8dq_\xc10")


def test_312():
    var_1 = customers_.CustomerAccounts()
    var_2 = "e7;`X;=H@f^|<Bg"
    var_1.login_customer(email=var_2, password=b"\t\xc8dq_\xc10")
    var_4 = customers_.CustomerAccounts()
    var_5 = "N:.t2[0 nC#+wG8"
    var_4.update_customer(
        email=var_5,
        current_password=[],
        new_name=-2460.95,
        new_email=var_5,
        new_phone=4220,
    )


def test_313():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")


def test_314():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")


def test_315():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "e7;`X;=H@f^|<Bg"
    var_3.login_customer(email=var_4, password=b"\t\xc8dq_\xc10")
    var_29 = customers_.CustomerAccounts()
    var_30 = "sha256/available/Payment amount must be greater than 0"
    var_31 = "a*"
    var_32 = "x%Wj\nV)j"
    var_33 = float
    var_29.register_customer(
        name=var_30, email=var_31, phone=var_32, password=var_33, confirm_password=None
    )


def test_316():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )


def test_317():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")


def test_318():
    customers_.CustomerAccounts()


def test_319():
    var_0 = customers_.CustomerAccounts()
    var_1 = "e7;`X;=H@f^|<Bg"
    var_0.login_customer(email=var_1, password=b"\t\xc8dq_\xc10")
    var_3 = "?!DM('8a:~\"\n1qR;"
    var_4 = "xb5jE=-+!8&ZTEN~3e"
    var_0.update_customer(
        email=var_3,
        current_password=var_3,
        new_name=(True, True, 760.51),
        new_email=var_4,
        new_phone=complex(-1225.0, 1593.0),
    )


def test_320():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")


def test_321():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")


def test_322():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = "e7;`X;=H@f^|<Bg"
    var_7.login_customer(email=var_8, password=b"\t\xc8dq_\xc10")
    var_14 = customers_.CustomerAccounts()
    var_15 = "sha256/available/Payment amount must be greater than 0"
    var_16 = "a*"
    var_17 = "x%Wj\nV)j"
    var_18 = float
    var_14.register_customer(
        name=var_15, email=var_16, phone=var_17, password=var_18, confirm_password=None
    )


def test_323():
    var_0 = customers_.CustomerAccounts()
    var_1 = "sha256/available/Payment amount must be greater than 0"
    var_2 = "a*"
    var_3 = "x%Wj\nV)j"
    var_4 = float
    var_0.register_customer(
        name=var_1, email=var_2, phone=var_3, password=var_4, confirm_password=None
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = "N:.t2[0 nC#+wG8"
    var_7.update_customer(
        email=var_8,
        current_password=[],
        new_name=-2460.95,
        new_email=var_8,
        new_phone=4220,
    )
    var_13 = customers_.CustomerAccounts()
    var_14 = "e7;`X;=H@f^|<Bg"
    var_13.login_customer(email=var_14, password=b"\t\xc8dq_\xc10")


def test_324():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = "N:.t2[0 nC#+wG8"
    var_3.update_customer(
        email=var_4,
        current_password=[],
        new_name=-2460.95,
        new_email=var_4,
        new_phone=4220,
    )
    var_25 = customers_.CustomerAccounts()
    var_26 = "sha256/available/Payment amount must be greater than 0"
    var_27 = "a*"
    var_28 = "x%Wj\nV)j"
    var_29 = float
    var_25.register_customer(
        name=var_26, email=var_27, phone=var_28, password=var_29, confirm_password=None
    )


def test_325():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "e7;`X;=H@f^|<Bg"
    var_3.login_customer(email=var_4, password=b"\t\xc8dq_\xc10")
    var_8 = customers_.CustomerAccounts()
    var_9 = "sha256/available/Payment amount must be greater than 0"
    var_10 = "a*"
    var_11 = "x%Wj\nV)j"
    var_12 = float
    var_8.register_customer(
        name=var_9, email=var_10, phone=var_11, password=var_12, confirm_password=None
    )


def test_326():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = "e7;`X;=H@f^|<Bg"
    var_7.login_customer(email=var_8, password=b"\t\xc8dq_\xc10")
    var_11 = customers_.CustomerAccounts()
    var_12 = "sha256/available/Payment amount must be greater than 0"
    var_13 = "a*"
    var_14 = "x%Wj\nV)j"
    var_15 = float
    var_11.register_customer(
        name=var_12, email=var_13, phone=var_14, password=var_15, confirm_password=None
    )


def test_327():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")
    var_18 = customers_.CustomerAccounts()
    var_19 = "sha256/available/Payment amount must be greater than 0"
    var_20 = "a*"
    var_21 = "x%Wj\nV)j"
    var_22 = float
    var_18.register_customer(
        name=var_19, email=var_20, phone=var_21, password=var_22, confirm_password=None
    )


def test_328():
    var_1 = customers_.CustomerAccounts()
    var_2 = "sha256/available/Payment amount must be greater than 0"
    var_3 = "a*"
    var_4 = "x%Wj\nV)j"
    var_5 = float
    var_1.register_customer(
        name=var_2, email=var_3, phone=var_4, password=var_5, confirm_password=None
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = "N:.t2[0 nC#+wG8"
    var_7.update_customer(
        email=var_8,
        current_password=[],
        new_name=-2460.95,
        new_email=var_8,
        new_phone=4220,
    )
    var_14 = customers_.CustomerAccounts()
    var_15 = "e7;`X;=H@f^|<Bg"
    var_14.login_customer(email=var_15, password=b"\t\xc8dq_\xc10")


def test_329():
    var_0 = customers_.CustomerAccounts()
    var_1 = "sha256/available/Payment amount must be greater than 0"
    var_2 = "a*"
    var_3 = "x%Wj\nV)j"
    var_4 = float
    var_0.register_customer(
        name=var_1, email=var_2, phone=var_3, password=var_4, confirm_password=None
    )
    var_6 = customers_.CustomerAccounts()
    var_7 = "N:.t2[0 nC#+wG8"
    var_6.update_customer(
        email=var_7,
        current_password=[],
        new_name=-2460.95,
        new_email=var_7,
        new_phone=4220,
    )
    var_10 = customers_.CustomerAccounts()
    var_11 = "e7;`X;=H@f^|<Bg"
    var_10.login_customer(email=var_11, password=b"\t\xc8dq_\xc10")


def test_330():
    customers_.CustomerAccounts()


def test_331():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_6 = customers_.CustomerAccounts()
    var_7 = "e7;`X;=H@f^|<Bg"
    var_6.login_customer(email=var_7, password=b"\t\xc8dq_\xc10")
    var_14 = customers_.CustomerAccounts()
    var_15 = "sha256/available/Payment amount must be greater than 0"
    var_16 = "a*"
    var_17 = "x%Wj\nV)j"
    var_18 = float
    var_14.register_customer(
        name=var_15, email=var_16, phone=var_17, password=var_18, confirm_password=None
    )


def test_332():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")


def test_333():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "e7;`X;=H@f^|<Bg"
    var_3.login_customer(email=var_4, password=b"\t\xc8dq_\xc10")
    var_35 = customers_.CustomerAccounts()
    var_36 = "sha256/available/Payment amount must be greater than 0"
    var_37 = "a*"
    var_38 = "x%Wj\nV)j"
    var_39 = float
    var_35.register_customer(
        name=var_36, email=var_37, phone=var_38, password=var_39, confirm_password=None
    )


def test_334():
    customers_.CustomerAccounts()


def test_335():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "e7;`X;=H@f^|<Bg"
    var_3.login_customer(email=var_4, password=b"\t\xc8dq_\xc10")


def test_336():
    var_0 = customers_.CustomerAccounts()
    var_1 = "e7;`X;=H@f^|<Bg"
    var_0.login_customer(email=var_1, password=b"\t\xc8dq_\xc10")
    var_6 = customers_.CustomerAccounts()
    var_7 = "N:.t2[0 nC#+wG8"
    var_6.update_customer(
        email=var_7,
        current_password=[],
        new_name=-2460.95,
        new_email=var_7,
        new_phone=4220,
    )


def test_337():
    var_0 = customers_.CustomerAccounts()
    var_1 = "sha256/available/Payment amount must be greater than 0"
    var_2 = "a*"
    var_3 = "x%Wj\nV)j"
    var_4 = float
    var_0.register_customer(
        name=var_1, email=var_2, phone=var_3, password=var_4, confirm_password=None
    )


def test_338():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "S+Sa"
    var_3.login_customer(email=var_4, password=var_4)
    var_7 = customers_.CustomerAccounts()
    var_8 = "sha256/available/Payment amount must be greater than 0"
    var_9 = "a*"
    var_10 = "x%Wj\nV)j"
    var_11 = float
    var_7.register_customer(
        name=var_8, email=var_9, phone=var_10, password=var_11, confirm_password=None
    )


def test_339():
    var_0 = customers_.CustomerAccounts()
    var_1 = "e7;`X;=H@f^|<Bg"
    var_0.login_customer(email=var_1, password=b"\t\xc8dq_\xc10")
    var_3 = customers_.CustomerAccounts()
    var_4 = "N:.t2[0 nC#+wG8"
    var_3.update_customer(
        email=var_4,
        current_password=[],
        new_name=-2460.95,
        new_email=var_4,
        new_phone=4220,
    )


def test_340():
    var_1 = customers_.CustomerAccounts()
    var_2 = "N:.t2[0 nC#+wG8"
    var_1.update_customer(
        email=var_2,
        current_password=[],
        new_name=-2460.95,
        new_email=var_2,
        new_phone=4220,
    )
    var_5 = customers_.CustomerAccounts()
    var_6 = "e7;`X;=H@f^|<Bg"
    var_5.login_customer(email=var_6, password=b"\t\xc8dq_\xc10")


def test_341():
    customers_.CustomerAccounts()


def test_342():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_8 = customers_.CustomerAccounts()
    var_9 = "N:.t2[0 nC#+wG8"
    var_8.update_customer(
        email=var_9,
        current_password=[],
        new_name=-2460.95,
        new_email=var_9,
        new_phone=4220,
    )


def test_343():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "e7;`X;=H@f^|<Bg"
    var_3.login_customer(email=var_4, password=b"\t\xc8dq_\xc10")


def test_344():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_5 = customers_.CustomerAccounts()
    var_6 = "S+Sa"
    var_5.login_customer(email=var_6, password=var_6)


def test_345():
    var_0 = customers_.CustomerAccounts()
    var_1 = "e7;`X;=H@f^|<Bg"
    var_0.login_customer(email=var_1, password=b"\t\xc8dq_\xc10")


def test_346():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_5 = customers_.CustomerAccounts()
    var_6 = "N:.t2[0 nC#+wG8"
    var_5.update_customer(
        email=var_6,
        current_password=[],
        new_name=-2460.95,
        new_email=var_6,
        new_phone=4220,
    )


def test_347():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "S+Sa"
    var_3.login_customer(email=var_4, password=var_4)


def test_348():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")


def test_349():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_5 = customers_.CustomerAccounts()
    var_6 = "N:.t2[0 nC#+wG8"
    var_5.update_customer(
        email=var_6,
        current_password=[],
        new_name=-2460.95,
        new_email=var_6,
        new_phone=4220,
    )
    var_18 = "e7;`X;=H@f^|<Bg"
    var_20 = customers_.CustomerAccounts()
    var_23 = "N:.t2[0 nC#+wG8"
    var_27 = "\rs"
    var_28 = "Barcode cannot be empty."
    var_20.register_customer(
        name=var_18, email=var_27, phone=var_23, password=True, confirm_password=var_28
    )


def test_350():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_9 = customers_.CustomerAccounts()
    var_10 = "N:.t2[0 nC#+wG8"
    var_9.update_customer(
        email=var_10,
        current_password=[],
        new_name=-2460.95,
        new_email=var_10,
        new_phone=4220,
    )
    var_47 = customers_.CustomerAccounts()
    var_48 = "sha256/available/Payment amount must be greater than 0"
    var_49 = "a*"
    var_50 = "x%Wj\nV)j"
    var_51 = float
    var_47.register_customer(
        name=var_48, email=var_49, phone=var_50, password=var_51, confirm_password=None
    )


def test_351():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "e7;`X;=H@f^|<Bg"
    var_3.login_customer(email=var_4, password=b"\t\xc8dq_\xc10")
    var_17 = customers_.CustomerAccounts()
    var_18 = "sha256/available/Payment amount must be greater than 0"
    var_19 = "a*"
    var_20 = "x%Wj\nV)j"
    var_21 = float
    var_17.register_customer(
        name=var_18, email=var_19, phone=var_20, password=var_21, confirm_password=None
    )


def test_352():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = "N:.t2[0 nC#+wG8"
    var_3.update_customer(
        email=var_4,
        current_password=[],
        new_name=-2460.95,
        new_email=var_4,
        new_phone=4220,
    )


def test_353():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_5 = customers_.CustomerAccounts()
    var_6 = "S+Sa"
    var_5.login_customer(email=var_6, password=var_6)


def test_354():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = "S+Sa"
    var_7.login_customer(email=var_8, password=var_8)


def test_355():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_12 = customers_.CustomerAccounts()
    var_13 = "e7;`X;=H@f^|<Bg"
    var_12.login_customer(email=var_13, password=b"\t\xc8dq_\xc10")


def test_356():
    customers_.CustomerAccounts()


def test_357():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = "N:.t2[0 nC#+wG8"
    var_3.update_customer(
        email=var_4,
        current_password=[],
        new_name=-2460.95,
        new_email=var_4,
        new_phone=4220,
    )


def test_358():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_8 = customers_.CustomerAccounts()
    var_9 = "N:.t2[0 nC#+wG8"
    var_8.update_customer(
        email=var_9,
        current_password=[],
        new_name=-2460.95,
        new_email=var_9,
        new_phone=4220,
    )


def test_359():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")


def test_360():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_8 = customers_.CustomerAccounts()
    var_9 = "e7;`X;=H@f^|<Bg"
    var_8.login_customer(email=var_9, password=b"\t\xc8dq_\xc10")
    var_17 = customers_.CustomerAccounts()
    var_18 = "sha256/available/Payment amount must be greater than 0"
    var_19 = "a*"
    var_20 = "x%Wj\nV)j"
    var_21 = float
    var_17.register_customer(
        name=var_18, email=var_19, phone=var_20, password=var_21, confirm_password=None
    )


def test_361():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_5 = customers_.CustomerAccounts()
    var_6 = "S+Sa"
    var_5.login_customer(email=var_6, password=var_6)
    var_25 = customers_.CustomerAccounts()
    var_26 = "sha256/available/Payment amount must be greater than 0"
    var_27 = "a*"
    var_28 = "x%Wj\nV)j"
    var_29 = float
    var_25.register_customer(
        name=var_26, email=var_27, phone=var_28, password=var_29, confirm_password=None
    )


def test_362():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")
    var_19 = customers_.CustomerAccounts()
    var_20 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_21 = int
    var_19.register_customer(
        name=var_20,
        email=var_20,
        phone=var_20,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_21,
    )


def test_363():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")


def test_364():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_4 = customers_.CustomerAccounts()
    var_5 = "N:.t2[0 nC#+wG8"
    var_4.update_customer(
        email=var_5,
        current_password=[],
        new_name=-2460.95,
        new_email=var_5,
        new_phone=4220,
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_9 = int
    var_7.register_customer(
        name=var_8,
        email=var_8,
        phone=var_8,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_9,
    )


def test_365():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_5 = customers_.CustomerAccounts()
    var_6 = "S+Sa"
    var_5.login_customer(email=var_6, password=var_6)
    var_20 = customers_.CustomerAccounts()
    var_21 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_22 = int
    var_20.register_customer(
        name=var_21,
        email=var_21,
        phone=var_21,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_22,
    )


def test_366():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "e7;`X;=H@f^|<Bg"
    var_3.login_customer(email=var_4, password=b"\t\xc8dq_\xc10")
    var_20 = customers_.CustomerAccounts()
    var_21 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_22 = int
    var_20.register_customer(
        name=var_21,
        email=var_21,
        phone=var_21,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_22,
    )


def test_367():
    customers_.CustomerAccounts()


def test_368():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_4 = customers_.CustomerAccounts()
    var_5 = "N:.t2[0 nC#+wG8"
    var_4.update_customer(
        email=var_5,
        current_password=[],
        new_name=-2460.95,
        new_email=var_5,
        new_phone=4220,
    )
    var_17 = "N:.t2[0 nC#+wG8"
    var_20 = customers_.CustomerAccounts()
    var_28 = "LOj\x0b]Q'!dxSJK\x0bPJ\rQ\\"
    var_29 = lambda *args, **kwargs: []
    var_20.register_customer(
        name=var_28, email=var_17, phone=var_28, password=var_29, confirm_password=[]
    )


def test_369():
    var_0 = customers_.CustomerAccounts()
    var_1 = "e7;`X;=H@f^|<Bg"
    var_0.login_customer(email=var_1, password=b"\t\xc8dq_\xc10")
    var_3 = "s^|7D$'o:'r^e"
    var_4 = "wZy; ']sBkvp!"
    var_0.update_customer(
        email=var_3,
        current_password=99999999,
        new_name=var_4,
        new_email=26,
        new_phone=var_1,
        confirm_password=complex(-264.8, 790.7314),
    )


def test_370():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_5 = int
    var_3.register_customer(
        name=var_4,
        email=var_4,
        phone=var_4,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_5,
    )


def test_371():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_3 = customers_.CustomerAccounts()
    var_4 = "sha256/available/Payment amount must be greater than 0"
    var_5 = "a*"
    var_6 = "x%Wj\nV)j"
    var_7 = float
    var_3.register_customer(
        name=var_4, email=var_5, phone=var_6, password=var_7, confirm_password=None
    )
    var_9 = customers_.CustomerAccounts()
    var_10 = "N:.t2[0 nC#+wG8"
    var_9.update_customer(
        email=var_10,
        current_password=[],
        new_name=-2460.95,
        new_email=var_10,
        new_phone=4220,
    )


def test_372():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_3 = customers_.CustomerAccounts()
    var_4 = "N:.t2[0 nC#+wG8"
    var_3.update_customer(
        email=var_4,
        current_password=[],
        new_name=-2460.95,
        new_email=var_4,
        new_phone=4220,
    )


def test_373():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_4 = customers_.CustomerAccounts()
    var_5 = "N:.t2[0 nC#+wG8"
    var_4.update_customer(
        email=var_5,
        current_password=[],
        new_name=-2460.95,
        new_email=var_5,
        new_phone=4220,
    )
    var_32 = customers_.CustomerAccounts()
    var_33 = "sha256/available/Payment amount must be greater than 0"
    var_34 = "a*"
    var_35 = "x%Wj\nV)j"
    var_36 = float
    var_32.register_customer(
        name=var_33, email=var_34, phone=var_35, password=var_36, confirm_password=None
    )


def test_374():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )


def test_375():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "e7;`X;=H@f^|<Bg"
    var_3.login_customer(email=var_4, password=b"\t\xc8dq_\xc10")


def test_376():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")
    var_16 = customers_.CustomerAccounts()
    var_17 = "sha256/available/Payment amount must be greater than 0"
    var_18 = "a*"
    var_19 = "x%Wj\nV)j"
    var_20 = float
    var_16.register_customer(
        name=var_17, email=var_18, phone=var_19, password=var_20, confirm_password=None
    )


def test_377():
    var_1 = customers_.CustomerAccounts()
    var_2 = "N:.t2[0 nC#+wG8"
    var_1.update_customer(
        email=var_2,
        current_password=[],
        new_name=-2460.95,
        new_email=var_2,
        new_phone=4220,
    )
    var_5 = customers_.CustomerAccounts()
    var_6 = "dQxG|/*&=xd"
    var_5.login_customer(email=var_6, password=var_5)


def test_378():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_6 = customers_.CustomerAccounts()
    var_7 = "e7;`X;=H@f^|<Bg"
    var_6.login_customer(email=var_7, password=b"\t\xc8dq_\xc10")


def test_379():
    customers_.CustomerAccounts()


def test_380():
    var_0 = customers_.CustomerAccounts()
    var_1 = "e7;`X;=H@f^|<Bg"
    var_0.login_customer(email=var_1, password=b"\t\xc8dq_\xc10")
    var_3 = customers_.CustomerAccounts()
    var_4 = "N:.t2[0 nC#+wG8"
    var_3.update_customer(
        email=var_4,
        current_password=[],
        new_name=-2460.95,
        new_email=var_4,
        new_phone=4220,
    )
    var_8 = "S+Sa"
    var_12 = "e7;`X;=H@f^|<Bg"
    var_16 = "N:.t2[0 nC#+wG8"
    var_18 = customers_.CustomerAccounts()
    var_26 = "QF7a95E+h\t"
    var_18.register_customer(
        name=var_4, email=var_16, phone=var_12, password=var_8, confirm_password=var_26
    )


def test_381():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)


def test_382():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )


def test_383():
    customers_.CustomerAccounts()


def test_384():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_11 = customers_.CustomerAccounts()
    var_12 = "N:.t2[0 nC#+wG8"
    var_11.update_customer(
        email=var_12,
        current_password=[],
        new_name=-2460.95,
        new_email=var_12,
        new_phone=4220,
    )


def test_385():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_3 = customers_.CustomerAccounts()
    var_4 = "sha256/available/Payment amount must be greater than 0"
    var_5 = "a*"
    var_6 = "x%Wj\nV)j"
    var_7 = float
    var_3.register_customer(
        name=var_4, email=var_5, phone=var_6, password=var_7, confirm_password=None
    )
    var_9 = customers_.CustomerAccounts()
    var_10 = "N:.t2[0 nC#+wG8"
    var_9.update_customer(
        email=var_10,
        current_password=[],
        new_name=-2460.95,
        new_email=var_10,
        new_phone=4220,
    )


def test_386():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = "S+Sa"
    var_7.login_customer(email=var_8, password=var_8)


def test_387():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_3 = tuple
    var_0.update_customer(
        email=var_1,
        current_password=var_1,
        new_name=var_3,
        new_email=var_1,
        new_phone=var_0,
    )


def test_388():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "S+Sa"
    var_4.login_customer(email=var_5, password=var_5)


def test_389():
    customers_.CustomerAccounts()


def test_390():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_3 = customers_.CustomerAccounts()
    var_4 = "j/1}Pwv25"
    var_3.update_customer(
        email=var_4,
        current_password={
            "meat and fish": True,
            "Discount cannot be more than subtotal": -2520,
            "Invalid basket data.": 3611,
        },
        new_name=var_4,
        new_email=var_4,
        new_phone=complex(-493.041, -298.8166024),
        confirm_password=var_4,
    )


def test_391():
    customers_.CustomerAccounts()


def test_392():
    customers_.CustomerAccounts()


def test_393():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_4 = customers_.CustomerAccounts()
    var_5 = "N:.t2[0 nC#+wG8"
    var_4.update_customer(
        email=var_5,
        current_password=[],
        new_name=-2460.95,
        new_email=var_5,
        new_phone=4220,
    )


def test_394():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_4 = customers_.CustomerAccounts()
    var_5 = "N:.t2[0 nC#+wG8"
    var_4.update_customer(
        email=var_5,
        current_password=[],
        new_name=-2460.95,
        new_email=var_5,
        new_phone=4220,
    )


def test_395():
    var_0 = customers_.CustomerAccounts()
    var_1 = "j/1}Pwv25"
    var_0.update_customer(
        email=var_1,
        current_password={
            "meat and fish": True,
            "Discount cannot be more than subtotal": -2520,
            "Invalid basket data.": 3611,
        },
        new_name=var_1,
        new_email=var_1,
        new_phone=complex(-493.041, -298.8166024),
        confirm_password=var_1,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "S+Sa"
    var_3.login_customer(email=var_4, password=var_4)
    var_8 = customers_.CustomerAccounts()
    var_9 = "sha256/available/Payment amount must be greater than 0"
    var_10 = "a*"
    var_11 = "x%Wj\nV)j"
    var_12 = float
    var_8.register_customer(
        name=var_9, email=var_10, phone=var_11, password=var_12, confirm_password=None
    )


def test_396():
    var_0 = customers_.CustomerAccounts()
    var_1 = "j/1}Pwv25"
    var_0.update_customer(
        email=var_1,
        current_password={
            "meat and fish": True,
            "Discount cannot be more than subtotal": -2520,
            "Invalid basket data.": 3611,
        },
        new_name=var_1,
        new_email=var_1,
        new_phone=complex(-493.041, -298.8166024),
        confirm_password=var_1,
    )
    var_9 = customers_.CustomerAccounts()
    var_10 = "e7;`X;=H@f^|<Bg"
    var_9.login_customer(email=var_10, password=b"\t\xc8dq_\xc10")
    var_43 = customers_.CustomerAccounts()
    var_44 = "sha256/available/Payment amount must be greater than 0"
    var_45 = "a*"
    var_46 = "x%Wj\nV)j"
    var_47 = float
    var_43.register_customer(
        name=var_44, email=var_45, phone=var_46, password=var_47, confirm_password=None
    )


def test_397():
    customers_.CustomerAccounts()


def test_398():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_4 = customers_.CustomerAccounts()
    var_5 = "N:.t2[0 nC#+wG8"
    var_4.update_customer(
        email=var_5,
        current_password=[],
        new_name=-2460.95,
        new_email=var_5,
        new_phone=4220,
    )
    var_29 = customers_.CustomerAccounts()
    var_30 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_31 = int
    var_29.register_customer(
        name=var_30,
        email=var_30,
        phone=var_30,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_31,
    )


def test_399():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")
    var_15 = customers_.CustomerAccounts()
    var_16 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_17 = int
    var_15.register_customer(
        name=var_16,
        email=var_16,
        phone=var_16,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_17,
    )


def test_400():
    var_0 = customers_.CustomerAccounts()
    var_1 = ":gID,Wi%qDa"
    var_0.login_customer(email=var_1, password=var_1)


def test_401():
    var_0 = customers_.CustomerAccounts()
    var_1 = "sha256/available/Payment amount must be greater than 0"
    var_2 = "a*"
    var_3 = "x%Wj\nV)j"
    var_4 = float
    var_0.register_customer(
        name=var_1, email=var_2, phone=var_3, password=var_4, confirm_password=None
    )
    var_6 = customers_.CustomerAccounts()
    var_7 = "S+Sa"
    var_6.login_customer(email=var_7, password=var_7)
    var_17 = customers_.CustomerAccounts()
    var_18 = "j/1}Pwv25"
    var_17.update_customer(
        email=var_18,
        current_password={
            "meat and fish": True,
            "Discount cannot be more than subtotal": -2520,
            "Invalid basket data.": 3611,
        },
        new_name=var_18,
        new_email=var_18,
        new_phone=complex(-493.041, -298.8166024),
        confirm_password=var_18,
    )


def test_402():
    var_1 = customers_.CustomerAccounts()
    var_2 = "N:.t2[0 nC#+wG8"
    var_1.update_customer(
        email=var_2,
        current_password=[],
        new_name=-2460.95,
        new_email=var_2,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_6 = int
    var_4.register_customer(
        name=var_5,
        email=var_5,
        phone=var_5,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_6,
    )
    var_16 = customers_.CustomerAccounts()
    var_17 = "S+Sa"
    var_16.login_customer(email=var_17, password=var_17)


def test_403():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "dQxG|/*&=xd"
    var_3.login_customer(email=var_4, password=var_3)


def test_404():
    customers_.CustomerAccounts()


def test_405():
    customers_.CustomerAccounts()


def test_406():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_12 = customers_.CustomerAccounts()
    var_13 = "j/1}Pwv25"
    var_12.update_customer(
        email=var_13,
        current_password={
            "meat and fish": True,
            "Discount cannot be more than subtotal": -2520,
            "Invalid basket data.": 3611,
        },
        new_name=var_13,
        new_email=var_13,
        new_phone=complex(-493.041, -298.8166024),
        confirm_password=var_13,
    )
    var_15 = customers_.CustomerAccounts()
    var_16 = "sha256/available/Payment amount must be greater than 0"
    var_17 = "a*"
    var_18 = "x%Wj\nV)j"
    var_19 = float
    var_15.register_customer(
        name=var_16, email=var_17, phone=var_18, password=var_19, confirm_password=None
    )


def test_407():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)


def test_408():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_11 = customers_.CustomerAccounts()
    var_12 = "N:.t2[0 nC#+wG8"
    var_11.update_customer(
        email=var_12,
        current_password=[],
        new_name=-2460.95,
        new_email=var_12,
        new_phone=4220,
    )
    var_30 = customers_.CustomerAccounts()
    var_31 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_32 = int
    var_30.register_customer(
        name=var_31,
        email=var_31,
        phone=var_31,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_32,
    )


def test_409():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_5 = customers_.CustomerAccounts()
    var_6 = "N:.t2[0 nC#+wG8"
    var_5.update_customer(
        email=var_6,
        current_password=[],
        new_name=-2460.95,
        new_email=var_6,
        new_phone=4220,
    )
    var_19 = customers_.CustomerAccounts()
    var_20 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_21 = int
    var_19.register_customer(
        name=var_20,
        email=var_20,
        phone=var_20,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_21,
    )


def test_410():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_3 = customers_.CustomerAccounts()
    var_4 = "N:.t2[0 nC#+wG8"
    var_3.update_customer(
        email=var_4,
        current_password=[],
        new_name=-2460.95,
        new_email=var_4,
        new_phone=4220,
    )


def test_411():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_4 = customers_.CustomerAccounts()
    var_5 = "N:.t2[0 nC#+wG8"
    var_4.update_customer(
        email=var_5,
        current_password=[],
        new_name=-2460.95,
        new_email=var_5,
        new_phone=4220,
    )


def test_412():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_4 = customers_.CustomerAccounts()
    var_5 = "N:.t2[0 nC#+wG8"
    var_4.update_customer(
        email=var_5,
        current_password=[],
        new_name=-2460.95,
        new_email=var_5,
        new_phone=4220,
    )
    var_12 = customers_.CustomerAccounts()
    var_13 = "sha256/available/Payment amount must be greater than 0"
    var_14 = "a*"
    var_15 = "x%Wj\nV)j"
    var_16 = float
    var_12.register_customer(
        name=var_13, email=var_14, phone=var_15, password=var_16, confirm_password=None
    )


def test_413():
    var_0 = customers_.CustomerAccounts()
    var_1 = "j/1}Pwv25"
    var_0.update_customer(
        email=var_1,
        current_password={
            "meat and fish": True,
            "Discount cannot be more than subtotal": -2520,
            "Invalid basket data.": 3611,
        },
        new_name=var_1,
        new_email=var_1,
        new_phone=complex(-493.041, -298.8166024),
        confirm_password=var_1,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "sha256/available/Payment amount must be greater than 0"
    var_5 = "a*"
    var_6 = "x%Wj\nV)j"
    var_7 = float
    var_3.register_customer(
        name=var_4, email=var_5, phone=var_6, password=var_7, confirm_password=None
    )
    var_10 = customers_.CustomerAccounts()
    var_11 = "dQxG|/*&=xd"
    var_10.login_customer(email=var_11, password=var_10)


def test_414():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_5 = customers_.CustomerAccounts()
    var_6 = "N:.t2[0 nC#+wG8"
    var_5.update_customer(
        email=var_6,
        current_password=[],
        new_name=-2460.95,
        new_email=var_6,
        new_phone=4220,
    )


def test_415():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")


def test_416():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_12 = customers_.CustomerAccounts()
    var_13 = "N:.t2[0 nC#+wG8"
    var_12.update_customer(
        email=var_13,
        current_password=[],
        new_name=-2460.95,
        new_email=var_13,
        new_phone=4220,
    )


def test_417():
    var_0 = customers_.CustomerAccounts()
    var_1 = "e7;`X;=H@f^|<Bg"
    var_0.login_customer(email=var_1, password=b"\t\xc8dq_\xc10")


def test_418():
    var_0 = customers_.CustomerAccounts()
    var_1 = "sha256/available/Payment amount must be greater than 0"
    var_2 = "a*"
    var_3 = "x%Wj\nV)j"
    var_4 = float
    var_0.register_customer(
        name=var_1, email=var_2, phone=var_3, password=var_4, confirm_password=None
    )
    var_6 = customers_.CustomerAccounts()
    var_7 = "j/1}Pwv25"
    var_6.update_customer(
        email=var_7,
        current_password={
            "meat and fish": True,
            "Discount cannot be more than subtotal": -2520,
            "Invalid basket data.": 3611,
        },
        new_name=var_7,
        new_email=var_7,
        new_phone=complex(-493.041, -298.8166024),
        confirm_password=var_7,
    )
    var_12 = customers_.CustomerAccounts()
    var_13 = "S+Sa"
    var_12.login_customer(email=var_13, password=var_13)


def test_419():
    var_1 = customers_.CustomerAccounts()
    var_2 = "e7;`X;=H@f^|<Bg"
    var_1.login_customer(email=var_2, password=b"\t\xc8dq_\xc10")
    var_12 = customers_.CustomerAccounts()
    var_13 = "j/1}Pwv25"
    var_12.update_customer(
        email=var_13,
        current_password={
            "meat and fish": True,
            "Discount cannot be more than subtotal": -2520,
            "Invalid basket data.": 3611,
        },
        new_name=var_13,
        new_email=var_13,
        new_phone=complex(-493.041, -298.8166024),
        confirm_password=var_13,
    )


def test_420():
    var_0 = customers_.CustomerAccounts()
    var_1 = "I=-?"
    var_2 = lambda *args, **kwargs: True
    var_0.login_customer(email=var_1, password=var_2)
    var_4 = customers_.CustomerAccounts()
    var_5 = "sha256/available/Payment amount must be greater than 0"
    var_6 = "a*"
    var_7 = "x%Wj\nV)j"
    var_8 = float
    var_4.register_customer(
        name=var_5, email=var_6, phone=var_7, password=var_8, confirm_password=None
    )
    var_10 = customers_.CustomerAccounts()
    var_11 = "N:.t2[0 nC#+wG8"
    var_10.update_customer(
        email=var_11,
        current_password=[],
        new_name=-2460.95,
        new_email=var_11,
        new_phone=4220,
    )


def test_421():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_5 = int
    var_3.register_customer(
        name=var_4,
        email=var_4,
        phone=var_4,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_5,
    )


def test_422():
    customers_.CustomerAccounts()


def test_423():
    customers_.CustomerAccounts()


def test_424():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)


def test_425():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_4 = customers_.CustomerAccounts()
    var_5 = "N:.t2[0 nC#+wG8"
    var_4.update_customer(
        email=var_5,
        current_password=[],
        new_name=-2460.95,
        new_email=var_5,
        new_phone=4220,
    )
    var_8 = customers_.CustomerAccounts()
    var_9 = "sha256/available/Payment amount must be greater than 0"
    var_10 = "a*"
    var_11 = "x%Wj\nV)j"
    var_12 = float
    var_8.register_customer(
        name=var_9, email=var_10, phone=var_11, password=var_12, confirm_password=None
    )


def test_426():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")


def test_427():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")


def test_428():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_4 = customers_.CustomerAccounts()
    var_5 = "N:.t2[0 nC#+wG8"
    var_4.update_customer(
        email=var_5,
        current_password=[],
        new_name=-2460.95,
        new_email=var_5,
        new_phone=4220,
    )


def test_429():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_7 = customers_.CustomerAccounts()
    var_8 = "N:.t2[0 nC#+wG8"
    var_7.update_customer(
        email=var_8,
        current_password=[],
        new_name=-2460.95,
        new_email=var_8,
        new_phone=4220,
    )
    var_42 = customers_.CustomerAccounts()
    var_43 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_44 = int
    var_42.register_customer(
        name=var_43,
        email=var_43,
        phone=var_43,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_44,
    )


def test_430():
    var_0 = customers_.CustomerAccounts()
    var_1 = "I=-?"
    var_2 = lambda *args, **kwargs: True
    var_0.login_customer(email=var_1, password=var_2)
    var_16 = customers_.CustomerAccounts()
    var_17 = "sha256/available/Payment amount must be greater than 0"
    var_18 = "a*"
    var_19 = "x%Wj\nV)j"
    var_20 = float
    var_16.register_customer(
        name=var_17, email=var_18, phone=var_19, password=var_20, confirm_password=None
    )
    var_29 = customers_.CustomerAccounts()
    var_30 = "j/1}Pwv25"
    var_29.update_customer(
        email=var_30,
        current_password={
            "meat and fish": True,
            "Discount cannot be more than subtotal": -2520,
            "Invalid basket data.": 3611,
        },
        new_name=var_30,
        new_email=var_30,
        new_phone=complex(-493.041, -298.8166024),
        confirm_password=var_30,
    )


def test_431():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_4 = customers_.CustomerAccounts()
    var_5 = "sha256/available/Payment amount must be greater than 0"
    var_6 = "a*"
    var_7 = "x%Wj\nV)j"
    var_8 = float
    var_4.register_customer(
        name=var_5, email=var_6, phone=var_7, password=var_8, confirm_password=None
    )
    var_10 = customers_.CustomerAccounts()
    var_11 = "N:.t2[0 nC#+wG8"
    var_10.update_customer(
        email=var_11,
        current_password=[],
        new_name=-2460.95,
        new_email=var_11,
        new_phone=4220,
    )


def test_432():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "e7;`X;=H@f^|<Bg"
    var_3.login_customer(email=var_4, password=b"\t\xc8dq_\xc10")
    var_11 = customers_.CustomerAccounts()
    var_12 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_13 = int
    var_11.register_customer(
        name=var_12,
        email=var_12,
        phone=var_12,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_13,
    )


def test_433():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_4 = customers_.CustomerAccounts()
    var_5 = "N:.t2[0 nC#+wG8"
    var_4.update_customer(
        email=var_5,
        current_password=[],
        new_name=-2460.95,
        new_email=var_5,
        new_phone=4220,
    )


def test_434():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_8 = customers_.CustomerAccounts()
    var_9 = "j/1}Pwv25"
    var_8.update_customer(
        email=var_9,
        current_password={
            "meat and fish": True,
            "Discount cannot be more than subtotal": -2520,
            "Invalid basket data.": 3611,
        },
        new_name=var_9,
        new_email=var_9,
        new_phone=complex(-493.041, -298.8166024),
        confirm_password=var_9,
    )


def test_435():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_5 = customers_.CustomerAccounts()
    var_6 = "N:.t2[0 nC#+wG8"
    var_5.update_customer(
        email=var_6,
        current_password=[],
        new_name=-2460.95,
        new_email=var_6,
        new_phone=4220,
    )
    var_8 = customers_.CustomerAccounts()
    var_9 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_10 = int
    var_8.register_customer(
        name=var_9,
        email=var_9,
        phone=var_9,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_10,
    )


def test_436():
    var_0 = customers_.CustomerAccounts()
    var_1 = "I=-?"
    var_2 = lambda *args, **kwargs: True
    var_0.login_customer(email=var_1, password=var_2)
    var_4 = customers_.CustomerAccounts()
    var_5 = "j/1}Pwv25"
    var_4.update_customer(
        email=var_5,
        current_password={
            "meat and fish": True,
            "Discount cannot be more than subtotal": -2520,
            "Invalid basket data.": 3611,
        },
        new_name=var_5,
        new_email=var_5,
        new_phone=complex(-493.041, -298.8166024),
        confirm_password=var_5,
    )
    var_39 = customers_.CustomerAccounts()
    var_40 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_41 = int
    var_39.register_customer(
        name=var_40,
        email=var_40,
        phone=var_40,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_41,
    )


def test_437():
    var_0 = customers_.CustomerAccounts()
    var_1 = "sha256/available/Payment amount must be greater than 0"
    var_2 = "a*"
    var_3 = "x%Wj\nV)j"
    var_4 = float
    var_0.register_customer(
        name=var_1, email=var_2, phone=var_3, password=var_4, confirm_password=None
    )
    var_6 = customers_.CustomerAccounts()
    var_7 = "N:.t2[0 nC#+wG8"
    var_6.update_customer(
        email=var_7,
        current_password=[],
        new_name=-2460.95,
        new_email=var_7,
        new_phone=4220,
    )
    var_9 = customers_.CustomerAccounts()
    var_10 = "e7;`X;=H@f^|<Bg"
    var_9.login_customer(email=var_10, password=b"\t\xc8dq_\xc10")


def test_438():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "sha256/available/Payment amount must be greater than 0"
    var_6 = "a*"
    var_7 = "x%Wj\nV)j"
    var_8 = float
    var_4.register_customer(
        name=var_5, email=var_6, phone=var_7, password=var_8, confirm_password=None
    )
    var_10 = customers_.CustomerAccounts()
    var_11 = "S+Sa"
    var_10.login_customer(email=var_11, password=var_11)


def test_439():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_3 = customers_.CustomerAccounts()
    var_4 = "N:.t2[0 nC#+wG8"
    var_3.update_customer(
        email=var_4,
        current_password=[],
        new_name=-2460.95,
        new_email=var_4,
        new_phone=4220,
    )


def test_440():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_11 = customers_.CustomerAccounts()
    var_12 = "j/1}Pwv25"
    var_11.update_customer(
        email=var_12,
        current_password={
            "meat and fish": True,
            "Discount cannot be more than subtotal": -2520,
            "Invalid basket data.": 3611,
        },
        new_name=var_12,
        new_email=var_12,
        new_phone=complex(-493.041, -298.8166024),
        confirm_password=var_12,
    )


def test_441():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_4 = customers_.CustomerAccounts()
    var_5 = "N:.t2[0 nC#+wG8"
    var_4.update_customer(
        email=var_5,
        current_password=[],
        new_name=-2460.95,
        new_email=var_5,
        new_phone=4220,
    )


def test_442():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_5 = customers_.CustomerAccounts()
    var_6 = "sha256/available/Payment amount must be greater than 0"
    var_7 = "a*"
    var_8 = "x%Wj\nV)j"
    var_9 = float
    var_5.register_customer(
        name=var_6, email=var_7, phone=var_8, password=var_9, confirm_password=None
    )
    var_11 = customers_.CustomerAccounts()
    var_12 = "dQxG|/*&=xd"
    var_11.login_customer(email=var_12, password=var_11)


def test_443():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")


def test_444():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)


def test_445():
    var_0 = customers_.CustomerAccounts()
    var_1 = "e7;`X;=H@f^|<Bg"
    var_0.login_customer(email=var_1, password=b"\t\xc8dq_\xc10")
    var_18 = customers_.CustomerAccounts()
    var_19 = '+1cW]-"J;'
    var_20 = lambda *args, **kwargs: 0
    var_21 = "az yT,ZEiLd;$rq)>ng"
    var_18.update_customer(
        email=var_19,
        current_password=var_18,
        new_name=var_20,
        new_email=var_18,
        new_phone=var_21,
        new_password=var_20,
    )


def test_446():
    var_0 = customers_.CustomerAccounts()
    var_1 = "j/1}Pwv25"
    var_0.update_customer(
        email=var_1,
        current_password={
            "meat and fish": True,
            "Discount cannot be more than subtotal": -2520,
            "Invalid basket data.": 3611,
        },
        new_name=var_1,
        new_email=var_1,
        new_phone=complex(-493.041, -298.8166024),
        confirm_password=var_1,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "dQxG|/*&=xd"
    var_3.login_customer(email=var_4, password=var_3)
    var_33 = customers_.CustomerAccounts()
    var_34 = "sha256/available/Payment amount must be greater than 0"
    var_35 = "a*"
    var_36 = "x%Wj\nV)j"
    var_37 = float
    var_33.register_customer(
        name=var_34, email=var_35, phone=var_36, password=var_37, confirm_password=None
    )


def test_447():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_6 = customers_.CustomerAccounts()
    var_7 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_8 = int
    var_6.register_customer(
        name=var_7,
        email=var_7,
        phone=var_7,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_8,
    )
    var_10 = customers_.CustomerAccounts()
    var_11 = "dQxG|/*&=xd"
    var_10.login_customer(email=var_11, password=var_10)


def test_448():
    var_0 = customers_.CustomerAccounts()
    var_1 = '+1cW]-"J;'
    var_2 = lambda *args, **kwargs: 0
    var_3 = "az yT,ZEiLd;$rq)>ng"
    var_0.update_customer(
        email=var_1,
        current_password=var_0,
        new_name=var_2,
        new_email=var_0,
        new_phone=var_3,
        new_password=var_2,
    )
    var_5 = customers_.CustomerAccounts()
    var_6 = "dQxG|/*&=xd"
    var_5.login_customer(email=var_6, password=var_5)


def test_449():
    customers_.CustomerAccounts()


def test_450():
    customers_.CustomerAccounts()


def test_451():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")
    var_16 = customers_.CustomerAccounts()
    var_17 = "sha256/available/Payment amount must be greater than 0"
    var_18 = "a*"
    var_19 = "x%Wj\nV)j"
    var_20 = float
    var_16.register_customer(
        name=var_17, email=var_18, phone=var_19, password=var_20, confirm_password=None
    )


def test_452():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_12 = customers_.CustomerAccounts()
    var_13 = "N:.t2[0 nC#+wG8"
    var_12.update_customer(
        email=var_13,
        current_password=[],
        new_name=-2460.95,
        new_email=var_13,
        new_phone=4220,
    )
    var_15 = customers_.CustomerAccounts()
    var_16 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_17 = int
    var_15.register_customer(
        name=var_16,
        email=var_16,
        phone=var_16,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_17,
    )


def test_453():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "dQxG|/*&=xd"
    var_4.login_customer(email=var_5, password=var_4)
    var_20 = customers_.CustomerAccounts()
    var_21 = "sha256/available/Payment amount must be greater than 0"
    var_22 = "a*"
    var_23 = "x%Wj\nV)j"
    var_24 = float
    var_20.register_customer(
        name=var_21, email=var_22, phone=var_23, password=var_24, confirm_password=None
    )


def test_454():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_12 = customers_.CustomerAccounts()
    var_13 = "N:.t2[0 nC#+wG8"
    var_12.update_customer(
        email=var_13,
        current_password=[],
        new_name=-2460.95,
        new_email=var_13,
        new_phone=4220,
    )
    var_31 = customers_.CustomerAccounts()
    var_32 = "sha256/available/Payment amount must be greater than 0"
    var_33 = "a*"
    var_34 = "x%Wj\nV)j"
    var_35 = float
    var_31.register_customer(
        name=var_32, email=var_33, phone=var_34, password=var_35, confirm_password=None
    )


def test_455():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_9 = customers_.CustomerAccounts()
    var_10 = "e7;`X;=H@f^|<Bg"
    var_9.login_customer(email=var_10, password=b"\t\xc8dq_\xc10")
    var_25 = customers_.CustomerAccounts()
    var_26 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_27 = int
    var_25.register_customer(
        name=var_26,
        email=var_26,
        phone=var_26,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_27,
    )


def test_456():
    customers_.CustomerAccounts()


def test_457():
    var_0 = customers_.CustomerAccounts()
    var_1 = "I=-?"
    var_2 = lambda *args, **kwargs: True
    var_0.login_customer(email=var_1, password=var_2)


def test_458():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)


def test_459():
    var_0 = customers_.CustomerAccounts()
    var_1 = ""
    var_0.update_customer(
        email=var_1,
        current_password="'616xMQP%> qD2",
        new_name=var_1,
        new_email=var_0,
        new_phone=var_1,
        new_password=b"$}@\xc7\xe3\xb3",
        confirm_password=set(),
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "dQxG|/*&=xd"
    var_3.login_customer(email=var_4, password=var_3)


def test_460():
    var_0 = customers_.CustomerAccounts()
    var_1 = "I=-?"
    var_2 = lambda *args, **kwargs: True
    var_0.login_customer(email=var_1, password=var_2)
    var_8 = customers_.CustomerAccounts()
    var_9 = "N:.t2[0 nC#+wG8"
    var_8.update_customer(
        email=var_9,
        current_password=[],
        new_name=-2460.95,
        new_email=var_9,
        new_phone=4220,
    )


def test_461():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_17 = customers_.CustomerAccounts()
    var_18 = "N:.t2[0 nC#+wG8"
    var_17.update_customer(
        email=var_18,
        current_password=[],
        new_name=-2460.95,
        new_email=var_18,
        new_phone=4220,
    )


def test_462():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_5 = int
    var_3.register_customer(
        name=var_4,
        email=var_4,
        phone=var_4,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_5,
    )
    var_12 = customers_.CustomerAccounts()
    var_13 = "dQxG|/*&=xd"
    var_12.login_customer(email=var_13, password=var_12)


def test_463():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "e7;`X;=H@f^|<Bg"
    var_3.login_customer(email=var_4, password=b"\t\xc8dq_\xc10")
    var_21 = customers_.CustomerAccounts()
    var_22 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_23 = int
    var_21.register_customer(
        name=var_22,
        email=var_22,
        phone=var_22,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_23,
    )


def test_464():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = "sha256/available/Payment amount must be greater than 0"
    var_9 = "a*"
    var_10 = "x%Wj\nV)j"
    var_11 = float
    var_7.register_customer(
        name=var_8, email=var_9, phone=var_10, password=var_11, confirm_password=None
    )
    var_16 = customers_.CustomerAccounts()
    var_17 = "dQxG|/*&=xd"
    var_16.login_customer(email=var_17, password=var_16)


def test_465():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_15 = customers_.CustomerAccounts()
    var_16 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_17 = int
    var_15.register_customer(
        name=var_16,
        email=var_16,
        phone=var_16,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_17,
    )


def test_466():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "e7;`X;=H@f^|<Bg"
    var_3.login_customer(email=var_4, password=b"\t\xc8dq_\xc10")


def test_467():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_7 = customers_.CustomerAccounts()
    var_8 = "N:.t2[0 nC#+wG8"
    var_7.update_customer(
        email=var_8,
        current_password=[],
        new_name=-2460.95,
        new_email=var_8,
        new_phone=4220,
    )


def test_468():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_10 = customers_.CustomerAccounts()
    var_11 = ""
    var_10.update_customer(
        email=var_11,
        current_password="'616xMQP%> qD2",
        new_name=var_11,
        new_email=var_10,
        new_phone=var_11,
        new_password=b"$}@\xc7\xe3\xb3",
        confirm_password=set(),
    )
    var_38 = customers_.CustomerAccounts()
    var_39 = "sha256/available/Payment amount must be greater than 0"
    var_40 = "a*"
    var_41 = "x%Wj\nV)j"
    var_42 = float
    var_38.register_customer(
        name=var_39, email=var_40, phone=var_41, password=var_42, confirm_password=None
    )


def test_469():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")


def test_470():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_4 = customers_.CustomerAccounts()
    var_5 = "N:.t2[0 nC#+wG8"
    var_4.update_customer(
        email=var_5,
        current_password=[],
        new_name=-2460.95,
        new_email=var_5,
        new_phone=4220,
    )
    var_33 = customers_.CustomerAccounts()
    var_34 = "sha256/available/Payment amount must be greater than 0"
    var_35 = "a*"
    var_36 = "x%Wj\nV)j"
    var_37 = float
    var_33.register_customer(
        name=var_34, email=var_35, phone=var_36, password=var_37, confirm_password=None
    )


def test_471():
    var_0 = customers_.CustomerAccounts()
    var_1 = "I=-?"
    var_2 = lambda *args, **kwargs: True
    var_0.login_customer(email=var_1, password=var_2)
    var_9 = customers_.CustomerAccounts()
    var_10 = "N:.t2[0 nC#+wG8"
    var_9.update_customer(
        email=var_10,
        current_password=[],
        new_name=-2460.95,
        new_email=var_10,
        new_phone=4220,
    )
    var_12 = customers_.CustomerAccounts()
    var_13 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_14 = int
    var_12.register_customer(
        name=var_13,
        email=var_13,
        phone=var_13,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_14,
    )


def test_472():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_4 = customers_.CustomerAccounts()
    var_5 = "N:.t2[0 nC#+wG8"
    var_4.update_customer(
        email=var_5,
        current_password=[],
        new_name=-2460.95,
        new_email=var_5,
        new_phone=4220,
    )
    var_23 = customers_.CustomerAccounts()
    var_24 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_25 = int
    var_23.register_customer(
        name=var_24,
        email=var_24,
        phone=var_24,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_25,
    )


def test_473():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "e7;`X;=H@f^|<Bg"
    var_3.login_customer(email=var_4, password=b"\t\xc8dq_\xc10")
    var_30 = customers_.CustomerAccounts()
    var_31 = "sha256/available/Payment amount must be greater than 0"
    var_32 = "a*"
    var_33 = "x%Wj\nV)j"
    var_34 = float
    var_30.register_customer(
        name=var_31, email=var_32, phone=var_33, password=var_34, confirm_password=None
    )


def test_474():
    var_0 = customers_.CustomerAccounts()
    var_1 = "j/1}Pwv25"
    var_0.update_customer(
        email=var_1,
        current_password={
            "meat and fish": True,
            "Discount cannot be more than subtotal": -2520,
            "Invalid basket data.": 3611,
        },
        new_name=var_1,
        new_email=var_1,
        new_phone=complex(-493.041, -298.8166024),
        confirm_password=var_1,
    )
    var_6 = customers_.CustomerAccounts()
    var_7 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_8 = int
    var_6.register_customer(
        name=var_7,
        email=var_7,
        phone=var_7,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_8,
    )
    var_14 = customers_.CustomerAccounts()
    var_15 = "e7;`X;=H@f^|<Bg"
    var_14.login_customer(email=var_15, password=b"\t\xc8dq_\xc10")


def test_475():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_4 = customers_.CustomerAccounts()
    var_5 = "N:.t2[0 nC#+wG8"
    var_4.update_customer(
        email=var_5,
        current_password=[],
        new_name=-2460.95,
        new_email=var_5,
        new_phone=4220,
    )


def test_476():
    var_1 = customers_.CustomerAccounts()
    var_2 = "S+Sa"
    var_1.login_customer(email=var_2, password=var_2)
    var_5 = customers_.CustomerAccounts()
    var_6 = "N:.t2[0 nC#+wG8"
    var_5.update_customer(
        email=var_6,
        current_password=[],
        new_name=-2460.95,
        new_email=var_6,
        new_phone=4220,
    )
    var_50 = customers_.CustomerAccounts()
    var_51 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_52 = int
    var_50.register_customer(
        name=var_51,
        email=var_51,
        phone=var_51,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_52,
    )


def test_477():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_5 = int
    var_3.register_customer(
        name=var_4,
        email=var_4,
        phone=var_4,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_5,
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = "S+Sa"
    var_7.login_customer(email=var_8, password=var_8)


def test_478():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_5 = customers_.CustomerAccounts()
    var_6 = "dQxG|/*&=xd"
    var_5.login_customer(email=var_6, password=var_5)


def test_479():
    var_0 = customers_.CustomerAccounts()
    var_1 = '+1cW]-"J;'
    var_2 = lambda *args, **kwargs: 0
    var_3 = "az yT,ZEiLd;$rq)>ng"
    var_0.update_customer(
        email=var_1,
        current_password=var_0,
        new_name=var_2,
        new_email=var_0,
        new_phone=var_3,
        new_password=var_2,
    )
    var_9 = customers_.CustomerAccounts()
    var_10 = "e7;`X;=H@f^|<Bg"
    var_9.login_customer(email=var_10, password=b"\t\xc8dq_\xc10")


def test_480():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_3 = customers_.CustomerAccounts()
    var_4 = "shopper_id"
    var_5 = "Payment method not supported"
    var_6 = ")a"
    var_3.update_customer(
        email=var_4,
        current_password=False,
        new_name=var_5,
        new_email=var_5,
        new_phone=var_6,
        confirm_password=var_4,
    )


def test_481():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_27 = customers_.CustomerAccounts()
    var_28 = "N:.t2[0 nC#+wG8"
    var_27.update_customer(
        email=var_28,
        current_password=[],
        new_name=-2460.95,
        new_email=var_28,
        new_phone=4220,
    )


def test_482():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = '+1cW]-"J;'
    var_5 = lambda *args, **kwargs: 0
    var_6 = "az yT,ZEiLd;$rq)>ng"
    var_3.update_customer(
        email=var_4,
        current_password=var_3,
        new_name=var_5,
        new_email=var_3,
        new_phone=var_6,
        new_password=var_5,
    )
    var_18 = customers_.CustomerAccounts()
    var_19 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_20 = int
    var_18.register_customer(
        name=var_19,
        email=var_19,
        phone=var_19,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_20,
    )


def test_483():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")


def test_484():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")


def test_485():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_5 = int
    var_3.register_customer(
        name=var_4,
        email=var_4,
        phone=var_4,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_5,
    )
    var_14 = customers_.CustomerAccounts()
    var_15 = "dQxG|/*&=xd"
    var_14.login_customer(email=var_15, password=var_14)


def test_486():
    customers_.CustomerAccounts()


def test_487():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_5 = customers_.CustomerAccounts()
    var_6 = "N:.t2[0 nC#+wG8"
    var_5.update_customer(
        email=var_6,
        current_password=[],
        new_name=-2460.95,
        new_email=var_6,
        new_phone=4220,
    )


def test_488():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_16 = customers_.CustomerAccounts()
    var_17 = "N:.t2[0 nC#+wG8"
    var_16.update_customer(
        email=var_17,
        current_password=[],
        new_name=-2460.95,
        new_email=var_17,
        new_phone=4220,
    )


def test_489():
    var_0 = customers_.CustomerAccounts()
    var_1 = "Invalid expiry date"
    var_2 = lambda *args, **kwargs: True
    var_3 = "item4Invalid barcode.4Customer account created successfully4Trolley weight check failed"
    var_0.update_customer(
        email=var_1,
        current_password=var_1,
        new_name=var_2,
        new_email=var_3,
        new_phone=var_3,
        confirm_password=None,
    )


def test_490():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_23 = customers_.CustomerAccounts()
    var_24 = "N:.t2[0 nC#+wG8"
    var_23.update_customer(
        email=var_24,
        current_password=[],
        new_name=-2460.95,
        new_email=var_24,
        new_phone=4220,
    )
    var_26 = customers_.CustomerAccounts()
    var_27 = "sha256/available/Payment amount must be greater than 0"
    var_28 = "a*"
    var_29 = "x%Wj\nV)j"
    var_30 = float
    var_26.register_customer(
        name=var_27, email=var_28, phone=var_29, password=var_30, confirm_password=None
    )


def test_491():
    var_0 = customers_.CustomerAccounts()
    var_1 = "I=-?"
    var_2 = lambda *args, **kwargs: True
    var_0.login_customer(email=var_1, password=var_2)


def test_492():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)


def test_493():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = '+1cW]-"J;'
    var_5 = lambda *args, **kwargs: 0
    var_6 = "az yT,ZEiLd;$rq)>ng"
    var_3.update_customer(
        email=var_4,
        current_password=var_3,
        new_name=var_5,
        new_email=var_3,
        new_phone=var_6,
        new_password=var_5,
    )


def test_494():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = "j/1}Pwv25"
    var_3.update_customer(
        email=var_4,
        current_password={
            "meat and fish": True,
            "Discount cannot be more than subtotal": -2520,
            "Invalid basket data.": 3611,
        },
        new_name=var_4,
        new_email=var_4,
        new_phone=complex(-493.041, -298.8166024),
        confirm_password=var_4,
    )


def test_495():
    var_0 = customers_.CustomerAccounts()
    var_1 = "j/1}Pwv25"
    var_0.update_customer(
        email=var_1,
        current_password={
            "meat and fish": True,
            "Discount cannot be more than subtotal": -2520,
            "Invalid basket data.": 3611,
        },
        new_name=var_1,
        new_email=var_1,
        new_phone=complex(-493.041, -298.8166024),
        confirm_password=var_1,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "dQxG|/*&=xd"
    var_3.login_customer(email=var_4, password=var_3)


def test_496():
    var_0 = customers_.CustomerAccounts()
    var_1 = "j/1}Pwv25"
    var_0.update_customer(
        email=var_1,
        current_password={
            "meat and fish": True,
            "Discount cannot be more than subtotal": -2520,
            "Invalid basket data.": 3611,
        },
        new_name=var_1,
        new_email=var_1,
        new_phone=complex(-493.041, -298.8166024),
        confirm_password=var_1,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "dQxG|/*&=xd"
    var_3.login_customer(email=var_4, password=var_3)


def test_497():
    customers_.CustomerAccounts()


def test_498():
    var_0 = customers_.CustomerAccounts()
    var_1 = "j/1}Pwv25"
    var_0.update_customer(
        email=var_1,
        current_password={
            "meat and fish": True,
            "Discount cannot be more than subtotal": -2520,
            "Invalid basket data.": 3611,
        },
        new_name=var_1,
        new_email=var_1,
        new_phone=complex(-493.041, -298.8166024),
        confirm_password=var_1,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "S+Sa"
    var_3.login_customer(email=var_4, password=var_4)
    var_12 = customers_.CustomerAccounts()
    var_13 = "sha256/available/Payment amount must be greater than 0"
    var_14 = "a*"
    var_15 = "x%Wj\nV)j"
    var_16 = float
    var_12.register_customer(
        name=var_13, email=var_14, phone=var_15, password=var_16, confirm_password=None
    )


def test_499():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_9 = customers_.CustomerAccounts()
    var_10 = ""
    var_9.update_customer(
        email=var_10,
        current_password="'616xMQP%> qD2",
        new_name=var_10,
        new_email=var_9,
        new_phone=var_10,
        new_password=b"$}@\xc7\xe3\xb3",
        confirm_password=set(),
    )
    var_44 = customers_.CustomerAccounts()
    var_45 = "sha256/available/Payment amount must be greater than 0"
    var_46 = "a*"
    var_47 = "x%Wj\nV)j"
    var_48 = float
    var_44.register_customer(
        name=var_45, email=var_46, phone=var_47, password=var_48, confirm_password=None
    )


def test_500():
    var_0 = customers_.CustomerAccounts()
    var_1 = "^H$msWoL\x0c:39e8M*t"
    var_2 = "4\x0c@:?aEZ5"
    var_0.update_customer(
        email=var_1,
        current_password=var_1,
        new_name=var_1,
        new_email=var_1,
        new_phone=var_2,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "sha256/available/Payment amount must be greater than 0"
    var_6 = "a*"
    var_7 = "x%Wj\nV)j"
    var_8 = float
    var_4.register_customer(
        name=var_5, email=var_6, phone=var_7, password=var_8, confirm_password=None
    )
    var_21 = customers_.CustomerAccounts()
    var_22 = "e7;`X;=H@f^|<Bg"
    var_21.login_customer(email=var_22, password=b"\t\xc8dq_\xc10")


def test_501():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_4 = customers_.CustomerAccounts()
    var_5 = "N:.t2[0 nC#+wG8"
    var_4.update_customer(
        email=var_5,
        current_password=[],
        new_name=-2460.95,
        new_email=var_5,
        new_phone=4220,
    )
    var_33 = "N:.t2[0 nC#+wG8"
    var_35 = customers_.CustomerAccounts()
    var_36 = "a"
    var_37 = 'kKf"]!c#?8]\\Ixfk'
    var_35.register_customer(
        name=var_36,
        email=var_36,
        phone=var_36,
        password=var_33,
        confirm_password=var_37,
    )


def test_502():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_10 = customers_.CustomerAccounts()
    var_11 = "dQxG|/*&=xd"
    var_10.login_customer(email=var_11, password=var_10)
    var_43 = customers_.CustomerAccounts()
    var_44 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_45 = int
    var_43.register_customer(
        name=var_44,
        email=var_44,
        phone=var_44,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_45,
    )


def test_503():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "a"
    var_5 = 'kKf"]!c#?8]\\Ixfk'
    var_3.register_customer(
        name=var_4, email=var_4, phone=var_4, password=var_1, confirm_password=var_5
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = "I=-?"
    var_9 = lambda *args, **kwargs: True
    var_7.login_customer(email=var_8, password=var_9)


def test_504():
    var_0 = customers_.CustomerAccounts()
    var_1 = ""
    var_0.update_customer(
        email=var_1,
        current_password="'616xMQP%> qD2",
        new_name=var_1,
        new_email=var_0,
        new_phone=var_1,
        new_password=b"$}@\xc7\xe3\xb3",
        confirm_password=set(),
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "dQxG|/*&=xd"
    var_3.login_customer(email=var_4, password=var_3)


def test_505():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")


def test_506():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "e7;`X;=H@f^|<Bg"
    var_4.login_customer(email=var_5, password=b"\t\xc8dq_\xc10")
    var_16 = customers_.CustomerAccounts()
    var_17 = "sha256/available/Payment amount must be greater than 0"
    var_18 = "a*"
    var_19 = "x%Wj\nV)j"
    var_20 = float
    var_16.register_customer(
        name=var_17, email=var_18, phone=var_19, password=var_20, confirm_password=None
    )


def test_507():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "e7;`X;=H@f^|<Bg"
    var_3.login_customer(email=var_4, password=b"\t\xc8dq_\xc10")
    var_39 = "N:.t2[0 nC#+wG8"
    var_41 = customers_.CustomerAccounts()
    var_42 = "a"
    var_43 = 'kKf"]!c#?8]\\Ixfk'
    var_41.register_customer(
        name=var_42,
        email=var_42,
        phone=var_42,
        password=var_39,
        confirm_password=var_43,
    )


def test_508():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "S+Sa"
    var_4.login_customer(email=var_5, password=var_5)
    var_15 = customers_.CustomerAccounts()
    var_16 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_17 = int
    var_15.register_customer(
        name=var_16,
        email=var_16,
        phone=var_16,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_17,
    )


def test_509():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_5 = int
    var_3.register_customer(
        name=var_4,
        email=var_4,
        phone=var_4,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_5,
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = "dQxG|/*&=xd"
    var_7.login_customer(email=var_8, password=var_7)


def test_510():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "a"
    var_5 = 'kKf"]!c#?8]\\Ixfk'
    var_3.register_customer(
        name=var_4, email=var_4, phone=var_4, password=var_1, confirm_password=var_5
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = "S+Sa"
    var_7.login_customer(email=var_8, password=var_8)


def test_511():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_5 = customers_.CustomerAccounts()
    var_6 = "N:.t2[0 nC#+wG8"
    var_5.update_customer(
        email=var_6,
        current_password=[],
        new_name=-2460.95,
        new_email=var_6,
        new_phone=4220,
    )
    var_24 = customers_.CustomerAccounts()
    var_25 = "sha256/available/Payment amount must be greater than 0"
    var_26 = "a*"
    var_27 = "x%Wj\nV)j"
    var_28 = float
    var_24.register_customer(
        name=var_25, email=var_26, phone=var_27, password=var_28, confirm_password=None
    )


def test_512():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = "e7;`X;=H@f^|<Bg"
    var_7.login_customer(email=var_8, password=b"\t\xc8dq_\xc10")
    var_11 = "N:.t2[0 nC#+wG8"
    var_13 = customers_.CustomerAccounts()
    var_14 = "a"
    var_15 = 'kKf"]!c#?8]\\Ixfk'
    var_13.register_customer(
        name=var_14,
        email=var_14,
        phone=var_14,
        password=var_11,
        confirm_password=var_15,
    )


def test_513():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)


def test_514():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )


def test_515():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "a"
    var_5 = 'kKf"]!c#?8]\\Ixfk'
    var_3.register_customer(
        name=var_4, email=var_4, phone=var_4, password=var_1, confirm_password=var_5
    )
    var_10 = customers_.CustomerAccounts()
    var_11 = "dQxG|/*&=xd"
    var_10.login_customer(email=var_11, password=var_10)


def test_516():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_4 = customers_.CustomerAccounts()
    var_5 = '+1cW]-"J;'
    var_6 = lambda *args, **kwargs: 0
    var_7 = "az yT,ZEiLd;$rq)>ng"
    var_4.update_customer(
        email=var_5,
        current_password=var_4,
        new_name=var_6,
        new_email=var_4,
        new_phone=var_7,
        new_password=var_6,
    )
    var_9 = customers_.CustomerAccounts()
    var_10 = "sha256/available/Payment amount must be greater than 0"
    var_11 = "a*"
    var_12 = "x%Wj\nV)j"
    var_13 = float
    var_9.register_customer(
        name=var_10, email=var_11, phone=var_12, password=var_13, confirm_password=None
    )


def test_517():
    var_0 = customers_.CustomerAccounts()
    var_1 = ""
    var_0.update_customer(
        email=var_1,
        current_password="'616xMQP%> qD2",
        new_name=var_1,
        new_email=var_0,
        new_phone=var_1,
        new_password=b"$}@\xc7\xe3\xb3",
        confirm_password=set(),
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "dQxG|/*&=xd"
    var_3.login_customer(email=var_4, password=var_3)


def test_518():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )


def test_519():
    var_0 = customers_.CustomerAccounts()
    var_1 = "^H$msWoL\x0c:39e8M*t"
    var_2 = "4\x0c@:?aEZ5"
    var_0.update_customer(
        email=var_1,
        current_password=var_1,
        new_name=var_1,
        new_email=var_1,
        new_phone=var_2,
    )
    var_24 = customers_.CustomerAccounts()
    var_25 = "I=-?"
    var_26 = lambda *args, **kwargs: True
    var_24.login_customer(email=var_25, password=var_26)


def test_520():
    customers_.CustomerAccounts()


def test_521():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_4 = customers_.CustomerAccounts()
    var_5 = "N:.t2[0 nC#+wG8"
    var_4.update_customer(
        email=var_5,
        current_password=[],
        new_name=-2460.95,
        new_email=var_5,
        new_phone=4220,
    )
    var_40 = customers_.CustomerAccounts()
    var_41 = "sha256/available/Payment amount must be greater than 0"
    var_42 = "a*"
    var_43 = "x%Wj\nV)j"
    var_44 = float
    var_40.register_customer(
        name=var_41, email=var_42, phone=var_43, password=var_44, confirm_password=None
    )


def test_522():
    var_0 = customers_.CustomerAccounts()
    var_1 = "^H$msWoL\x0c:39e8M*t"
    var_2 = "4\x0c@:?aEZ5"
    var_0.update_customer(
        email=var_1,
        current_password=var_1,
        new_name=var_1,
        new_email=var_1,
        new_phone=var_2,
    )
    var_14 = customers_.CustomerAccounts()
    var_15 = "e7;`X;=H@f^|<Bg"
    var_14.login_customer(email=var_15, password=b"\t\xc8dq_\xc10")
    var_20 = "N:.t2[0 nC#+wG8"
    var_22 = customers_.CustomerAccounts()
    var_23 = "a"
    var_24 = 'kKf"]!c#?8]\\Ixfk'
    var_22.register_customer(
        name=var_23,
        email=var_23,
        phone=var_23,
        password=var_20,
        confirm_password=var_24,
    )


def test_523():
    var_0 = customers_.CustomerAccounts()
    var_1 = '^l\x0bzAxwr4.#|"'
    var_2 = "Invalid delivery reference/category/Expiry month must be between 01 and 12/Discount: -£"
    var_3 = '"i1ot'
    var_4 = "damaged,Invalid product barcode"
    var_0.update_customer(
        email=var_1,
        current_password=var_2,
        new_name=var_3,
        new_email=var_1,
        new_phone=var_4,
    )
    var_11 = customers_.CustomerAccounts()
    var_12 = "e7;`X;=H@f^|<Bg"
    var_11.login_customer(email=var_12, password=b"\t\xc8dq_\xc10")
    var_29 = "N:.t2[0 nC#+wG8"
    var_31 = customers_.CustomerAccounts()
    var_32 = "a"
    var_33 = 'kKf"]!c#?8]\\Ixfk'
    var_31.register_customer(
        name=var_32,
        email=var_32,
        phone=var_32,
        password=var_29,
        confirm_password=var_33,
    )


def test_524():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)


def test_525():
    var_0 = customers_.CustomerAccounts()
    var_1 = "e7;`X;=H@f^|<Bg"
    var_0.login_customer(email=var_1, password=b"\t\xc8dq_\xc10")
    var_3 = customers_.CustomerAccounts()
    var_4 = "N:.t2[0 nC#+wG8"
    var_3.update_customer(
        email=var_4,
        current_password=[],
        new_name=-2460.95,
        new_email=var_4,
        new_phone=4220,
    )
    var_12 = "N:.t2[0 nC#+wG8"
    var_14 = customers_.CustomerAccounts()
    var_15 = "a"
    var_16 = 'kKf"]!c#?8]\\Ixfk'
    var_14.register_customer(
        name=var_15,
        email=var_15,
        phone=var_15,
        password=var_12,
        confirm_password=var_16,
    )


def test_526():
    var_0 = customers_.CustomerAccounts()
    var_1 = ""
    var_0.update_customer(
        email=var_1,
        current_password="'616xMQP%> qD2",
        new_name=var_1,
        new_email=var_0,
        new_phone=var_1,
        new_password=b"$}@\xc7\xe3\xb3",
        confirm_password=set(),
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "e7;`X;=H@f^|<Bg"
    var_3.login_customer(email=var_4, password=b"\t\xc8dq_\xc10")


def test_527():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_13 = customers_.CustomerAccounts()
    var_14 = "N:.t2[0 nC#+wG8"
    var_13.update_customer(
        email=var_14,
        current_password=[],
        new_name=-2460.95,
        new_email=var_14,
        new_phone=4220,
    )


def test_528():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_9 = customers_.CustomerAccounts()
    var_10 = '^l\x0bzAxwr4.#|"'
    var_11 = "Invalid delivery reference/category/Expiry month must be between 01 and 12/Discount: -£"
    var_12 = '"i1ot'
    var_13 = "damaged,Invalid product barcode"
    var_9.update_customer(
        email=var_10,
        current_password=var_11,
        new_name=var_12,
        new_email=var_10,
        new_phone=var_13,
    )
    var_28 = customers_.CustomerAccounts()
    var_29 = "sha256/available/Payment amount must be greater than 0"
    var_30 = "a*"
    var_31 = "x%Wj\nV)j"
    var_32 = float
    var_28.register_customer(
        name=var_29, email=var_30, phone=var_31, password=var_32, confirm_password=None
    )


def test_529():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_8 = customers_.CustomerAccounts()
    var_9 = "N:.t2[0 nC#+wG8"
    var_8.update_customer(
        email=var_9,
        current_password=[],
        new_name=-2460.95,
        new_email=var_9,
        new_phone=4220,
    )
    var_11 = customers_.CustomerAccounts()
    var_12 = "a"
    var_13 = 'kKf"]!c#?8]\\Ixfk'
    var_11.register_customer(
        name=var_12, email=var_12, phone=var_12, password=var_9, confirm_password=var_13
    )


def test_530():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )


def test_531():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_5 = int
    var_3.register_customer(
        name=var_4,
        email=var_4,
        phone=var_4,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_5,
    )
    var_10 = customers_.CustomerAccounts()
    var_11 = "dQxG|/*&=xd"
    var_10.login_customer(email=var_11, password=var_10)


def test_532():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_9 = customers_.CustomerAccounts()
    var_10 = ""
    var_9.update_customer(
        email=var_10,
        current_password="'616xMQP%> qD2",
        new_name=var_10,
        new_email=var_9,
        new_phone=var_10,
        new_password=b"$}@\xc7\xe3\xb3",
        confirm_password=set(),
    )
    var_21 = customers_.CustomerAccounts()
    var_22 = "sha256/available/Payment amount must be greater than 0"
    var_23 = "a*"
    var_24 = "x%Wj\nV)j"
    var_25 = float
    var_21.register_customer(
        name=var_22, email=var_23, phone=var_24, password=var_25, confirm_password=None
    )


def test_533():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = "e7;`X;=H@f^|<Bg"
    var_7.login_customer(email=var_8, password=b"\t\xc8dq_\xc10")


def test_534():
    var_0 = customers_.CustomerAccounts()
    var_1 = "I=-?"
    var_2 = lambda *args, **kwargs: True
    var_0.login_customer(email=var_1, password=var_2)
    var_4 = customers_.CustomerAccounts()
    var_5 = '+1cW]-"J;'
    var_6 = lambda *args, **kwargs: 0
    var_7 = "az yT,ZEiLd;$rq)>ng"
    var_4.update_customer(
        email=var_5,
        current_password=var_4,
        new_name=var_6,
        new_email=var_4,
        new_phone=var_7,
        new_password=var_6,
    )


def test_535():
    var_1 = customers_.CustomerAccounts()
    var_2 = "N:.t2[0 nC#+wG8"
    var_1.update_customer(
        email=var_2,
        current_password=[],
        new_name=-2460.95,
        new_email=var_2,
        new_phone=4220,
    )
    var_5 = customers_.CustomerAccounts()
    var_6 = "e7;`X;=H@f^|<Bg"
    var_5.login_customer(email=var_6, password=b"\t\xc8dq_\xc10")
    var_27 = "N:.t2[0 nC#+wG8"
    var_29 = customers_.CustomerAccounts()
    var_30 = "a"
    var_31 = 'kKf"]!c#?8]\\Ixfk'
    var_29.register_customer(
        name=var_30,
        email=var_30,
        phone=var_30,
        password=var_27,
        confirm_password=var_31,
    )


def test_536():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_18 = "N:.t2[0 nC#+wG8"
    var_20 = customers_.CustomerAccounts()
    var_21 = "a"
    var_22 = 'kKf"]!c#?8]\\Ixfk'
    var_20.register_customer(
        name=var_21,
        email=var_21,
        phone=var_21,
        password=var_18,
        confirm_password=var_22,
    )
    var_24 = "[\\w.+-]+@[\\w.-]+\\.[A-Za-z]{2,}:Maximum stock must be a positive integer:max_quantity"
    var_20.login_customer(email=var_18, password=var_24)


def test_537():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)


def test_538():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_12 = customers_.CustomerAccounts()
    var_13 = "e7;`X;=H@f^|<Bg"
    var_12.login_customer(email=var_13, password=b"\t\xc8dq_\xc10")
    var_23 = customers_.CustomerAccounts()
    var_24 = "sha256/available/Payment amount must be greater than 0"
    var_25 = "a*"
    var_26 = "x%Wj\nV)j"
    var_27 = float
    var_23.register_customer(
        name=var_24, email=var_25, phone=var_26, password=var_27, confirm_password=None
    )


def test_539():
    var_0 = customers_.CustomerAccounts()
    var_1 = ""
    var_0.update_customer(
        email=var_1,
        current_password="'616xMQP%> qD2",
        new_name=var_1,
        new_email=var_0,
        new_phone=var_1,
        new_password=b"$}@\xc7\xe3\xb3",
        confirm_password=set(),
    )


def test_540():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_8 = customers_.CustomerAccounts()
    var_9 = "N:.t2[0 nC#+wG8"
    var_8.update_customer(
        email=var_9,
        current_password=[],
        new_name=-2460.95,
        new_email=var_9,
        new_phone=4220,
    )
    var_19 = customers_.CustomerAccounts()
    var_20 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_21 = int
    var_19.register_customer(
        name=var_20,
        email=var_20,
        phone=var_20,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_21,
    )


def test_541():
    var_0 = customers_.CustomerAccounts()
    var_1 = ""
    var_0.update_customer(
        email=var_1,
        current_password="'616xMQP%> qD2",
        new_name=var_1,
        new_email=var_0,
        new_phone=var_1,
        new_password=b"$}@\xc7\xe3\xb3",
        confirm_password=set(),
    )
    var_7 = "N:.t2[0 nC#+wG8"
    var_9 = customers_.CustomerAccounts()
    var_10 = "a"
    var_11 = 'kKf"]!c#?8]\\Ixfk'
    var_9.register_customer(
        name=var_10, email=var_10, phone=var_10, password=var_7, confirm_password=var_11
    )
    var_23 = customers_.CustomerAccounts()
    var_24 = "e7;`X;=H@f^|<Bg"
    var_23.login_customer(email=var_24, password=b"\t\xc8dq_\xc10")


def test_542():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_7 = customers_.CustomerAccounts()
    var_8 = "N:.t2[0 nC#+wG8"
    var_7.update_customer(
        email=var_8,
        current_password=[],
        new_name=-2460.95,
        new_email=var_8,
        new_phone=4220,
    )


def test_543():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "a"
    var_5 = 'kKf"]!c#?8]\\Ixfk'
    var_3.register_customer(
        name=var_4, email=var_4, phone=var_4, password=var_1, confirm_password=var_5
    )
    var_7 = "[\\w.+-]+@[\\w.-]+\\.[A-Za-z]{2,}:Maximum stock must be a positive integer:max_quantity"
    var_3.login_customer(email=var_1, password=var_7)


def test_544():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "e7;`X;=H@f^|<Bg"
    var_3.login_customer(email=var_4, password=b"\t\xc8dq_\xc10")
    var_21 = customers_.CustomerAccounts()
    var_22 = "sha256/available/Payment amount must be greater than 0"
    var_23 = "a*"
    var_24 = "x%Wj\nV)j"
    var_25 = float
    var_21.register_customer(
        name=var_22, email=var_23, phone=var_24, password=var_25, confirm_password=None
    )


def test_545():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_11 = customers_.CustomerAccounts()
    var_12 = "S+Sa"
    var_11.login_customer(email=var_12, password=var_12)


def test_546():
    var_0 = customers_.CustomerAccounts()
    var_1 = "^Xo(e0 r:n;^"
    var_0.login_customer(email=var_1, password=complex(-2736.0659321, 712.0597216))


def test_547():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_13 = customers_.CustomerAccounts()
    var_14 = "N:.t2[0 nC#+wG8"
    var_13.update_customer(
        email=var_14,
        current_password=[],
        new_name=-2460.95,
        new_email=var_14,
        new_phone=4220,
    )


def test_548():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "dQxG|/*&=xd"
    var_4.login_customer(email=var_5, password=var_4)


def test_549():
    var_0 = customers_.CustomerAccounts()
    var_1 = "sha256/available/Payment amount must be greater than 0"
    var_2 = "a*"
    var_3 = "x%Wj\nV)j"
    var_4 = float
    var_0.register_customer(
        name=var_1, email=var_2, phone=var_3, password=var_4, confirm_password=None
    )
    var_6 = customers_.CustomerAccounts()
    var_7 = "S+Sa"
    var_6.login_customer(email=var_7, password=var_7)
    var_14 = customers_.CustomerAccounts()
    var_15 = ""
    var_14.update_customer(
        email=var_15,
        current_password="'616xMQP%> qD2",
        new_name=var_15,
        new_email=var_14,
        new_phone=var_15,
        new_password=b"$}@\xc7\xe3\xb3",
        confirm_password=set(),
    )


def test_550():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_12 = customers_.CustomerAccounts()
    var_13 = "gTQ4bX4ui$ZUuP_"
    var_14 = "B,"
    var_12.register_customer(
        name=var_13,
        email="1M\\lt",
        phone=var_14,
        password=var_13,
        confirm_password=var_14,
    )
    var_16 = customers_.CustomerAccounts()
    var_17 = "N:.t2[0 nC#+wG8"
    var_16.update_customer(
        email=var_17,
        current_password=[],
        new_name=-2460.95,
        new_email=var_17,
        new_phone=4220,
    )


def test_551():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_9 = customers_.CustomerAccounts()
    var_10 = '^l\x0bzAxwr4.#|"'
    var_11 = "Invalid delivery reference/category/Expiry month must be between 01 and 12/Discount: -£"
    var_12 = '"i1ot'
    var_13 = "damaged,Invalid product barcode"
    var_9.update_customer(
        email=var_10,
        current_password=var_11,
        new_name=var_12,
        new_email=var_10,
        new_phone=var_13,
    )


def test_552():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_14 = customers_.CustomerAccounts()
    var_15 = "e7;`X;=H@f^|<Bg"
    var_14.login_customer(email=var_15, password=b"\t\xc8dq_\xc10")
    var_27 = customers_.CustomerAccounts()
    var_28 = "gTQ4bX4ui$ZUuP_"
    var_29 = "B,"
    var_27.register_customer(
        name=var_28,
        email="1M\\lt",
        phone=var_29,
        password=var_28,
        confirm_password=var_29,
    )


def test_553():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)


def test_554():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_3 = customers_.CustomerAccounts()
    var_4 = "N:.t2[0 nC#+wG8"
    var_3.update_customer(
        email=var_4,
        current_password=[],
        new_name=-2460.95,
        new_email=var_4,
        new_phone=4220,
    )
    var_15 = "N:.t2[0 nC#+wG8"
    var_17 = customers_.CustomerAccounts()
    var_18 = "a"
    var_19 = 'kKf"]!c#?8]\\Ixfk'
    var_17.register_customer(
        name=var_18,
        email=var_18,
        phone=var_18,
        password=var_15,
        confirm_password=var_19,
    )


def test_555():
    var_0 = customers_.CustomerAccounts()
    var_1 = '^l\x0bzAxwr4.#|"'
    var_2 = "Invalid delivery reference/category/Expiry month must be between 01 and 12/Discount: -£"
    var_3 = '"i1ot'
    var_4 = "damaged,Invalid product barcode"
    var_0.update_customer(
        email=var_1,
        current_password=var_2,
        new_name=var_3,
        new_email=var_1,
        new_phone=var_4,
    )


def test_556():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_12 = customers_.CustomerAccounts()
    var_13 = "N:.t2[0 nC#+wG8"
    var_12.update_customer(
        email=var_13,
        current_password=[],
        new_name=-2460.95,
        new_email=var_13,
        new_phone=4220,
    )
    var_24 = customers_.CustomerAccounts()
    var_25 = "sha256/available/Payment amount must be greater than 0"
    var_26 = "a*"
    var_27 = "x%Wj\nV)j"
    var_28 = float
    var_24.register_customer(
        name=var_25, email=var_26, phone=var_27, password=var_28, confirm_password=None
    )


def test_557():
    customers_.CustomerAccounts()


def test_558():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_3 = hash
    var_0.update_customer(
        email='$EVB#B?t"yN`\x0c',
        current_password=var_3,
        new_name=var_1,
        new_email=var_1,
        new_phone=var_1,
    )


def test_559():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = "S+Sa"
    var_7.login_customer(email=var_8, password=var_8)


def test_560():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_11 = customers_.CustomerAccounts()
    var_12 = "N:.t2[0 nC#+wG8"
    var_11.update_customer(
        email=var_12,
        current_password=[],
        new_name=-2460.95,
        new_email=var_12,
        new_phone=4220,
    )
    var_27 = customers_.CustomerAccounts()
    var_28 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_29 = int
    var_27.register_customer(
        name=var_28,
        email=var_28,
        phone=var_28,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_29,
    )


def test_561():
    var_0 = customers_.CustomerAccounts()
    var_1 = '^l\x0bzAxwr4.#|"'
    var_2 = "Invalid delivery reference/category/Expiry month must be between 01 and 12/Discount: -£"
    var_3 = '"i1ot'
    var_4 = "damaged,Invalid product barcode"
    var_0.update_customer(
        email=var_1,
        current_password=var_2,
        new_name=var_3,
        new_email=var_1,
        new_phone=var_4,
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = "e7;`X;=H@f^|<Bg"
    var_7.login_customer(email=var_8, password=b"\t\xc8dq_\xc10")


def test_562():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_9 = customers_.CustomerAccounts()
    var_10 = "j/1}Pwv25"
    var_9.update_customer(
        email=var_10,
        current_password={
            "meat and fish": True,
            "Discount cannot be more than subtotal": -2520,
            "Invalid basket data.": 3611,
        },
        new_name=var_10,
        new_email=var_10,
        new_phone=complex(-493.041, -298.8166024),
        confirm_password=var_10,
    )
    var_13 = "N:.t2[0 nC#+wG8"
    var_15 = customers_.CustomerAccounts()
    var_16 = "a"
    var_17 = 'kKf"]!c#?8]\\Ixfk'
    var_15.register_customer(
        name=var_16,
        email=var_16,
        phone=var_16,
        password=var_13,
        confirm_password=var_17,
    )


def test_563():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_4 = customers_.CustomerAccounts()
    var_5 = "N:.t2[0 nC#+wG8"
    var_4.update_customer(
        email=var_5,
        current_password=[],
        new_name=-2460.95,
        new_email=var_5,
        new_phone=4220,
    )


def test_564():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_4 = customers_.CustomerAccounts()
    var_5 = "N:.t2[0 nC#+wG8"
    var_4.update_customer(
        email=var_5,
        current_password=[],
        new_name=-2460.95,
        new_email=var_5,
        new_phone=4220,
    )


def test_565():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_9 = customers_.CustomerAccounts()
    var_10 = "N:.t2[0 nC#+wG8"
    var_9.update_customer(
        email=var_10,
        current_password=[],
        new_name=-2460.95,
        new_email=var_10,
        new_phone=4220,
    )
    var_12 = customers_.CustomerAccounts()
    var_13 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_14 = int
    var_12.register_customer(
        name=var_13,
        email=var_13,
        phone=var_13,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_14,
    )


def test_566():
    var_0 = customers_.CustomerAccounts()
    var_1 = "j/1}Pwv25"
    var_0.update_customer(
        email=var_1,
        current_password={
            "meat and fish": True,
            "Discount cannot be more than subtotal": -2520,
            "Invalid basket data.": 3611,
        },
        new_name=var_1,
        new_email=var_1,
        new_phone=complex(-493.041, -298.8166024),
        confirm_password=var_1,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "S+Sa"
    var_3.login_customer(email=var_4, password=var_4)
    var_7 = "N:.t2[0 nC#+wG8"
    var_9 = customers_.CustomerAccounts()
    var_10 = "a"
    var_11 = 'kKf"]!c#?8]\\Ixfk'
    var_9.register_customer(
        name=var_10, email=var_10, phone=var_10, password=var_7, confirm_password=var_11
    )


def test_567():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)


def test_568():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_4 = customers_.CustomerAccounts()
    var_5 = "N:.t2[0 nC#+wG8"
    var_4.update_customer(
        email=var_5,
        current_password=[],
        new_name=-2460.95,
        new_email=var_5,
        new_phone=4220,
    )
    var_9 = "N:.t2[0 nC#+wG8"
    var_11 = customers_.CustomerAccounts()
    var_12 = "a"
    var_13 = 'kKf"]!c#?8]\\Ixfk'
    var_11.register_customer(
        name=var_12, email=var_12, phone=var_12, password=var_9, confirm_password=var_13
    )


def test_569():
    var_0 = customers_.CustomerAccounts()
    var_1 = "sha256/available/Payment amount must be greater than 0"
    var_2 = "a*"
    var_3 = "x%Wj\nV)j"
    var_4 = float
    var_0.register_customer(
        name=var_1, email=var_2, phone=var_3, password=var_4, confirm_password=None
    )
    var_6 = customers_.CustomerAccounts()
    var_7 = "S+Sa"
    var_6.login_customer(email=var_7, password=var_7)
    var_10 = customers_.CustomerAccounts()
    var_11 = "N:.t2[0 nC#+wG8"
    var_10.update_customer(
        email=var_11,
        current_password=[],
        new_name=-2460.95,
        new_email=var_11,
        new_phone=4220,
    )


def test_570():
    var_0 = customers_.CustomerAccounts()
    var_1 = "j/1}Pwv25"
    var_0.update_customer(
        email=var_1,
        current_password={
            "meat and fish": True,
            "Discount cannot be more than subtotal": -2520,
            "Invalid basket data.": 3611,
        },
        new_name=var_1,
        new_email=var_1,
        new_phone=complex(-493.041, -298.8166024),
        confirm_password=var_1,
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = "e7;`X;=H@f^|<Bg"
    var_7.login_customer(email=var_8, password=b"\t\xc8dq_\xc10")


def test_571():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_7 = customers_.CustomerAccounts()
    var_8 = "j/1}Pwv25"
    var_7.update_customer(
        email=var_8,
        current_password={
            "meat and fish": True,
            "Discount cannot be more than subtotal": -2520,
            "Invalid basket data.": 3611,
        },
        new_name=var_8,
        new_email=var_8,
        new_phone=complex(-493.041, -298.8166024),
        confirm_password=var_8,
    )


def test_572():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_5 = customers_.CustomerAccounts()
    var_6 = "I=-?"
    var_7 = lambda *args, **kwargs: True
    var_5.login_customer(email=var_6, password=var_7)
    var_32 = customers_.CustomerAccounts()
    var_33 = "gTQ4bX4ui$ZUuP_"
    var_34 = "B,"
    var_32.register_customer(
        name=var_33,
        email="1M\\lt",
        phone=var_34,
        password=var_33,
        confirm_password=var_34,
    )


def test_573():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_13 = customers_.CustomerAccounts()
    var_14 = "N:.t2[0 nC#+wG8"
    var_13.update_customer(
        email=var_14,
        current_password=[],
        new_name=-2460.95,
        new_email=var_14,
        new_phone=4220,
    )
    var_16 = customers_.CustomerAccounts()
    var_17 = "a"
    var_18 = 'kKf"]!c#?8]\\Ixfk'
    var_16.register_customer(
        name=var_17,
        email=var_17,
        phone=var_17,
        password=var_14,
        confirm_password=var_18,
    )


def test_574():
    var_0 = customers_.CustomerAccounts()
    var_1 = "e7;`X;=H@f^|<Bg"
    var_0.login_customer(email=var_1, password=b"\t\xc8dq_\xc10")


def test_575():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_3 = customers_.CustomerAccounts()
    var_4 = '^l\x0bzAxwr4.#|"'
    var_5 = "Invalid delivery reference/category/Expiry month must be between 01 and 12/Discount: -£"
    var_6 = '"i1ot'
    var_7 = "damaged,Invalid product barcode"
    var_3.update_customer(
        email=var_4,
        current_password=var_5,
        new_name=var_6,
        new_email=var_4,
        new_phone=var_7,
    )
    var_18 = customers_.CustomerAccounts()
    var_19 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_20 = int
    var_18.register_customer(
        name=var_19,
        email=var_19,
        phone=var_19,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_20,
    )


def test_576():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )


def test_577():
    var_0 = customers_.CustomerAccounts()
    var_1 = ""
    var_0.update_customer(
        email=var_1,
        current_password="'616xMQP%> qD2",
        new_name=var_1,
        new_email=var_0,
        new_phone=var_1,
        new_password=b"$}@\xc7\xe3\xb3",
        confirm_password=set(),
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "dQxG|/*&=xd"
    var_3.login_customer(email=var_4, password=var_3)


def test_578():
    var_0 = customers_.CustomerAccounts()
    var_1 = '+1cW]-"J;'
    var_2 = lambda *args, **kwargs: 0
    var_3 = "az yT,ZEiLd;$rq)>ng"
    var_0.update_customer(
        email=var_1,
        current_password=var_0,
        new_name=var_2,
        new_email=var_0,
        new_phone=var_3,
        new_password=var_2,
    )
    var_10 = customers_.CustomerAccounts()
    var_11 = "dQxG|/*&=xd"
    var_10.login_customer(email=var_11, password=var_10)
    var_28 = customers_.CustomerAccounts()
    var_29 = "gTQ4bX4ui$ZUuP_"
    var_30 = "B,"
    var_28.register_customer(
        name=var_29,
        email="1M\\lt",
        phone=var_30,
        password=var_29,
        confirm_password=var_30,
    )


def test_579():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_4 = customers_.CustomerAccounts()
    var_5 = '^l\x0bzAxwr4.#|"'
    var_6 = "Invalid delivery reference/category/Expiry month must be between 01 and 12/Discount: -£"
    var_7 = '"i1ot'
    var_8 = "damaged,Invalid product barcode"
    var_4.update_customer(
        email=var_5,
        current_password=var_6,
        new_name=var_7,
        new_email=var_5,
        new_phone=var_8,
    )
    var_18 = customers_.CustomerAccounts()
    var_19 = "gTQ4bX4ui$ZUuP_"
    var_20 = "B,"
    var_18.register_customer(
        name=var_19,
        email="1M\\lt",
        phone=var_20,
        password=var_19,
        confirm_password=var_20,
    )


def test_580():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_5 = int
    var_3.register_customer(
        name=var_4,
        email=var_4,
        phone=var_4,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_5,
    )


def test_581():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_9 = customers_.CustomerAccounts()
    var_10 = "N:.t2[0 nC#+wG8"
    var_9.update_customer(
        email=var_10,
        current_password=[],
        new_name=-2460.95,
        new_email=var_10,
        new_phone=4220,
    )
    var_12 = customers_.CustomerAccounts()
    var_13 = "a"
    var_14 = 'kKf"]!c#?8]\\Ixfk'
    var_12.register_customer(
        name=var_13,
        email=var_13,
        phone=var_13,
        password=var_10,
        confirm_password=var_14,
    )


def test_582():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)


def test_583():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)


def test_584():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_8 = customers_.CustomerAccounts()
    var_9 = "j/1}Pwv25"
    var_8.update_customer(
        email=var_9,
        current_password={
            "meat and fish": True,
            "Discount cannot be more than subtotal": -2520,
            "Invalid basket data.": 3611,
        },
        new_name=var_9,
        new_email=var_9,
        new_phone=complex(-493.041, -298.8166024),
        confirm_password=var_9,
    )
    var_51 = "N:.t2[0 nC#+wG8"
    var_53 = customers_.CustomerAccounts()
    var_54 = "a"
    var_55 = 'kKf"]!c#?8]\\Ixfk'
    var_53.register_customer(
        name=var_54,
        email=var_54,
        phone=var_54,
        password=var_51,
        confirm_password=var_55,
    )


def test_585():
    var_0 = customers_.CustomerAccounts()
    var_1 = "^H$msWoL\x0c:39e8M*t"
    var_2 = "4\x0c@:?aEZ5"
    var_0.update_customer(
        email=var_1,
        current_password=var_1,
        new_name=var_1,
        new_email=var_1,
        new_phone=var_2,
    )


def test_586():
    customers_.CustomerAccounts()


def test_587():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_5 = customers_.CustomerAccounts()
    var_6 = ""
    var_5.update_customer(
        email=var_6,
        current_password="'616xMQP%> qD2",
        new_name=var_6,
        new_email=var_5,
        new_phone=var_6,
        new_password=b"$}@\xc7\xe3\xb3",
        confirm_password=set(),
    )
    var_41 = customers_.CustomerAccounts()
    var_42 = "gTQ4bX4ui$ZUuP_"
    var_43 = "B,"
    var_41.register_customer(
        name=var_42,
        email="1M\\lt",
        phone=var_43,
        password=var_42,
        confirm_password=var_43,
    )


def test_588():
    var_0 = customers_.CustomerAccounts()
    var_1 = "j/1}Pwv25"
    var_0.update_customer(
        email=var_1,
        current_password={
            "meat and fish": True,
            "Discount cannot be more than subtotal": -2520,
            "Invalid basket data.": 3611,
        },
        new_name=var_1,
        new_email=var_1,
        new_phone=complex(-493.041, -298.8166024),
        confirm_password=var_1,
    )
    var_9 = customers_.CustomerAccounts()
    var_10 = "e7;`X;=H@f^|<Bg"
    var_9.login_customer(email=var_10, password=b"\t\xc8dq_\xc10")


def test_589():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_11 = customers_.CustomerAccounts()
    var_12 = "gTQ4bX4ui$ZUuP_"
    var_13 = "B,"
    var_11.register_customer(
        name=var_12,
        email="1M\\lt",
        phone=var_13,
        password=var_12,
        confirm_password=var_13,
    )
    var_24 = customers_.CustomerAccounts()
    var_25 = "S+Sa"
    var_24.login_customer(email=var_25, password=var_25)


def test_590():
    var_0 = customers_.CustomerAccounts()
    var_1 = "j/1}Pwv25"
    var_0.update_customer(
        email=var_1,
        current_password={
            "meat and fish": True,
            "Discount cannot be more than subtotal": -2520,
            "Invalid basket data.": 3611,
        },
        new_name=var_1,
        new_email=var_1,
        new_phone=complex(-493.041, -298.8166024),
        confirm_password=var_1,
    )
    var_17 = customers_.CustomerAccounts()
    var_18 = "dQxG|/*&=xd"
    var_17.login_customer(email=var_18, password=var_17)


def test_591():
    customers_.CustomerAccounts()


def test_592():
    var_1 = customers_.CustomerAccounts()
    var_2 = ""
    var_1.update_customer(
        email=var_2,
        current_password="'616xMQP%> qD2",
        new_name=var_2,
        new_email=var_1,
        new_phone=var_2,
        new_password=b"$}@\xc7\xe3\xb3",
        confirm_password=set(),
    )
    var_5 = customers_.CustomerAccounts()
    var_6 = "dQxG|/*&=xd"
    var_5.login_customer(email=var_6, password=var_5)


def test_593():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_8 = customers_.CustomerAccounts()
    var_9 = ""
    var_8.update_customer(
        email=var_9,
        current_password="'616xMQP%> qD2",
        new_name=var_9,
        new_email=var_8,
        new_phone=var_9,
        new_password=b"$}@\xc7\xe3\xb3",
        confirm_password=set(),
    )


def test_594():
    var_0 = customers_.CustomerAccounts()
    var_1 = '^l\x0bzAxwr4.#|"'
    var_2 = "Invalid delivery reference/category/Expiry month must be between 01 and 12/Discount: -£"
    var_3 = '"i1ot'
    var_4 = "damaged,Invalid product barcode"
    var_0.update_customer(
        email=var_1,
        current_password=var_2,
        new_name=var_3,
        new_email=var_1,
        new_phone=var_4,
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = "dQxG|/*&=xd"
    var_7.login_customer(email=var_8, password=var_7)


def test_595():
    var_0 = customers_.CustomerAccounts()
    var_1 = '+1cW]-"J;'
    var_2 = lambda *args, **kwargs: 0
    var_3 = "az yT,ZEiLd;$rq)>ng"
    var_0.update_customer(
        email=var_1,
        current_password=var_0,
        new_name=var_2,
        new_email=var_0,
        new_phone=var_3,
        new_password=var_2,
    )
    var_5 = customers_.CustomerAccounts()
    var_6 = "S+Sa"
    var_5.login_customer(email=var_6, password=var_6)
    var_16 = customers_.CustomerAccounts()
    var_17 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_18 = int
    var_16.register_customer(
        name=var_17,
        email=var_17,
        phone=var_17,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_18,
    )


def test_596():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_8 = customers_.CustomerAccounts()
    var_9 = '^l\x0bzAxwr4.#|"'
    var_10 = "Invalid delivery reference/category/Expiry month must be between 01 and 12/Discount: -£"
    var_11 = '"i1ot'
    var_12 = "damaged,Invalid product barcode"
    var_8.update_customer(
        email=var_9,
        current_password=var_10,
        new_name=var_11,
        new_email=var_9,
        new_phone=var_12,
    )


def test_597():
    var_0 = customers_.CustomerAccounts()
    var_1 = "gTQ4bX4ui$ZUuP_"
    var_2 = "B,"
    var_0.register_customer(
        name=var_1, email="1M\\lt", phone=var_2, password=var_1, confirm_password=var_2
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "dQxG|/*&=xd"
    var_4.login_customer(email=var_5, password=var_4)


def test_598():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_4 = customers_.CustomerAccounts()
    var_5 = tuple
    var_4.update_customer(
        email=b"\x13\x0f\x02",
        current_password=[],
        new_name=var_1,
        new_email=var_0,
        new_phone=var_5,
    )
    var_8 = "N:.t2[0 nC#+wG8"
    var_10 = customers_.CustomerAccounts()
    var_11 = "a"
    var_12 = 'kKf"]!c#?8]\\Ixfk'
    var_10.register_customer(
        name=var_11, email=var_11, phone=var_11, password=var_8, confirm_password=var_12
    )


def test_599():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)


def test_600():
    var_0 = customers_.CustomerAccounts()
    var_1 = "X|;b"
    var_0.login_customer(email=var_1, password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = ""
    var_3.update_customer(
        email=var_4,
        current_password="'616xMQP%> qD2",
        new_name=var_4,
        new_email=var_3,
        new_phone=var_4,
        new_password=b"$}@\xc7\xe3\xb3",
        confirm_password=set(),
    )


def test_601():
    var_0 = customers_.CustomerAccounts()
    var_1 = ";zy%;TFN5k"
    var_0.login_customer(email=b"0\x93\xca@\xb0B\xf2T_\xa1", password=var_1)


def test_602():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_4 = customers_.CustomerAccounts()
    var_5 = "N:.t2[0 nC#+wG8"
    var_4.update_customer(
        email=var_5,
        current_password=[],
        new_name=-2460.95,
        new_email=var_5,
        new_phone=4220,
    )


def test_603():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "e7;`X;=H@f^|<Bg"
    var_3.login_customer(email=var_4, password=b"\t\xc8dq_\xc10")
    var_9 = "N:.t2[0 nC#+wG8"
    var_11 = customers_.CustomerAccounts()
    var_12 = "a"
    var_13 = 'kKf"]!c#?8]\\Ixfk'
    var_11.register_customer(
        name=var_12, email=var_12, phone=var_12, password=var_9, confirm_password=var_13
    )


def test_604():
    var_0 = customers_.CustomerAccounts()
    var_1 = "gTQ4bX4ui$ZUuP_"
    var_2 = "B,"
    var_0.register_customer(
        name=var_1, email="1M\\lt", phone=var_2, password=var_1, confirm_password=var_2
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "N:.t2[0 nC#+wG8"
    var_4.update_customer(
        email=var_5,
        current_password=[],
        new_name=-2460.95,
        new_email=var_5,
        new_phone=4220,
    )
    var_15 = customers_.CustomerAccounts()
    var_18 = "[C&[#["
    var_15.login_customer(email=var_18, password=var_18)


def test_605():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_17 = customers_.CustomerAccounts()
    var_18 = "N:.t2[0 nC#+wG8"
    var_17.update_customer(
        email=var_18,
        current_password=[],
        new_name=-2460.95,
        new_email=var_18,
        new_phone=4220,
    )
    var_20 = customers_.CustomerAccounts()
    var_21 = "a"
    var_22 = 'kKf"]!c#?8]\\Ixfk'
    var_20.register_customer(
        name=var_21,
        email=var_21,
        phone=var_21,
        password=var_18,
        confirm_password=var_22,
    )


def test_606():
    var_0 = customers_.CustomerAccounts()
    var_1 = "gTQ4bX4ui$ZUuP_"
    var_2 = "B,"
    var_0.register_customer(
        name=var_1, email="1M\\lt", phone=var_2, password=var_1, confirm_password=var_2
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "j/1}Pwv25"
    var_4.update_customer(
        email=var_5,
        current_password={
            "meat and fish": True,
            "Discount cannot be more than subtotal": -2520,
            "Invalid basket data.": 3611,
        },
        new_name=var_5,
        new_email=var_5,
        new_phone=complex(-493.041, -298.8166024),
        confirm_password=var_5,
    )
    var_9 = customers_.CustomerAccounts()
    var_12 = "[C&[#["
    var_9.login_customer(email=var_12, password=var_12)


def test_607():
    var_0 = customers_.CustomerAccounts()
    var_1 = '^l\x0bzAxwr4.#|"'
    var_2 = "Invalid delivery reference/category/Expiry month must be between 01 and 12/Discount: -£"
    var_3 = '"i1ot'
    var_4 = "damaged,Invalid product barcode"
    var_0.update_customer(
        email=var_1,
        current_password=var_2,
        new_name=var_3,
        new_email=var_1,
        new_phone=var_4,
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = "dQxG|/*&=xd"
    var_7.login_customer(email=var_8, password=var_7)


def test_608():
    var_0 = customers_.CustomerAccounts()
    var_1 = "j/1}Pwv25"
    var_0.update_customer(
        email=var_1,
        current_password={
            "meat and fish": True,
            "Discount cannot be more than subtotal": -2520,
            "Invalid basket data.": 3611,
        },
        new_name=var_1,
        new_email=var_1,
        new_phone=complex(-493.041, -298.8166024),
        confirm_password=var_1,
    )
    var_6 = "N:.t2[0 nC#+wG8"
    var_8 = customers_.CustomerAccounts()
    var_9 = "a"
    var_10 = 'kKf"]!c#?8]\\Ixfk'
    var_8.register_customer(
        name=var_9, email=var_9, phone=var_9, password=var_6, confirm_password=var_10
    )
    var_12 = customers_.CustomerAccounts()
    var_13 = "dQxG|/*&=xd"
    var_12.login_customer(email=var_13, password=var_12)


def test_609():
    var_0 = customers_.CustomerAccounts()
    var_1 = "j/1}Pwv25"
    var_0.update_customer(
        email=var_1,
        current_password={
            "meat and fish": True,
            "Discount cannot be more than subtotal": -2520,
            "Invalid basket data.": 3611,
        },
        new_name=var_1,
        new_email=var_1,
        new_phone=complex(-493.041, -298.8166024),
        confirm_password=var_1,
    )
    var_13 = "N:.t2[0 nC#+wG8"
    var_15 = customers_.CustomerAccounts()
    var_16 = "a"
    var_17 = 'kKf"]!c#?8]\\Ixfk'
    var_15.register_customer(
        name=var_16,
        email=var_16,
        phone=var_16,
        password=var_13,
        confirm_password=var_17,
    )
    var_19 = "[\\w.+-]+@[\\w.-]+\\.[A-Za-z]{2,}:Maximum stock must be a positive integer:max_quantity"
    var_15.login_customer(email=var_13, password=var_19)


def test_610():
    var_0 = customers_.CustomerAccounts()
    var_1 = ""
    var_0.update_customer(
        email=var_1,
        current_password="'616xMQP%> qD2",
        new_name=var_1,
        new_email=var_0,
        new_phone=var_1,
        new_password=b"$}@\xc7\xe3\xb3",
        confirm_password=set(),
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = "S+Sa"
    var_7.login_customer(email=var_8, password=var_8)
    var_42 = customers_.CustomerAccounts()
    var_43 = "sha256/available/Payment amount must be greater than 0"
    var_44 = "a*"
    var_45 = "x%Wj\nV)j"
    var_46 = float
    var_42.register_customer(
        name=var_43, email=var_44, phone=var_45, password=var_46, confirm_password=None
    )


def test_611():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_14 = customers_.CustomerAccounts()
    var_15 = "price_per_kgwItems must be a list or tuple.wmeat and fish"
    var_16 = int
    var_14.register_customer(
        name=var_15,
        email=var_15,
        phone=var_15,
        password={"xNlg}/(!eu:I^", True, 1401.48},
        confirm_password=var_16,
    )
    var_24 = customers_.CustomerAccounts()
    var_25 = "X|;b"
    var_24.login_customer(email=var_25, password=var_25)


def test_612():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_3 = customers_.CustomerAccounts()
    var_4 = "N:.t2[0 nC#+wG8"
    var_3.update_customer(
        email=var_4,
        current_password=[],
        new_name=-2460.95,
        new_email=var_4,
        new_phone=4220,
    )


def test_613():
    var_0 = customers_.CustomerAccounts()
    var_1 = "dQxG|/*&=xd"
    var_0.login_customer(email=var_1, password=var_0)
    var_13 = customers_.CustomerAccounts()
    var_14 = "sha256/available/Payment amount must be greater than 0"
    var_15 = "a*"
    var_16 = "x%Wj\nV)j"
    var_17 = float
    var_13.register_customer(
        name=var_14, email=var_15, phone=var_16, password=var_17, confirm_password=None
    )
    var_19 = customers_.CustomerAccounts()
    var_20 = "N:.t2[0 nC#+wG8"
    var_19.update_customer(
        email=var_20,
        current_password=[],
        new_name=-2460.95,
        new_email=var_20,
        new_phone=4220,
    )


def test_614():
    var_0 = customers_.CustomerAccounts()
    var_1 = "S+Sa"
    var_0.login_customer(email=var_1, password=var_1)
    var_14 = customers_.CustomerAccounts()
    var_15 = "j/1}Pwv25"
    var_14.update_customer(
        email=var_15,
        current_password={
            "meat and fish": True,
            "Discount cannot be more than subtotal": -2520,
            "Invalid basket data.": 3611,
        },
        new_name=var_15,
        new_email=var_15,
        new_phone=complex(-493.041, -298.8166024),
        confirm_password=var_15,
    )


def test_615():
    var_0 = customers_.CustomerAccounts()
    var_1 = "N:.t2[0 nC#+wG8"
    var_0.update_customer(
        email=var_1,
        current_password=[],
        new_name=-2460.95,
        new_email=var_1,
        new_phone=4220,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "S+Sa"
    var_4.login_customer(email=var_5, password=var_5)
    var_13 = "N:.t2[0 nC#+wG8"
    var_15 = customers_.CustomerAccounts()
    var_16 = "a"
    var_17 = 'kKf"]!c#?8]\\Ixfk'
    var_15.register_customer(
        name=var_16,
        email=var_16,
        phone=var_16,
        password=var_13,
        confirm_password=var_17,
    )


def test_616():
    var_0 = customers_.CustomerAccounts()
    var_1 = "sha256/available/Payment amount must be greater than 0"
    var_2 = "a*"
    var_3 = "x%Wj\nV)j"
    var_4 = float
    var_0.register_customer(
        name=var_1, email=var_2, phone=var_3, password=var_4, confirm_password=None
    )
    var_6 = customers_.CustomerAccounts()
    var_7 = "dQxG|/*&=xd"
    var_6.login_customer(email=var_7, password=var_6)
    var_17 = customers_.CustomerAccounts()
    var_18 = '+1cW]-"J;'
    var_19 = lambda *args, **kwargs: 0
    var_20 = "az yT,ZEiLd;$rq)>ng"
    var_17.update_customer(
        email=var_18,
        current_password=var_17,
        new_name=var_19,
        new_email=var_17,
        new_phone=var_20,
        new_password=var_19,
    )


def test_617():
    var_0 = customers_.CustomerAccounts()
    var_1 = "I=-?"
    var_2 = lambda *args, **kwargs: True
    var_0.login_customer(email=var_1, password=var_2)
    var_4 = customers_.CustomerAccounts()
    var_5 = "N:.t2[0 nC#+wG8"
    var_4.update_customer(
        email=var_5,
        current_password=[],
        new_name=-2460.95,
        new_email=var_5,
        new_phone=4220,
    )
    var_34 = "N:.t2[0 nC#+wG8"
    var_36 = customers_.CustomerAccounts()
    var_37 = "a"
    var_38 = 'kKf"]!c#?8]\\Ixfk'
    var_36.register_customer(
        name=var_37,
        email=var_37,
        phone=var_37,
        password=var_34,
        confirm_password=var_38,
    )


def test_618():
    customers_.CustomerAccounts()
