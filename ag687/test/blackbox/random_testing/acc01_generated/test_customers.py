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
    customers_.CustomerAccounts()


def test_2():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )


def test_3():
    customers_.CustomerAccounts()


def test_4():
    var_4 = customers_.CustomerAccounts()
    var_6 = "NN7k?guA~G74Z"
    var_7 = "fruit and vegetablesbalanceCustomer name is required"
    var_8 = object
    var_4.register_customer(
        name=var_6, email=var_6, phone=var_7, password=var_8, confirm_password=var_8
    )


def test_5():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )


def test_6():
    var_1 = customers_.CustomerAccounts()
    var_5 = "2K&k^o="
    var_6 = "Payment method not supported"
    var_7 = hash
    var_8 = "snacks5Item updated and basket total recalculated."
    var_1.register_customer(
        name=var_5, email=var_5, phone=var_6, password=var_7, confirm_password=var_8
    )


def test_7():
    customers_.CustomerAccounts()


def test_8():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_12 = customers_.CustomerAccounts()
    var_13 = customers_.CustomerAccounts()
    var_13.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_13,
        new_phone=var_12,
    )


def test_9():
    var_4 = customers_.CustomerAccounts()
    var_6 = "NN7k?guA~G74Z"
    var_7 = "fruit and vegetablesbalanceCustomer name is required"
    var_8 = object
    var_4.register_customer(
        name=var_6, email=var_6, phone=var_7, password=var_8, confirm_password=var_8
    )
    var_12 = customers_.CustomerAccounts()
    var_13 = customers_.CustomerAccounts()
    var_13.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_13,
        new_phone=var_12,
    )


def test_10():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )


def test_11():
    customers_.CustomerAccounts()


def test_12():
    var_1 = customers_.CustomerAccounts()
    var_2 = customers_.CustomerAccounts()
    var_2.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_2,
        new_phone=var_1,
    )
    var_5 = customers_.CustomerAccounts()
    var_7 = "NN7k?guA~G74Z"
    var_8 = "fruit and vegetablesbalanceCustomer name is required"
    var_9 = object
    var_5.register_customer(
        name=var_7, email=var_7, phone=var_8, password=var_9, confirm_password=var_9
    )


def test_13():
    customers_.CustomerAccounts()


def test_14():
    var_10 = customers_.CustomerAccounts()
    var_12 = "NN7k?guA~G74Z"
    var_13 = "fruit and vegetablesbalanceCustomer name is required"
    var_14 = object
    var_10.register_customer(
        name=var_12,
        email=var_12,
        phone=var_13,
        password=var_14,
        confirm_password=var_14,
    )
    var_16 = customers_.CustomerAccounts()
    var_17 = customers_.CustomerAccounts()
    var_17.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_17,
        new_phone=var_16,
    )


def test_15():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)


def test_16():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = customers_.CustomerAccounts()
    var_4.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_4,
        new_phone=var_3,
    )


def test_17():
    var_9 = customers_.CustomerAccounts()
    var_10 = customers_.CustomerAccounts()
    var_10.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_10,
        new_phone=var_9,
    )
    var_12 = customers_.CustomerAccounts()
    var_13 = lambda *args, **kwargs: 377
    var_12.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_13)
    var_16 = customers_.CustomerAccounts()
    var_18 = "NN7k?guA~G74Z"
    var_19 = "fruit and vegetablesbalanceCustomer name is required"
    var_20 = object
    var_16.register_customer(
        name=var_18,
        email=var_18,
        phone=var_19,
        password=var_20,
        confirm_password=var_20,
    )


def test_18():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = customers_.CustomerAccounts()
    var_8.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_8,
        new_phone=var_7,
    )


def test_19():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_4 = customers_.CustomerAccounts()
    var_6 = "NN7k?guA~G74Z"
    var_7 = "fruit and vegetablesbalanceCustomer name is required"
    var_8 = object
    var_4.register_customer(
        name=var_6, email=var_6, phone=var_7, password=var_8, confirm_password=var_8
    )


def test_20():
    var_7 = customers_.CustomerAccounts()
    var_9 = "NN7k?guA~G74Z"
    var_10 = "fruit and vegetablesbalanceCustomer name is required"
    var_11 = object
    var_7.register_customer(
        name=var_9, email=var_9, phone=var_10, password=var_11, confirm_password=var_11
    )


def test_21():
    var_8 = customers_.CustomerAccounts()
    var_9 = customers_.CustomerAccounts()
    var_9.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_9,
        new_phone=var_8,
    )
    var_17 = customers_.CustomerAccounts()
    var_19 = "NN7k?guA~G74Z"
    var_20 = "fruit and vegetablesbalanceCustomer name is required"
    var_21 = object
    var_17.register_customer(
        name=var_19,
        email=var_19,
        phone=var_20,
        password=var_21,
        confirm_password=var_21,
    )
    var_34 = customers_.CustomerAccounts()
    var_35 = lambda *args, **kwargs: 377
    var_34.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_35)


def test_22():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_1.login_customer(email=var_3, password=var_5)


def test_23():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = lambda *args, **kwargs: 377
    var_7.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_8)
    var_21 = customers_.CustomerAccounts()
    var_22 = customers_.CustomerAccounts()
    var_22.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_22,
        new_phone=var_21,
    )


def test_24():
    var_4 = customers_.CustomerAccounts()
    var_5 = lambda *args, **kwargs: 377
    var_4.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_5)
    var_7 = customers_.CustomerAccounts()
    var_8 = customers_.CustomerAccounts()
    var_8.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_8,
        new_phone=var_7,
    )
    var_18 = customers_.CustomerAccounts()
    var_20 = "NN7k?guA~G74Z"
    var_21 = "fruit and vegetablesbalanceCustomer name is required"
    var_22 = object
    var_18.register_customer(
        name=var_20,
        email=var_20,
        phone=var_21,
        password=var_22,
        confirm_password=var_22,
    )


def test_25():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_5 = customers_.CustomerAccounts()
    var_7 = "NN7k?guA~G74Z"
    var_8 = "fruit and vegetablesbalanceCustomer name is required"
    var_9 = object
    var_5.register_customer(
        name=var_7, email=var_7, phone=var_8, password=var_9, confirm_password=var_9
    )
    var_17 = customers_.CustomerAccounts()
    var_18 = customers_.CustomerAccounts()
    var_18.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_18,
        new_phone=var_17,
    )


def test_26():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_1.login_customer(email=var_3, password=var_5)
    var_8 = customers_.CustomerAccounts()
    var_9 = customers_.CustomerAccounts()
    var_9.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_9,
        new_phone=var_8,
    )


def test_27():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_23 = customers_.CustomerAccounts()
    var_24 = customers_.CustomerAccounts()
    var_24.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_24,
        new_phone=var_23,
    )
    var_27 = customers_.CustomerAccounts()
    var_29 = "NN7k?guA~G74Z"
    var_31 = object
    var_27.login_customer(email=var_29, password=var_31)


def test_28():
    var_6 = customers_.CustomerAccounts()
    var_7 = customers_.CustomerAccounts()
    var_7.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_7,
        new_phone=var_6,
    )
    var_15 = customers_.CustomerAccounts()
    var_17 = "NN7k?guA~G74Z"
    var_18 = "fruit and vegetablesbalanceCustomer name is required"
    var_19 = object
    var_15.register_customer(
        name=var_17,
        email=var_17,
        phone=var_18,
        password=var_19,
        confirm_password=var_19,
    )
    var_21 = customers_.CustomerAccounts()
    var_22 = lambda *args, **kwargs: 377
    var_21.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_22)


def test_29():
    var_7 = customers_.CustomerAccounts()
    var_9 = "NN7k?guA~G74Z"
    var_10 = "fruit and vegetablesbalanceCustomer name is required"
    var_11 = object
    var_7.register_customer(
        name=var_9, email=var_9, phone=var_10, password=var_11, confirm_password=var_11
    )


def test_30():
    var_2 = customers_.CustomerAccounts()
    var_4 = "NN7k?guA~G74Z"
    var_5 = "fruit and vegetablesbalanceCustomer name is required"
    var_6 = object
    var_2.register_customer(
        name=var_4, email=var_4, phone=var_5, password=var_6, confirm_password=var_6
    )
    var_2.login_customer(email=var_4, password=var_6)


def test_31():
    var_12 = customers_.CustomerAccounts()
    var_14 = "NN7k?guA~G74Z"
    var_15 = "fruit and vegetablesbalanceCustomer name is required"
    var_16 = object
    var_12.register_customer(
        name=var_14,
        email=var_14,
        phone=var_15,
        password=var_16,
        confirm_password=var_16,
    )


def test_32():
    var_7 = customers_.CustomerAccounts()
    var_8 = customers_.CustomerAccounts()
    var_8.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_8,
        new_phone=var_7,
    )


def test_33():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_22 = customers_.CustomerAccounts()
    var_24 = "NN7k?guA~G74Z"
    var_26 = object
    var_22.login_customer(email=var_24, password=var_26)
    var_29 = customers_.CustomerAccounts()
    var_30 = customers_.CustomerAccounts()
    var_30.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_30,
        new_phone=var_29,
    )


def test_34():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = customers_.CustomerAccounts()
    var_4.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_4,
        new_phone=var_3,
    )


def test_35():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_10 = customers_.CustomerAccounts()
    var_12 = "NN7k?guA~G74Z"
    var_13 = "fruit and vegetablesbalanceCustomer name is required"
    var_14 = object
    var_10.register_customer(
        name=var_12,
        email=var_12,
        phone=var_13,
        password=var_14,
        confirm_password=var_14,
    )
    var_10.login_customer(email=var_12, password=var_14)


def test_36():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = lambda *args, **kwargs: 377
    var_7.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_8)


def test_37():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = customers_.CustomerAccounts()
    var_4.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_4,
        new_phone=var_3,
    )
    var_37 = customers_.CustomerAccounts()
    var_39 = "NN7k?guA~G74Z"
    var_40 = "fruit and vegetablesbalanceCustomer name is required"
    var_41 = object
    var_37.register_customer(
        name=var_39,
        email=var_39,
        phone=var_40,
        password=var_41,
        confirm_password=var_41,
    )


def test_38():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )


def test_39():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )


def test_40():
    var_2 = customers_.CustomerAccounts()
    var_3 = customers_.CustomerAccounts()
    var_3.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_3,
        new_phone=var_2,
    )
    var_8 = customers_.CustomerAccounts()
    var_9 = "I"
    var_10 = "s]*L&:d="
    var_11 = "<Y;."
    var_12 = "jb"
    var_3.register_customer(
        name=var_9, email=var_10, phone=var_11, password=var_8, confirm_password=var_12
    )


def test_41():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = customers_.CustomerAccounts()
    var_4.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_4,
        new_phone=var_3,
    )
    var_8 = customers_.CustomerAccounts()
    var_10 = "NN7k?guA~G74Z"
    var_11 = "fruit and vegetablesbalanceCustomer name is required"
    var_12 = object
    var_8.register_customer(
        name=var_10,
        email=var_10,
        phone=var_11,
        password=var_12,
        confirm_password=var_12,
    )


def test_42():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = customers_.CustomerAccounts()
    var_4.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_4,
        new_phone=var_3,
    )
    var_14 = customers_.CustomerAccounts()
    var_16 = "NN7k?guA~G74Z"
    var_17 = "fruit and vegetablesbalanceCustomer name is required"
    var_18 = object
    var_14.register_customer(
        name=var_16,
        email=var_16,
        phone=var_17,
        password=var_18,
        confirm_password=var_18,
    )


def test_43():
    customers_.CustomerAccounts()


def test_44():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_11 = customers_.CustomerAccounts()
    var_13 = "NN7k?guA~G74Z"
    var_14 = "fruit and vegetablesbalanceCustomer name is required"
    var_15 = object
    var_11.register_customer(
        name=var_13,
        email=var_13,
        phone=var_14,
        password=var_15,
        confirm_password=var_15,
    )
    var_11.login_customer(email=var_13, password=var_15)


def test_45():
    var_4 = customers_.CustomerAccounts()
    var_5 = lambda *args, **kwargs: 377
    var_4.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_5)
    var_7 = customers_.CustomerAccounts()
    var_8 = customers_.CustomerAccounts()
    var_8.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_8,
        new_phone=var_7,
    )


def test_46():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_11 = customers_.CustomerAccounts()
    var_13 = "NN7k?guA~G74Z"
    var_14 = "fruit and vegetablesbalanceCustomer name is required"
    var_15 = object
    var_11.register_customer(
        name=var_13,
        email=var_13,
        phone=var_14,
        password=var_15,
        confirm_password=var_15,
    )
    var_11.login_customer(email=var_13, password=var_15)


def test_47():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_11 = customers_.CustomerAccounts()
    var_12 = lambda *args, **kwargs: 377
    var_11.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_12)
    var_25 = customers_.CustomerAccounts()
    var_27 = "NN7k?guA~G74Z"
    var_28 = "fruit and vegetablesbalanceCustomer name is required"
    var_29 = object
    var_25.register_customer(
        name=var_27,
        email=var_27,
        phone=var_28,
        password=var_29,
        confirm_password=var_29,
    )


def test_48():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = customers_.CustomerAccounts()
    var_8.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_8,
        new_phone=var_7,
    )
    var_14 = customers_.CustomerAccounts()
    var_15 = lambda *args, **kwargs: 377
    var_14.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_15)


def test_49():
    var_4 = customers_.CustomerAccounts()
    var_5 = customers_.CustomerAccounts()
    var_5.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_5,
        new_phone=var_4,
    )
    var_24 = customers_.CustomerAccounts()
    var_26 = "NN7k?guA~G74Z"
    var_27 = "fruit and vegetablesbalanceCustomer name is required"
    var_28 = object
    var_24.register_customer(
        name=var_26,
        email=var_26,
        phone=var_27,
        password=var_28,
        confirm_password=var_28,
    )
    var_24.login_customer(email=var_26, password=var_28)


def test_50():
    var_1 = customers_.CustomerAccounts()
    var_2 = customers_.CustomerAccounts()
    var_2.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_2,
        new_phone=var_1,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = lambda *args, **kwargs: 377
    var_4.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_5)
    var_19 = customers_.CustomerAccounts()
    var_21 = "NN7k?guA~G74Z"
    var_22 = "fruit and vegetablesbalanceCustomer name is required"
    var_23 = object
    var_19.register_customer(
        name=var_21,
        email=var_21,
        phone=var_22,
        password=var_23,
        confirm_password=var_23,
    )


def test_51():
    customers_.CustomerAccounts()


def test_52():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = customers_.CustomerAccounts()
    var_4.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_4,
        new_phone=var_3,
    )
    var_12 = customers_.CustomerAccounts()
    var_14 = "NN7k?guA~G74Z"
    var_15 = "fruit and vegetablesbalanceCustomer name is required"
    var_16 = object
    var_12.register_customer(
        name=var_14,
        email=var_14,
        phone=var_15,
        password=var_16,
        confirm_password=var_16,
    )


def test_53():
    var_16 = customers_.CustomerAccounts()
    var_17 = customers_.CustomerAccounts()
    var_17.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_17,
        new_phone=var_16,
    )
    var_25 = customers_.CustomerAccounts()
    var_27 = "NN7k?guA~G74Z"
    var_28 = "fruit and vegetablesbalanceCustomer name is required"
    var_29 = object
    var_25.register_customer(
        name=var_27,
        email=var_27,
        phone=var_28,
        password=var_29,
        confirm_password=var_29,
    )
    var_25.login_customer(email=var_27, password=var_29)


def test_54():
    var_12 = customers_.CustomerAccounts()
    var_13 = lambda *args, **kwargs: 377
    var_12.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_13)
    var_15 = customers_.CustomerAccounts()
    var_16 = customers_.CustomerAccounts()
    var_16.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_16,
        new_phone=var_15,
    )


def test_55():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_1.login_customer(email=var_3, password=var_5)
    var_17 = customers_.CustomerAccounts()
    var_18 = customers_.CustomerAccounts()
    var_18.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_18,
        new_phone=var_17,
    )


def test_56():
    var_18 = customers_.CustomerAccounts()
    var_19 = customers_.CustomerAccounts()
    var_19.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_19,
        new_phone=var_18,
    )
    var_27 = customers_.CustomerAccounts()
    var_29 = "NN7k?guA~G74Z"
    var_30 = "fruit and vegetablesbalanceCustomer name is required"
    var_31 = object
    var_27.register_customer(
        name=var_29,
        email=var_29,
        phone=var_30,
        password=var_31,
        confirm_password=var_31,
    )
    var_27.login_customer(email=var_29, password=var_31)


def test_57():
    var_13 = customers_.CustomerAccounts()
    var_15 = "NN7k?guA~G74Z"
    var_16 = "fruit and vegetablesbalanceCustomer name is required"
    var_17 = object
    var_13.register_customer(
        name=var_15,
        email=var_15,
        phone=var_16,
        password=var_17,
        confirm_password=var_17,
    )
    var_33 = customers_.CustomerAccounts()
    var_34 = customers_.CustomerAccounts()
    var_34.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_34,
        new_phone=var_33,
    )


def test_58():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = lambda *args, **kwargs: 377
    var_7.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_8)


def test_59():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )


def test_60():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_8 = customers_.CustomerAccounts()
    var_10 = "NN7k?guA~G74Z"
    var_11 = "fruit and vegetablesbalanceCustomer name is required"
    var_12 = object
    var_8.register_customer(
        name=var_10,
        email=var_10,
        phone=var_11,
        password=var_12,
        confirm_password=var_12,
    )


def test_61():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_16 = customers_.CustomerAccounts()
    var_17 = lambda *args, **kwargs: 377
    var_16.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_17)


def test_62():
    var_11 = customers_.CustomerAccounts()
    var_13 = "NN7k?guA~G74Z"
    var_14 = "fruit and vegetablesbalanceCustomer name is required"
    var_15 = object
    var_11.register_customer(
        name=var_13,
        email=var_13,
        phone=var_14,
        password=var_15,
        confirm_password=var_15,
    )
    var_17 = customers_.CustomerAccounts()
    var_18 = lambda *args, **kwargs: 377
    var_17.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_18)
    var_20 = customers_.CustomerAccounts()
    var_21 = customers_.CustomerAccounts()
    var_21.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_21,
        new_phone=var_20,
    )


def test_63():
    var_2 = customers_.CustomerAccounts()
    var_4 = "NN7k?guA~G74Z"
    var_5 = "fruit and vegetablesbalanceCustomer name is required"
    var_6 = object
    var_2.register_customer(
        name=var_4, email=var_4, phone=var_5, password=var_6, confirm_password=var_6
    )
    var_2.login_customer(email=var_4, password=var_6)
    var_20 = customers_.CustomerAccounts()
    var_21 = customers_.CustomerAccounts()
    var_21.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_21,
        new_phone=var_20,
    )


def test_64():
    var_1 = customers_.CustomerAccounts()
    var_2 = lambda *args, **kwargs: 377
    var_1.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_2)
    var_7 = customers_.CustomerAccounts()
    var_8 = customers_.CustomerAccounts()
    var_8.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_8,
        new_phone=var_7,
    )
    var_12 = customers_.CustomerAccounts()
    var_14 = "NN7k?guA~G74Z"
    var_15 = "fruit and vegetablesbalanceCustomer name is required"
    var_16 = object
    var_12.register_customer(
        name=var_14,
        email=var_14,
        phone=var_15,
        password=var_16,
        confirm_password=var_16,
    )


def test_65():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_8 = customers_.CustomerAccounts()
    var_9 = lambda *args, **kwargs: 377
    var_8.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_9)
    var_11 = customers_.CustomerAccounts()
    var_12 = customers_.CustomerAccounts()
    var_12.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_12,
        new_phone=var_11,
    )


def test_66():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_1.login_customer(email=var_3, password=var_5)


def test_67():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = customers_.CustomerAccounts()
    var_4.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_4,
        new_phone=var_3,
    )
    var_39 = customers_.CustomerAccounts()
    var_41 = "NN7k?guA~G74Z"
    var_42 = "fruit and vegetablesbalanceCustomer name is required"
    var_43 = object
    var_39.register_customer(
        name=var_41,
        email=var_41,
        phone=var_42,
        password=var_43,
        confirm_password=var_43,
    )


def test_68():
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: 377
    var_3.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_4)


def test_69():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )


def test_70():
    var_2 = customers_.CustomerAccounts()
    var_4 = "NN7k?guA~G74Z"
    var_5 = "fruit and vegetablesbalanceCustomer name is required"
    var_6 = object
    var_2.register_customer(
        name=var_4, email=var_4, phone=var_5, password=var_6, confirm_password=var_6
    )


def test_71():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = lambda *args, **kwargs: 377
    var_4.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_5)
    var_37 = customers_.CustomerAccounts()
    var_39 = "NN7k?guA~G74Z"
    var_40 = "fruit and vegetablesbalanceCustomer name is required"
    var_41 = object
    var_37.register_customer(
        name=var_39,
        email=var_39,
        phone=var_40,
        password=var_41,
        confirm_password=var_41,
    )


def test_72():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_13 = customers_.CustomerAccounts()
    var_14 = lambda *args, **kwargs: 377
    var_13.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_14)
    var_34 = customers_.CustomerAccounts()
    var_36 = "NN7k?guA~G74Z"
    var_37 = "fruit and vegetablesbalanceCustomer name is required"
    var_38 = object
    var_34.register_customer(
        name=var_36,
        email=var_36,
        phone=var_37,
        password=var_38,
        confirm_password=var_38,
    )


def test_73():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = lambda *args, **kwargs: 377
    var_7.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_8)
    var_11 = customers_.CustomerAccounts()
    var_13 = "NN7k?guA~G74Z"
    var_14 = "fruit and vegetablesbalanceCustomer name is required"
    var_15 = object
    var_11.register_customer(
        name=var_13,
        email=var_13,
        phone=var_14,
        password=var_15,
        confirm_password=var_15,
    )


def test_74():
    var_8 = customers_.CustomerAccounts()
    var_10 = "NN7k?guA~G74Z"
    var_11 = "fruit and vegetablesbalanceCustomer name is required"
    var_12 = object
    var_8.register_customer(
        name=var_10,
        email=var_10,
        phone=var_11,
        password=var_12,
        confirm_password=var_12,
    )
    var_15 = customers_.CustomerAccounts()
    var_16 = lambda *args, **kwargs: 377
    var_15.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_16)
    var_18 = customers_.CustomerAccounts()
    var_19 = customers_.CustomerAccounts()
    var_19.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_19,
        new_phone=var_18,
    )


def test_75():
    var_4 = customers_.CustomerAccounts()
    var_5 = lambda *args, **kwargs: 377
    var_4.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_5)
    var_7 = customers_.CustomerAccounts()
    var_8 = customers_.CustomerAccounts()
    var_8.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_8,
        new_phone=var_7,
    )
    var_15 = customers_.CustomerAccounts()
    var_17 = "NN7k?guA~G74Z"
    var_18 = "fruit and vegetablesbalanceCustomer name is required"
    var_19 = object
    var_15.register_customer(
        name=var_17,
        email=var_17,
        phone=var_18,
        password=var_19,
        confirm_password=var_19,
    )


def test_76():
    var_21 = customers_.CustomerAccounts()
    var_22 = customers_.CustomerAccounts()
    var_22.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_22,
        new_phone=var_21,
    )


def test_77():
    var_6 = customers_.CustomerAccounts()
    var_7 = customers_.CustomerAccounts()
    var_7.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_7,
        new_phone=var_6,
    )
    var_20 = customers_.CustomerAccounts()
    var_22 = "NN7k?guA~G74Z"
    var_23 = "fruit and vegetablesbalanceCustomer name is required"
    var_24 = object
    var_20.register_customer(
        name=var_22,
        email=var_22,
        phone=var_23,
        password=var_24,
        confirm_password=var_24,
    )


def test_78():
    var_5 = customers_.CustomerAccounts()
    var_6 = customers_.CustomerAccounts()
    var_6.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_6,
        new_phone=var_5,
    )
    var_9 = customers_.CustomerAccounts()
    var_10 = lambda *args, **kwargs: 377
    var_9.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_10)
    var_26 = customers_.CustomerAccounts()
    var_28 = "NN7k?guA~G74Z"
    var_29 = "fruit and vegetablesbalanceCustomer name is required"
    var_30 = object
    var_26.register_customer(
        name=var_28,
        email=var_28,
        phone=var_29,
        password=var_30,
        confirm_password=var_30,
    )


def test_79():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )


def test_80():
    var_3 = customers_.CustomerAccounts()
    var_4 = customers_.CustomerAccounts()
    var_4.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_4,
        new_phone=var_3,
    )


def test_81():
    var_7 = customers_.CustomerAccounts()
    var_8 = customers_.CustomerAccounts()
    var_8.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_8,
        new_phone=var_7,
    )
    var_33 = customers_.CustomerAccounts()
    var_35 = "NN7k?guA~G74Z"
    var_36 = "fruit and vegetablesbalanceCustomer name is required"
    var_37 = object
    var_33.register_customer(
        name=var_35,
        email=var_35,
        phone=var_36,
        password=var_37,
        confirm_password=var_37,
    )
    var_48 = customers_.CustomerAccounts()
    var_50 = "NN7k?guA~G74Z"
    var_52 = object
    var_48.login_customer(email=var_50, password=var_52)


def test_82():
    var_4 = customers_.CustomerAccounts()
    var_6 = "NN7k?guA~G74Z"
    var_7 = "fruit and vegetablesbalanceCustomer name is required"
    var_8 = object
    var_4.register_customer(
        name=var_6, email=var_6, phone=var_7, password=var_8, confirm_password=var_8
    )


def test_83():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = customers_.CustomerAccounts()
    var_4.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_4,
        new_phone=var_3,
    )
    var_14 = customers_.CustomerAccounts()
    var_16 = "NN7k?guA~G74Z"
    var_17 = "fruit and vegetablesbalanceCustomer name is required"
    var_18 = object
    var_14.register_customer(
        name=var_16,
        email=var_16,
        phone=var_17,
        password=var_18,
        confirm_password=var_18,
    )


def test_84():
    var_8 = customers_.CustomerAccounts()
    var_10 = "NN7k?guA~G74Z"
    var_11 = "fruit and vegetablesbalanceCustomer name is required"
    var_12 = object
    var_8.register_customer(
        name=var_10,
        email=var_10,
        phone=var_11,
        password=var_12,
        confirm_password=var_12,
    )
    var_16 = customers_.CustomerAccounts()
    var_18 = "NN7k?guA~G74Z"
    var_20 = object
    var_16.login_customer(email=var_18, password=var_20)


def test_85():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_9 = customers_.CustomerAccounts()
    var_10 = customers_.CustomerAccounts()
    var_10.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_10,
        new_phone=var_9,
    )


def test_86():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_9 = customers_.CustomerAccounts()
    var_11 = "NN7k?guA~G74Z"
    var_13 = object
    var_9.login_customer(email=var_11, password=var_13)
    var_16 = customers_.CustomerAccounts()
    var_17 = customers_.CustomerAccounts()
    var_17.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_17,
        new_phone=var_16,
    )


def test_87():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_4 = customers_.CustomerAccounts()
    var_6 = "NN7k?guA~G74Z"
    var_7 = "fruit and vegetablesbalanceCustomer name is required"
    var_8 = object
    var_4.register_customer(
        name=var_6, email=var_6, phone=var_7, password=var_8, confirm_password=var_8
    )
    var_51 = customers_.CustomerAccounts()
    var_52 = customers_.CustomerAccounts()
    var_52.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_52,
        new_phone=var_51,
    )


def test_88():
    var_6 = customers_.CustomerAccounts()
    var_8 = "NN7k?guA~G74Z"
    var_9 = "fruit and vegetablesbalanceCustomer name is required"
    var_10 = object
    var_6.register_customer(
        name=var_8, email=var_8, phone=var_9, password=var_10, confirm_password=var_10
    )
    var_6.login_customer(email=var_8, password=var_10)


def test_89():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_1.login_customer(email=var_3, password=var_5)
    var_12 = customers_.CustomerAccounts()
    var_13 = customers_.CustomerAccounts()
    var_13.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_13,
        new_phone=var_12,
    )


def test_90():
    var_2 = customers_.CustomerAccounts()
    var_3 = customers_.CustomerAccounts()
    var_4 = customers_.CustomerAccounts()
    var_7 = customers_.CustomerAccounts()
    var_2.update_customer(
        email="Cannot replenish an inactive product",
        current_password=var_7,
        new_name=True,
        new_email=var_3,
        new_phone=var_4,
        new_password=-1943,
    )


def test_91():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_1.login_customer(email=var_3, password=var_5)
    var_25 = customers_.CustomerAccounts()
    var_26 = customers_.CustomerAccounts()
    var_26.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_26,
        new_phone=var_25,
    )
    var_46 = customers_.CustomerAccounts()
    var_46.login_customer(email="E7hm\x0bcPYu1{;R", password=())


def test_92():
    var_5 = customers_.CustomerAccounts()
    var_7 = "NN7k?guA~G74Z"
    var_8 = "fruit and vegetablesbalanceCustomer name is required"
    var_9 = object
    var_5.register_customer(
        name=var_7, email=var_7, phone=var_8, password=var_9, confirm_password=var_9
    )
    var_13 = customers_.CustomerAccounts()
    var_15 = "NN7k?guA~G74Z"
    var_17 = object
    var_13.login_customer(email=var_15, password=var_17)
    var_25 = customers_.CustomerAccounts()
    var_26 = customers_.CustomerAccounts()
    var_26.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_26,
        new_phone=var_25,
    )


def test_93():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_16 = customers_.CustomerAccounts()
    var_18 = "NN7k?guA~G74Z"
    var_19 = "fruit and vegetablesbalanceCustomer name is required"
    var_20 = object
    var_16.register_customer(
        name=var_18,
        email=var_18,
        phone=var_19,
        password=var_20,
        confirm_password=var_20,
    )


def test_94():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_6 = customers_.CustomerAccounts()
    var_7 = customers_.CustomerAccounts()
    var_7.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_7,
        new_phone=var_6,
    )
    var_11 = customers_.CustomerAccounts()
    var_13 = "NN7k?guA~G74Z"
    var_14 = "fruit and vegetablesbalanceCustomer name is required"
    var_15 = object
    var_11.register_customer(
        name=var_13,
        email=var_13,
        phone=var_14,
        password=var_15,
        confirm_password=var_15,
    )


def test_95():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: 377
    var_3.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_4)
    var_7 = customers_.CustomerAccounts()
    var_9 = "NN7k?guA~G74Z"
    var_10 = "fruit and vegetablesbalanceCustomer name is required"
    var_11 = object
    var_7.register_customer(
        name=var_9, email=var_9, phone=var_10, password=var_11, confirm_password=var_11
    )


def test_96():
    var_15 = customers_.CustomerAccounts()
    var_16 = customers_.CustomerAccounts()
    var_16.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_16,
        new_phone=var_15,
    )
    var_20 = customers_.CustomerAccounts()
    var_22 = "NN7k?guA~G74Z"
    var_23 = "fruit and vegetablesbalanceCustomer name is required"
    var_24 = object
    var_20.register_customer(
        name=var_22,
        email=var_22,
        phone=var_23,
        password=var_24,
        confirm_password=var_24,
    )


def test_97():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_17 = customers_.CustomerAccounts()
    var_18 = lambda *args, **kwargs: 377
    var_17.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_18)


def test_98():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_30 = customers_.CustomerAccounts()
    var_32 = "NN7k?guA~G74Z"
    var_33 = "fruit and vegetablesbalanceCustomer name is required"
    var_34 = object
    var_30.register_customer(
        name=var_32,
        email=var_32,
        phone=var_33,
        password=var_34,
        confirm_password=var_34,
    )


def test_99():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_9 = customers_.CustomerAccounts()
    var_11 = "NN7k?guA~G74Z"
    var_12 = "fruit and vegetablesbalanceCustomer name is required"
    var_13 = object
    var_9.register_customer(
        name=var_11,
        email=var_11,
        phone=var_12,
        password=var_13,
        confirm_password=var_13,
    )
    var_9.login_customer(email=var_11, password=var_13)


def test_100():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_8 = customers_.CustomerAccounts()
    var_9 = customers_.CustomerAccounts()
    var_9.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_9,
        new_phone=var_8,
    )
    var_25 = customers_.CustomerAccounts()
    var_27 = "NN7k?guA~G74Z"
    var_29 = object
    var_25.login_customer(email=var_27, password=var_29)


def test_101():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_4 = customers_.CustomerAccounts()
    var_6 = "NN7k?guA~G74Z"
    var_7 = "fruit and vegetablesbalanceCustomer name is required"
    var_8 = object
    var_4.register_customer(
        name=var_6, email=var_6, phone=var_7, password=var_8, confirm_password=var_8
    )
    var_24 = customers_.CustomerAccounts()
    var_25 = customers_.CustomerAccounts()
    var_25.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_25,
        new_phone=var_24,
    )


def test_102():
    var_5 = customers_.CustomerAccounts()
    var_6 = customers_.CustomerAccounts()
    var_6.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_6,
        new_phone=var_5,
    )
    var_9 = customers_.CustomerAccounts()
    var_11 = "NN7k?guA~G74Z"
    var_12 = "fruit and vegetablesbalanceCustomer name is required"
    var_13 = object
    var_9.register_customer(
        name=var_11,
        email=var_11,
        phone=var_12,
        password=var_13,
        confirm_password=var_13,
    )
    var_22 = customers_.CustomerAccounts()
    var_23 = lambda *args, **kwargs: 377
    var_22.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_23)


def test_103():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_9 = customers_.CustomerAccounts()
    var_10 = customers_.CustomerAccounts()
    var_10.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_10,
        new_phone=var_9,
    )
    var_20 = customers_.CustomerAccounts()
    var_22 = "NN7k?guA~G74Z"
    var_23 = "fruit and vegetablesbalanceCustomer name is required"
    var_24 = object
    var_20.register_customer(
        name=var_22,
        email=var_22,
        phone=var_23,
        password=var_24,
        confirm_password=var_24,
    )


def test_104():
    var_0 = customers_.CustomerAccounts()
    var_1 = "IMzMXvYv/A'"
    var_2 = list
    var_0.register_customer(
        name=var_1, email=var_1, phone=var_1, password=var_2, confirm_password=var_1
    )


def test_105():
    var_1 = customers_.CustomerAccounts()
    var_4 = customers_.CustomerAccounts()
    var_6 = "NN7k?guA~G74Z"
    var_7 = "fruit and vegetablesbalanceCustomer name is required"
    var_8 = object
    var_4.register_customer(
        name=var_6, email=var_6, phone=var_7, password=var_8, confirm_password=var_8
    )
    var_15 = object
    var_1.update_customer(
        email=var_7,
        current_password=var_15,
        new_name=False,
        new_email=None,
        new_phone="[A-Za-z0-9][A-Za-z0-9_-]*4/4No product updates provided",
    )


def test_106():
    var_6 = customers_.CustomerAccounts()
    var_7 = lambda *args, **kwargs: 377
    var_6.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_7)
    var_11 = customers_.CustomerAccounts()
    var_13 = "NN7k?guA~G74Z"
    var_14 = "fruit and vegetablesbalanceCustomer name is required"
    var_15 = object
    var_11.register_customer(
        name=var_13,
        email=var_13,
        phone=var_14,
        password=var_15,
        confirm_password=var_15,
    )


def test_107():
    var_2 = customers_.CustomerAccounts()
    var_4 = "NN7k?guA~G74Z"
    var_5 = "fruit and vegetablesbalanceCustomer name is required"
    var_6 = object
    var_2.register_customer(
        name=var_4, email=var_4, phone=var_5, password=var_6, confirm_password=var_6
    )


def test_108():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_1.login_customer(email=var_3, password=var_5)
    var_11 = customers_.CustomerAccounts()
    var_12 = customers_.CustomerAccounts()
    var_12.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_12,
        new_phone=var_11,
    )


def test_109():
    var_7 = customers_.CustomerAccounts()
    var_9 = "NN7k?guA~G74Z"
    var_10 = "fruit and vegetablesbalanceCustomer name is required"
    var_11 = object
    var_7.register_customer(
        name=var_9, email=var_9, phone=var_10, password=var_11, confirm_password=var_11
    )
    var_15 = customers_.CustomerAccounts()
    var_17 = "NN7k?guA~G74Z"
    var_19 = object
    var_15.login_customer(email=var_17, password=var_19)
    var_36 = customers_.CustomerAccounts()
    var_37 = customers_.CustomerAccounts()
    var_37.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_37,
        new_phone=var_36,
    )


def test_110():
    var_0 = customers_.CustomerAccounts()
    var_1 = "IMzMXvYv/A'"
    var_2 = list
    var_0.register_customer(
        name=var_1, email=var_1, phone=var_1, password=var_2, confirm_password=var_1
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = lambda *args, **kwargs: 377
    var_4.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_5)
    var_7 = customers_.CustomerAccounts()
    var_8 = customers_.CustomerAccounts()
    var_8.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_8,
        new_phone=var_7,
    )


def test_111():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_9 = customers_.CustomerAccounts()
    var_10 = "IMzMXvYv/A'"
    var_11 = list
    var_9.register_customer(
        name=var_10,
        email=var_10,
        phone=var_10,
        password=var_11,
        confirm_password=var_10,
    )
    var_14 = customers_.CustomerAccounts()
    var_15 = lambda *args, **kwargs: 377
    var_14.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_15)


def test_112():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_1.login_customer(email=var_3, password=var_5)


def test_113():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_5 = customers_.CustomerAccounts()
    var_7 = "NN7k?guA~G74Z"
    var_8 = "fruit and vegetablesbalanceCustomer name is required"
    var_9 = object
    var_5.register_customer(
        name=var_7, email=var_7, phone=var_8, password=var_9, confirm_password=var_9
    )
    var_33 = customers_.CustomerAccounts()
    var_34 = lambda *args, **kwargs: 377
    var_33.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_34)


def test_114():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_32 = customers_.CustomerAccounts()
    var_33 = customers_.CustomerAccounts()
    var_33.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_33,
        new_phone=var_32,
    )
    var_40 = customers_.CustomerAccounts()
    var_41 = lambda *args, **kwargs: 377
    var_40.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_41)


def test_115():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_1.login_customer(email=var_3, password=var_5)
    var_21 = customers_.CustomerAccounts()
    var_22 = customers_.CustomerAccounts()
    var_22.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_22,
        new_phone=var_21,
    )


def test_116():
    var_0 = customers_.CustomerAccounts()
    var_1 = "IMzMXvYv/A'"
    var_2 = list
    var_0.register_customer(
        name=var_1, email=var_1, phone=var_1, password=var_2, confirm_password=var_1
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = customers_.CustomerAccounts()
    var_5.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_5,
        new_phone=var_4,
    )
    var_10 = customers_.CustomerAccounts()
    var_11 = lambda *args, **kwargs: 377
    var_10.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_11)


def test_117():
    var_13 = customers_.CustomerAccounts()
    var_15 = "NN7k?guA~G74Z"
    var_16 = "fruit and vegetablesbalanceCustomer name is required"
    var_17 = object
    var_13.register_customer(
        name=var_15,
        email=var_15,
        phone=var_16,
        password=var_17,
        confirm_password=var_17,
    )
    var_20 = customers_.CustomerAccounts()
    var_21 = customers_.CustomerAccounts()
    var_21.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_21,
        new_phone=var_20,
    )


def test_118():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = customers_.CustomerAccounts()
    var_4.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_4,
        new_phone=var_3,
    )
    var_25 = "$a\x0bbkf_d"
    var_26 = "summary"
    var_4.register_customer(
        name=b"\xe1\xd1\xa4\xc7Q-",
        email=var_25,
        phone=var_26,
        password=(),
        confirm_password=-2830.56,
    )


def test_119():
    var_2 = customers_.CustomerAccounts()
    var_4 = "NN7k?guA~G74Z"
    var_5 = "fruit and vegetablesbalanceCustomer name is required"
    var_6 = object
    var_2.register_customer(
        name=var_4, email=var_4, phone=var_5, password=var_6, confirm_password=var_6
    )
    var_9 = customers_.CustomerAccounts()
    var_10 = customers_.CustomerAccounts()
    var_10.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_10,
        new_phone=var_9,
    )
    var_20 = customers_.CustomerAccounts()
    var_22 = "NN7k?guA~G74Z"
    var_24 = object
    var_20.login_customer(email=var_22, password=var_24)


def test_120():
    var_17 = customers_.CustomerAccounts()
    var_19 = "NN7k?guA~G74Z"
    var_20 = "fruit and vegetablesbalanceCustomer name is required"
    var_21 = object
    var_17.register_customer(
        name=var_19,
        email=var_19,
        phone=var_20,
        password=var_21,
        confirm_password=var_21,
    )


def test_121():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = lambda *args, **kwargs: 377
    var_7.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_8)
    var_10 = customers_.CustomerAccounts()
    var_11 = customers_.CustomerAccounts()
    var_11.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_11,
        new_phone=var_10,
    )


def test_122():
    var_0 = customers_.CustomerAccounts()
    var_1 = "IMzMXvYv/A'"
    var_2 = list
    var_0.register_customer(
        name=var_1, email=var_1, phone=var_1, password=var_2, confirm_password=var_1
    )
    var_11 = customers_.CustomerAccounts()
    var_12 = lambda *args, **kwargs: 377
    var_11.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_12)


def test_123():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )


def test_124():
    var_5 = customers_.CustomerAccounts()
    var_7 = "NN7k?guA~G74Z"
    var_8 = "fruit and vegetablesbalanceCustomer name is required"
    var_9 = object
    var_5.register_customer(
        name=var_7, email=var_7, phone=var_8, password=var_9, confirm_password=var_9
    )
    var_5.login_customer(email=var_7, password=var_9)


def test_125():
    var_0 = customers_.CustomerAccounts()
    var_1 = "IMzMXvYv/A'"
    var_2 = list
    var_0.register_customer(
        name=var_1, email=var_1, phone=var_1, password=var_2, confirm_password=var_1
    )


def test_126():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = customers_.CustomerAccounts()
    var_8.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_8,
        new_phone=var_7,
    )
    var_15 = customers_.CustomerAccounts()
    var_17 = "NN7k?guA~G74Z"
    var_19 = object
    var_15.login_customer(email=var_17, password=var_19)


def test_127():
    var_0 = customers_.CustomerAccounts()
    var_1 = "IMzMXvYv/A'"
    var_2 = list
    var_0.register_customer(
        name=var_1, email=var_1, phone=var_1, password=var_2, confirm_password=var_1
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = lambda *args, **kwargs: 377
    var_4.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_5)
    var_7 = customers_.CustomerAccounts()
    var_8 = customers_.CustomerAccounts()
    var_8.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_8,
        new_phone=var_7,
    )


def test_128():
    var_7 = customers_.CustomerAccounts()
    var_9 = "NN7k?guA~G74Z"
    var_10 = "fruit and vegetablesbalanceCustomer name is required"
    var_11 = object
    var_7.register_customer(
        name=var_9, email=var_9, phone=var_10, password=var_11, confirm_password=var_11
    )
    var_7.login_customer(email=var_9, password=var_11)
    var_14 = customers_.CustomerAccounts()
    var_15 = customers_.CustomerAccounts()
    var_15.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_15,
        new_phone=var_14,
    )


def test_129():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_5 = customers_.CustomerAccounts()
    var_6 = customers_.CustomerAccounts()
    var_6.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_6,
        new_phone=var_5,
    )
    var_14 = customers_.CustomerAccounts()
    var_16 = "NN7k?guA~G74Z"
    var_17 = "fruit and vegetablesbalanceCustomer name is required"
    var_18 = object
    var_14.register_customer(
        name=var_16,
        email=var_16,
        phone=var_17,
        password=var_18,
        confirm_password=var_18,
    )


def test_130():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = customers_.CustomerAccounts()
    var_4.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_4,
        new_phone=var_3,
    )
    var_39 = customers_.CustomerAccounts()
    var_41 = "NN7k?guA~G74Z"
    var_42 = "fruit and vegetablesbalanceCustomer name is required"
    var_43 = object
    var_39.register_customer(
        name=var_41,
        email=var_41,
        phone=var_42,
        password=var_43,
        confirm_password=var_43,
    )


def test_131():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )


def test_132():
    var_0 = customers_.CustomerAccounts()
    var_1 = "IMzMXvYv/A'"
    var_2 = list
    var_0.register_customer(
        name=var_1, email=var_1, phone=var_1, password=var_2, confirm_password=var_1
    )
    var_5 = customers_.CustomerAccounts()
    var_6 = lambda *args, **kwargs: 377
    var_5.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_6)
    var_11 = customers_.CustomerAccounts()
    var_12 = customers_.CustomerAccounts()
    var_12.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_12,
        new_phone=var_11,
    )


def test_133():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_31 = customers_.CustomerAccounts()
    var_33 = "NN7k?guA~G74Z"
    var_34 = "fruit and vegetablesbalanceCustomer name is required"
    var_35 = object
    var_31.register_customer(
        name=var_33,
        email=var_33,
        phone=var_34,
        password=var_35,
        confirm_password=var_35,
    )
    var_31.login_customer(email=var_33, password=var_35)


def test_134():
    var_1 = customers_.CustomerAccounts()
    var_1.login_customer(email="r\\~AtH~fDo&1@t8u:", password=var_1)


def test_135():
    var_7 = customers_.CustomerAccounts()
    var_9 = "NN7k?guA~G74Z"
    var_10 = "fruit and vegetablesbalanceCustomer name is required"
    var_11 = object
    var_7.register_customer(
        name=var_9, email=var_9, phone=var_10, password=var_11, confirm_password=var_11
    )
    var_18 = customers_.CustomerAccounts()
    var_19 = customers_.CustomerAccounts()
    var_19.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_19,
        new_phone=var_18,
    )
    var_22 = customers_.CustomerAccounts()
    var_24 = "NN7k?guA~G74Z"
    var_26 = object
    var_22.login_customer(email=var_24, password=var_26)


def test_136():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = lambda *args, **kwargs: 377
    var_4.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_5)
    var_14 = customers_.CustomerAccounts()
    var_16 = "NN7k?guA~G74Z"
    var_17 = "fruit and vegetablesbalanceCustomer name is required"
    var_18 = object
    var_14.register_customer(
        name=var_16,
        email=var_16,
        phone=var_17,
        password=var_18,
        confirm_password=var_18,
    )


def test_137():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_8 = customers_.CustomerAccounts()
    var_9 = lambda *args, **kwargs: 377
    var_8.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_9)


def test_138():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = customers_.CustomerAccounts()
    var_8.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_8,
        new_phone=var_7,
    )
    var_1.login_customer(email="<3jQ\tUL\n[O<_5<J", password=var_4)


def test_139():
    var_0 = customers_.CustomerAccounts()
    var_1 = "IMzMXvYv/A'"
    var_2 = list
    var_0.register_customer(
        name=var_1, email=var_1, phone=var_1, password=var_2, confirm_password=var_1
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = lambda *args, **kwargs: 377
    var_4.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_5)
    var_7 = customers_.CustomerAccounts()
    var_8 = customers_.CustomerAccounts()
    var_8.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_8,
        new_phone=var_7,
    )


def test_140():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_1.login_customer(email=var_3, password=var_5)
    var_11 = customers_.CustomerAccounts()
    var_12 = customers_.CustomerAccounts()
    var_12.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_12,
        new_phone=var_11,
    )


def test_141():
    var_6 = customers_.CustomerAccounts()
    var_7 = lambda *args, **kwargs: 377
    var_6.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_7)
    var_9 = customers_.CustomerAccounts()
    var_10 = customers_.CustomerAccounts()
    var_10.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_10,
        new_phone=var_9,
    )
    var_14 = customers_.CustomerAccounts()
    var_16 = "NN7k?guA~G74Z"
    var_17 = "fruit and vegetablesbalanceCustomer name is required"
    var_18 = object
    var_14.register_customer(
        name=var_16,
        email=var_16,
        phone=var_17,
        password=var_18,
        confirm_password=var_18,
    )


def test_142():
    var_8 = customers_.CustomerAccounts()
    var_9 = lambda *args, **kwargs: 377
    var_8.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_9)
    var_11 = customers_.CustomerAccounts()
    var_12 = customers_.CustomerAccounts()
    var_12.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_12,
        new_phone=var_11,
    )
    var_23 = customers_.CustomerAccounts()
    var_25 = "NN7k?guA~G74Z"
    var_26 = "fruit and vegetablesbalanceCustomer name is required"
    var_27 = object
    var_23.register_customer(
        name=var_25,
        email=var_25,
        phone=var_26,
        password=var_27,
        confirm_password=var_27,
    )


def test_143():
    var_1 = customers_.CustomerAccounts()
    var_6 = customers_.CustomerAccounts()
    var_7 = customers_.CustomerAccounts()
    var_7.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_7,
        new_phone=var_6,
    )
    var_11 = customers_.CustomerAccounts()
    var_13 = "NN7k?guA~G74Z"
    var_14 = "fruit and vegetablesbalanceCustomer name is required"
    var_15 = object
    var_11.register_customer(
        name=var_13,
        email=var_13,
        phone=var_14,
        password=var_15,
        confirm_password=var_15,
    )
    var_11.login_customer(email=var_13, password=var_15)
    var_1.login_customer(email=var_14, password=set())


def test_144():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )


def test_145():
    customers_.CustomerAccounts()


def test_146():
    var_5 = customers_.CustomerAccounts()
    var_6 = customers_.CustomerAccounts()
    var_5.login_customer(email=b"\x01L!\xd9\xe6k[\x1b", password=var_6)


def test_147():
    var_0 = customers_.CustomerAccounts()
    var_1 = "IMzMXvYv/A'"
    var_2 = list
    var_0.register_customer(
        name=var_1, email=var_1, phone=var_1, password=var_2, confirm_password=var_1
    )


def test_148():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_0.update_customer(
        email="Zaga",
        current_password=var_0,
        new_name=var_1,
        new_email=[],
        new_phone=b"\xed\xabH\xf9\xd5\x836'bg\xbc\xab\x9d",
    )


def test_149():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = lambda *args, **kwargs: 377
    var_4.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_5)
    var_16 = customers_.CustomerAccounts()
    var_18 = "NN7k?guA~G74Z"
    var_19 = "fruit and vegetablesbalanceCustomer name is required"
    var_20 = object
    var_16.register_customer(
        name=var_18,
        email=var_18,
        phone=var_19,
        password=var_20,
        confirm_password=var_20,
    )


def test_150():
    var_2 = customers_.CustomerAccounts()
    var_4 = "NN7k?guA~G74Z"
    var_5 = "fruit and vegetablesbalanceCustomer name is required"
    var_6 = object
    var_2.register_customer(
        name=var_4, email=var_4, phone=var_5, password=var_6, confirm_password=var_6
    )
    var_9 = customers_.CustomerAccounts()
    var_10 = lambda *args, **kwargs: 377
    var_9.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_10)
    var_15 = customers_.CustomerAccounts()
    var_16 = customers_.CustomerAccounts()
    var_16.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_16,
        new_phone=var_15,
    )


def test_151():
    var_0 = customers_.CustomerAccounts()
    var_2 = customers_.CustomerAccounts()
    var_4 = "NN7k?guA~G74Z"
    var_5 = "fruit and vegetablesbalanceCustomer name is required"
    var_6 = object
    var_2.register_customer(
        name=var_4, email=var_4, phone=var_5, password=var_6, confirm_password=var_6
    )
    var_11 = customers_.CustomerAccounts()
    var_12 = customers_.CustomerAccounts()
    var_12.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_12,
        new_phone=var_11,
    )
    var_0.login_customer(email="Barcode already registered", password=[-3111.0])


def test_152():
    var_2 = customers_.CustomerAccounts()
    var_4 = "NN7k?guA~G74Z"
    var_5 = "fruit and vegetablesbalanceCustomer name is required"
    var_6 = object
    var_2.register_customer(
        name=var_4, email=var_4, phone=var_5, password=var_6, confirm_password=var_6
    )


def test_153():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_6 = customers_.CustomerAccounts()
    var_8 = "NN7k?guA~G74Z"
    var_9 = "fruit and vegetablesbalanceCustomer name is required"
    var_10 = object
    var_6.register_customer(
        name=var_8, email=var_8, phone=var_9, password=var_10, confirm_password=var_10
    )
    var_16 = customers_.CustomerAccounts()
    var_17 = customers_.CustomerAccounts()
    var_17.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_17,
        new_phone=var_16,
    )


def test_154():
    var_1 = customers_.CustomerAccounts()
    var_2 = "IMzMXvYv/A'"
    var_3 = list
    var_1.register_customer(
        name=var_2, email=var_2, phone=var_2, password=var_3, confirm_password=var_2
    )
    var_5 = customers_.CustomerAccounts()
    var_6 = customers_.CustomerAccounts()
    var_6.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_6,
        new_phone=var_5,
    )
    var_18 = customers_.CustomerAccounts()
    var_20 = "NN7k?guA~G74Z"
    var_22 = object
    var_18.login_customer(email=var_20, password=var_22)


def test_155():
    var_4 = customers_.CustomerAccounts()
    var_5 = lambda *args, **kwargs: 377
    var_4.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_5)
    var_8 = customers_.CustomerAccounts()
    var_10 = "NN7k?guA~G74Z"
    var_11 = "fruit and vegetablesbalanceCustomer name is required"
    var_12 = object
    var_8.register_customer(
        name=var_10,
        email=var_10,
        phone=var_11,
        password=var_12,
        confirm_password=var_12,
    )


def test_156():
    var_0 = customers_.CustomerAccounts()
    var_1 = "IMzMXvYv/A'"
    var_2 = list
    var_0.register_customer(
        name=var_1, email=var_1, phone=var_1, password=var_2, confirm_password=var_1
    )
    var_6 = customers_.CustomerAccounts()
    var_8 = "NN7k?guA~G74Z"
    var_10 = object
    var_6.login_customer(email=var_8, password=var_10)


def test_157():
    var_0 = customers_.CustomerAccounts()
    var_1 = "IMzMXvYv/A'"
    var_2 = list
    var_0.register_customer(
        name=var_1, email=var_1, phone=var_1, password=var_2, confirm_password=var_1
    )


def test_158():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)


def test_159():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_5 = customers_.CustomerAccounts()
    var_6 = lambda *args, **kwargs: 377
    var_5.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_6)


def test_160():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_1.login_customer(email=var_3, password=var_5)


def test_161():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_0.update_customer(
        email="Zaga",
        current_password=var_0,
        new_name=var_1,
        new_email=[],
        new_phone=b"\xed\xabH\xf9\xd5\x836'bg\xbc\xab\x9d",
    )
    var_23 = customers_.CustomerAccounts()
    var_25 = "NN7k?guA~G74Z"
    var_26 = "fruit and vegetablesbalanceCustomer name is required"
    var_27 = object
    var_23.register_customer(
        name=var_25,
        email=var_25,
        phone=var_26,
        password=var_27,
        confirm_password=var_27,
    )


def test_162():
    var_4 = customers_.CustomerAccounts()
    var_6 = "NN7k?guA~G74Z"
    var_7 = "fruit and vegetablesbalanceCustomer name is required"
    var_8 = object
    var_4.register_customer(
        name=var_6, email=var_6, phone=var_7, password=var_8, confirm_password=var_8
    )
    var_10 = customers_.CustomerAccounts()
    var_11 = customers_.CustomerAccounts()
    var_11.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_11,
        new_phone=var_10,
    )


def test_163():
    var_8 = customers_.CustomerAccounts()
    var_8.login_customer(email="r\\~AtH~fDo&1@t8u:", password=var_8)
    var_16 = customers_.CustomerAccounts()
    var_18 = "NN7k?guA~G74Z"
    var_19 = "fruit and vegetablesbalanceCustomer name is required"
    var_20 = object
    var_16.register_customer(
        name=var_18,
        email=var_18,
        phone=var_19,
        password=var_20,
        confirm_password=var_20,
    )


def test_164():
    var_0 = customers_.CustomerAccounts()
    var_1 = "IMzMXvYv/A'"
    var_2 = list
    var_0.register_customer(
        name=var_1, email=var_1, phone=var_1, password=var_2, confirm_password=var_1
    )
    var_12 = customers_.CustomerAccounts()
    var_13 = customers_.CustomerAccounts()
    var_13.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_13,
        new_phone=var_12,
    )
    var_25 = customers_.CustomerAccounts()
    var_26 = lambda *args, **kwargs: 377
    var_25.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_26)


def test_165():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = customers_.CustomerAccounts()
    var_4.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_4,
        new_phone=var_3,
    )


def test_166():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )


def test_167():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_18 = customers_.CustomerAccounts()
    var_20 = "NN7k?guA~G74Z"
    var_22 = object
    var_18.login_customer(email=var_20, password=var_22)


def test_168():
    var_11 = customers_.CustomerAccounts()
    var_12 = customers_.CustomerAccounts()
    var_12.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_12,
        new_phone=var_11,
    )


def test_169():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = customers_.CustomerAccounts()
    var_4.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_4,
        new_phone=var_3,
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = "IMzMXvYv/A'"
    var_9 = list
    var_7.register_customer(
        name=var_8, email=var_8, phone=var_8, password=var_9, confirm_password=var_8
    )


def test_170():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = customers_.CustomerAccounts()
    var_4.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_4,
        new_phone=var_3,
    )
    var_15 = customers_.CustomerAccounts()
    var_17 = "NN7k?guA~G74Z"
    var_18 = "fruit and vegetablesbalanceCustomer name is required"
    var_19 = object
    var_15.register_customer(
        name=var_17,
        email=var_17,
        phone=var_18,
        password=var_19,
        confirm_password=var_19,
    )


def test_171():
    var_9 = customers_.CustomerAccounts()
    var_10 = customers_.CustomerAccounts()
    var_10.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_10,
        new_phone=var_9,
    )
    var_19 = customers_.CustomerAccounts()
    var_20 = lambda *args, **kwargs: 377
    var_19.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_20)


def test_172():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_4 = customers_.CustomerAccounts()
    var_5 = "IMzMXvYv/A'"
    var_6 = list
    var_4.register_customer(
        name=var_5, email=var_5, phone=var_5, password=var_6, confirm_password=var_5
    )
    var_44 = customers_.CustomerAccounts()
    var_45 = customers_.CustomerAccounts()
    var_45.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_45,
        new_phone=var_44,
    )


def test_173():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_8 = customers_.CustomerAccounts()
    var_9 = customers_.CustomerAccounts()
    var_9.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_9,
        new_phone=var_8,
    )


def test_174():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = lambda *args, **kwargs: 377
    var_7.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_8)


def test_175():
    var_9 = customers_.CustomerAccounts()
    var_10 = "IMzMXvYv/A'"
    var_11 = list
    var_9.register_customer(
        name=var_10,
        email=var_10,
        phone=var_10,
        password=var_11,
        confirm_password=var_10,
    )
    var_33 = customers_.CustomerAccounts()
    var_34 = customers_.CustomerAccounts()
    var_34.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_34,
        new_phone=var_33,
    )
    var_45 = customers_.CustomerAccounts()
    var_46 = lambda *args, **kwargs: 377
    var_45.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_46)


def test_176():
    var_0 = customers_.CustomerAccounts()
    var_1 = "IMzMXvYv/A'"
    var_2 = list
    var_0.register_customer(
        name=var_1, email=var_1, phone=var_1, password=var_2, confirm_password=var_1
    )
    var_23 = customers_.CustomerAccounts()
    var_24 = customers_.CustomerAccounts()
    var_24.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_24,
        new_phone=var_23,
    )


def test_177():
    var_0 = customers_.CustomerAccounts()
    var_1 = "IMzMXvYv/A'"
    var_2 = list
    var_0.register_customer(
        name=var_1, email=var_1, phone=var_1, password=var_2, confirm_password=var_1
    )
    var_14 = customers_.CustomerAccounts()
    var_15 = customers_.CustomerAccounts()
    var_15.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_15,
        new_phone=var_14,
    )
    var_27 = customers_.CustomerAccounts()
    var_29 = "NN7k?guA~G74Z"
    var_31 = object
    var_27.login_customer(email=var_29, password=var_31)


def test_178():
    var_0 = customers_.CustomerAccounts()
    var_1 = "!T~c7#Uz/\\4~ZsGsKpP"
    var_0.register_customer(
        name=var_1, email=var_1, phone=var_1, password=None, confirm_password=var_1
    )


def test_179():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_8 = customers_.CustomerAccounts()
    var_8.login_customer(email="r\\~AtH~fDo&1@t8u:", password=var_8)
    var_15 = customers_.CustomerAccounts()
    var_16 = customers_.CustomerAccounts()
    var_16.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_16,
        new_phone=var_15,
    )


def test_180():
    var_0 = customers_.CustomerAccounts()
    var_1 = "!T~c7#Uz/\\4~ZsGsKpP"
    var_0.register_customer(
        name=var_1, email=var_1, phone=var_1, password=None, confirm_password=var_1
    )
    var_9 = customers_.CustomerAccounts()
    var_11 = "NN7k?guA~G74Z"
    var_13 = object
    var_9.login_customer(email=var_11, password=var_13)
    var_27 = customers_.CustomerAccounts()
    var_28 = customers_.CustomerAccounts()
    var_28.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_28,
        new_phone=var_27,
    )


def test_181():
    var_15 = customers_.CustomerAccounts()
    var_16 = customers_.CustomerAccounts()
    var_16.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_16,
        new_phone=var_15,
    )
    var_18 = customers_.CustomerAccounts()
    var_19 = lambda *args, **kwargs: 377
    var_18.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_19)


def test_182():
    var_1 = customers_.CustomerAccounts()
    var_2 = customers_.CustomerAccounts()
    var_2.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_2,
        new_phone=var_1,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = lambda *args, **kwargs: 377
    var_4.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_5)


def test_183():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_1.login_customer(email=var_3, password=var_5)
    var_16 = customers_.CustomerAccounts()
    var_17 = lambda *args, **kwargs: 377
    var_16.update_customer(
        email="Zaga",
        current_password=var_16,
        new_name=var_17,
        new_email=[],
        new_phone=b"\xed\xabH\xf9\xd5\x836'bg\xbc\xab\x9d",
    )


def test_184():
    var_0 = customers_.CustomerAccounts()
    var_1 = "IMzMXvYv/A'"
    var_2 = list
    var_0.register_customer(
        name=var_1, email=var_1, phone=var_1, password=var_2, confirm_password=var_1
    )
    var_5 = customers_.CustomerAccounts()
    var_6 = lambda *args, **kwargs: 377
    var_5.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_6)


def test_185():
    customers_.CustomerAccounts()


def test_186():
    customers_.CustomerAccounts()


def test_187():
    customers_.CustomerAccounts()


def test_188():
    customers_.CustomerAccounts()


def test_189():
    customers_.CustomerAccounts()


def test_190():
    customers_.CustomerAccounts()


def test_191():
    customers_.CustomerAccounts()


def test_192():
    customers_.CustomerAccounts()


def test_193():
    customers_.CustomerAccounts()


def test_194():
    customers_.CustomerAccounts()


def test_195():
    customers_.CustomerAccounts()


def test_196():
    var_2 = customers_.CustomerAccounts()
    var_4 = "NN7k?guA~G74Z"
    var_5 = "fruit and vegetablesbalanceCustomer name is required"
    var_6 = object
    var_2.register_customer(
        name=var_4, email=var_4, phone=var_5, password=var_6, confirm_password=var_6
    )


def test_197():
    customers_.CustomerAccounts()


def test_198():
    var_4 = customers_.CustomerAccounts()
    var_6 = "NN7k?guA~G74Z"
    var_7 = "fruit and vegetablesbalanceCustomer name is required"
    var_8 = object
    var_4.register_customer(
        name=var_6, email=var_6, phone=var_7, password=var_8, confirm_password=var_8
    )


def test_199():
    customers_.CustomerAccounts()


def test_200():
    var_1 = customers_.CustomerAccounts()
    var_2 = customers_.CustomerAccounts()
    var_4 = "NN7k?guA~G74Z"
    var_5 = "fruit and vegetablesbalanceCustomer name is required"
    var_6 = object
    var_2.register_customer(
        name=var_4, email=var_4, phone=var_5, password=var_6, confirm_password=var_6
    )
    var_1.login_customer(email=var_5, password="W!w{YrHy556kI0B@0h")


def test_201():
    var_2 = customers_.CustomerAccounts()
    var_4 = "NN7k?guA~G74Z"
    var_5 = "fruit and vegetablesbalanceCustomer name is required"
    var_6 = object
    var_2.register_customer(
        name=var_4, email=var_4, phone=var_5, password=var_6, confirm_password=var_6
    )


def test_202():
    var_4 = customers_.CustomerAccounts()
    var_6 = "NN7k?guA~G74Z"
    var_7 = "fruit and vegetablesbalanceCustomer name is required"
    var_8 = object
    var_4.register_customer(
        name=var_6, email=var_6, phone=var_7, password=var_8, confirm_password=var_8
    )


def test_203():
    var_4 = customers_.CustomerAccounts()
    var_6 = "NN7k?guA~G74Z"
    var_7 = "fruit and vegetablesbalanceCustomer name is required"
    var_8 = object
    var_4.register_customer(
        name=var_6, email=var_6, phone=var_7, password=var_8, confirm_password=var_8
    )


def test_204():
    var_2 = customers_.CustomerAccounts()
    var_4 = "NN7k?guA~G74Z"
    var_5 = "fruit and vegetablesbalanceCustomer name is required"
    var_6 = object
    var_2.register_customer(
        name=var_4, email=var_4, phone=var_5, password=var_6, confirm_password=var_6
    )


def test_205():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )


def test_206():
    customers_.CustomerAccounts()


def test_207():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )


def test_208():
    customers_.CustomerAccounts()


def test_209():
    var_11 = customers_.CustomerAccounts()
    var_13 = "NN7k?guA~G74Z"
    var_14 = "fruit and vegetablesbalanceCustomer name is required"
    var_15 = object
    var_11.register_customer(
        name=var_13,
        email=var_13,
        phone=var_14,
        password=var_15,
        confirm_password=var_15,
    )


def test_210():
    customers_.CustomerAccounts()


def test_211():
    var_4 = customers_.CustomerAccounts()
    var_6 = "NN7k?guA~G74Z"
    var_7 = "fruit and vegetablesbalanceCustomer name is required"
    var_8 = object
    var_4.register_customer(
        name=var_6, email=var_6, phone=var_7, password=var_8, confirm_password=var_8
    )


def test_212():
    var_12 = customers_.CustomerAccounts()
    var_14 = "NN7k?guA~G74Z"
    var_15 = "fruit and vegetablesbalanceCustomer name is required"
    var_16 = object
    var_12.register_customer(
        name=var_14,
        email=var_14,
        phone=var_15,
        password=var_16,
        confirm_password=var_16,
    )
    var_18 = customers_.CustomerAccounts()
    var_19 = customers_.CustomerAccounts()
    var_19.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_19,
        new_phone=var_18,
    )


def test_213():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_5 = customers_.CustomerAccounts()
    var_7 = "NN7k?guA~G74Z"
    var_8 = "fruit and vegetablesbalanceCustomer name is required"
    var_9 = object
    var_5.register_customer(
        name=var_7, email=var_7, phone=var_8, password=var_9, confirm_password=var_9
    )


def test_214():
    customers_.CustomerAccounts()


def test_215():
    customers_.CustomerAccounts()


def test_216():
    customers_.CustomerAccounts()


def test_217():
    customers_.CustomerAccounts()


def test_218():
    customers_.CustomerAccounts()


def test_219():
    customers_.CustomerAccounts()


def test_220():
    customers_.CustomerAccounts()


def test_221():
    var_7 = customers_.CustomerAccounts()
    var_8 = customers_.CustomerAccounts()
    var_8.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_8,
        new_phone=var_7,
    )
    var_22 = customers_.CustomerAccounts()
    var_24 = "NN7k?guA~G74Z"
    var_25 = "fruit and vegetablesbalanceCustomer name is required"
    var_26 = object
    var_22.register_customer(
        name=var_24,
        email=var_24,
        phone=var_25,
        password=var_26,
        confirm_password=var_26,
    )


def test_222():
    customers_.CustomerAccounts()


def test_223():
    var_2 = customers_.CustomerAccounts()
    var_3 = customers_.CustomerAccounts()
    var_3.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_3,
        new_phone=var_2,
    )


def test_224():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )


def test_225():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )


def test_226():
    var_3 = customers_.CustomerAccounts()
    var_4 = customers_.CustomerAccounts()
    var_4.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_4,
        new_phone=var_3,
    )


def test_227():
    var_3 = customers_.CustomerAccounts()
    var_4 = customers_.CustomerAccounts()
    var_4.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_4,
        new_phone=var_3,
    )
    var_6 = customers_.CustomerAccounts()
    var_7 = lambda *args, **kwargs: 377
    var_6.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_7)
    var_10 = customers_.CustomerAccounts()
    var_12 = "NN7k?guA~G74Z"
    var_13 = "fruit and vegetablesbalanceCustomer name is required"
    var_14 = object
    var_10.register_customer(
        name=var_12,
        email=var_12,
        phone=var_13,
        password=var_14,
        confirm_password=var_14,
    )


def test_228():
    customers_.CustomerAccounts()


def test_229():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_14 = customers_.CustomerAccounts()
    var_15 = customers_.CustomerAccounts()
    var_15.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_15,
        new_phone=var_14,
    )


def test_230():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )


def test_231():
    var_6 = customers_.CustomerAccounts()
    var_7 = customers_.CustomerAccounts()
    var_7.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_7,
        new_phone=var_6,
    )
    var_9 = customers_.CustomerAccounts()
    var_10 = lambda *args, **kwargs: 377
    var_9.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_10)
    var_13 = customers_.CustomerAccounts()
    var_15 = "NN7k?guA~G74Z"
    var_16 = "fruit and vegetablesbalanceCustomer name is required"
    var_17 = object
    var_13.register_customer(
        name=var_15,
        email=var_15,
        phone=var_16,
        password=var_17,
        confirm_password=var_17,
    )


def test_232():
    var_2 = customers_.CustomerAccounts()
    var_3 = customers_.CustomerAccounts()
    var_3.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_3,
        new_phone=var_2,
    )
    var_13 = customers_.CustomerAccounts()
    var_15 = "NN7k?guA~G74Z"
    var_16 = "fruit and vegetablesbalanceCustomer name is required"
    var_17 = object
    var_13.register_customer(
        name=var_15,
        email=var_15,
        phone=var_16,
        password=var_17,
        confirm_password=var_17,
    )
    var_30 = customers_.CustomerAccounts()
    var_31 = lambda *args, **kwargs: 377
    var_30.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_31)


def test_233():
    var_7 = customers_.CustomerAccounts()
    var_8 = lambda *args, **kwargs: 377
    var_7.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_8)
    var_10 = customers_.CustomerAccounts()
    var_11 = customers_.CustomerAccounts()
    var_11.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_11,
        new_phone=var_10,
    )


def test_234():
    customers_.CustomerAccounts()


def test_235():
    var_15 = customers_.CustomerAccounts()
    var_16 = customers_.CustomerAccounts()
    var_16.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_16,
        new_phone=var_15,
    )
    var_23 = customers_.CustomerAccounts()
    var_25 = "NN7k?guA~G74Z"
    var_26 = "fruit and vegetablesbalanceCustomer name is required"
    var_27 = object
    var_23.register_customer(
        name=var_25,
        email=var_25,
        phone=var_26,
        password=var_27,
        confirm_password=var_27,
    )


def test_236():
    var_1 = customers_.CustomerAccounts()
    var_2 = lambda *args, **kwargs: 377
    var_1.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_2)
    var_4 = customers_.CustomerAccounts()
    var_5 = customers_.CustomerAccounts()
    var_5.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_5,
        new_phone=var_4,
    )


def test_237():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = customers_.CustomerAccounts()
    var_4.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_4,
        new_phone=var_3,
    )


def test_238():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: 377
    var_3.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_4)


def test_239():
    var_2 = customers_.CustomerAccounts()
    var_3 = lambda *args, **kwargs: 377
    var_2.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_3)
    var_8 = customers_.CustomerAccounts()
    var_9 = customers_.CustomerAccounts()
    var_9.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_9,
        new_phone=var_8,
    )


def test_240():
    var_10 = customers_.CustomerAccounts()
    var_11 = lambda *args, **kwargs: 377
    var_10.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_11)
    var_13 = customers_.CustomerAccounts()
    var_14 = customers_.CustomerAccounts()
    var_14.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_14,
        new_phone=var_13,
    )
    var_18 = customers_.CustomerAccounts()
    var_20 = "NN7k?guA~G74Z"
    var_21 = "fruit and vegetablesbalanceCustomer name is required"
    var_22 = object
    var_18.register_customer(
        name=var_20,
        email=var_20,
        phone=var_21,
        password=var_22,
        confirm_password=var_22,
    )


def test_241():
    var_4 = customers_.CustomerAccounts()
    var_5 = lambda *args, **kwargs: 377
    var_4.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_5)
    var_7 = customers_.CustomerAccounts()
    var_8 = customers_.CustomerAccounts()
    var_8.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_8,
        new_phone=var_7,
    )


def test_242():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_6 = customers_.CustomerAccounts()
    var_7 = customers_.CustomerAccounts()
    var_7.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_7,
        new_phone=var_6,
    )
    var_11 = customers_.CustomerAccounts()
    var_13 = "NN7k?guA~G74Z"
    var_14 = "fruit and vegetablesbalanceCustomer name is required"
    var_15 = object
    var_11.register_customer(
        name=var_13,
        email=var_13,
        phone=var_14,
        password=var_15,
        confirm_password=var_15,
    )


def test_243():
    var_7 = customers_.CustomerAccounts()
    var_8 = lambda *args, **kwargs: 377
    var_7.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_8)
    var_10 = customers_.CustomerAccounts()
    var_11 = customers_.CustomerAccounts()
    var_11.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_11,
        new_phone=var_10,
    )


def test_244():
    var_2 = customers_.CustomerAccounts()
    var_3 = lambda *args, **kwargs: 377
    var_2.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_3)
    var_5 = customers_.CustomerAccounts()
    var_6 = customers_.CustomerAccounts()
    var_6.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_6,
        new_phone=var_5,
    )
    var_23 = customers_.CustomerAccounts()
    var_25 = "NN7k?guA~G74Z"
    var_26 = "fruit and vegetablesbalanceCustomer name is required"
    var_27 = object
    var_23.register_customer(
        name=var_25,
        email=var_25,
        phone=var_26,
        password=var_27,
        confirm_password=var_27,
    )


def test_245():
    var_6 = customers_.CustomerAccounts()
    var_7 = lambda *args, **kwargs: 377
    var_6.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_7)
    var_9 = customers_.CustomerAccounts()
    var_10 = customers_.CustomerAccounts()
    var_10.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_10,
        new_phone=var_9,
    )
    var_38 = customers_.CustomerAccounts()
    var_40 = "NN7k?guA~G74Z"
    var_41 = "fruit and vegetablesbalanceCustomer name is required"
    var_42 = object
    var_38.register_customer(
        name=var_40,
        email=var_40,
        phone=var_41,
        password=var_42,
        confirm_password=var_42,
    )


def test_246():
    var_3 = customers_.CustomerAccounts()
    var_4 = customers_.CustomerAccounts()
    var_4.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_4,
        new_phone=var_3,
    )
    var_12 = customers_.CustomerAccounts()
    var_13 = lambda *args, **kwargs: 377
    var_12.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_13)


def test_247():
    customers_.CustomerAccounts()


def test_248():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_15 = customers_.CustomerAccounts()
    var_16 = customers_.CustomerAccounts()
    var_16.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_16,
        new_phone=var_15,
    )
    var_18 = customers_.CustomerAccounts()
    var_19 = lambda *args, **kwargs: 377
    var_18.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_19)


def test_249():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_4 = customers_.CustomerAccounts()
    var_6 = "NN7k?guA~G74Z"
    var_7 = "fruit and vegetablesbalanceCustomer name is required"
    var_8 = object
    var_4.register_customer(
        name=var_6, email=var_6, phone=var_7, password=var_8, confirm_password=var_8
    )
    var_10 = customers_.CustomerAccounts()
    var_11 = lambda *args, **kwargs: 377
    var_10.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_11)


def test_250():
    var_12 = customers_.CustomerAccounts()
    var_14 = "NN7k?guA~G74Z"
    var_15 = "fruit and vegetablesbalanceCustomer name is required"
    var_16 = object
    var_12.register_customer(
        name=var_14,
        email=var_14,
        phone=var_15,
        password=var_16,
        confirm_password=var_16,
    )


def test_251():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_14 = customers_.CustomerAccounts()
    var_16 = "NN7k?guA~G74Z"
    var_17 = "fruit and vegetablesbalanceCustomer name is required"
    var_18 = object
    var_14.register_customer(
        name=var_16,
        email=var_16,
        phone=var_17,
        password=var_18,
        confirm_password=var_18,
    )
    var_28 = customers_.CustomerAccounts()
    var_29 = customers_.CustomerAccounts()
    var_29.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_29,
        new_phone=var_28,
    )


def test_252():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_20 = customers_.CustomerAccounts()
    var_22 = "NN7k?guA~G74Z"
    var_24 = object
    var_20.login_customer(email=var_22, password=var_24)


def test_253():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_9 = customers_.CustomerAccounts()
    var_10 = lambda *args, **kwargs: 377
    var_9.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_10)
    var_34 = customers_.CustomerAccounts()
    var_35 = customers_.CustomerAccounts()
    var_35.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_35,
        new_phone=var_34,
    )


def test_254():
    customers_.CustomerAccounts()


def test_255():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_4 = customers_.CustomerAccounts()
    var_6 = "NN7k?guA~G74Z"
    var_7 = "fruit and vegetablesbalanceCustomer name is required"
    var_8 = object
    var_4.register_customer(
        name=var_6, email=var_6, phone=var_7, password=var_8, confirm_password=var_8
    )
    var_14 = customers_.CustomerAccounts()
    var_15 = customers_.CustomerAccounts()
    var_15.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_15,
        new_phone=var_14,
    )


def test_256():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = lambda *args, **kwargs: 377
    var_7.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_8)
    var_10 = customers_.CustomerAccounts()
    var_11 = customers_.CustomerAccounts()
    var_11.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_11,
        new_phone=var_10,
    )


def test_257():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = customers_.CustomerAccounts()
    var_4.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_4,
        new_phone=var_3,
    )
    var_15 = customers_.CustomerAccounts()
    var_17 = "NN7k?guA~G74Z"
    var_18 = "fruit and vegetablesbalanceCustomer name is required"
    var_19 = object
    var_15.register_customer(
        name=var_17,
        email=var_17,
        phone=var_18,
        password=var_19,
        confirm_password=var_19,
    )


def test_258():
    var_1 = customers_.CustomerAccounts()
    var_2 = customers_.CustomerAccounts()
    var_2.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_2,
        new_phone=var_1,
    )
    var_5 = customers_.CustomerAccounts()
    var_7 = "NN7k?guA~G74Z"
    var_8 = "fruit and vegetablesbalanceCustomer name is required"
    var_9 = object
    var_5.register_customer(
        name=var_7, email=var_7, phone=var_8, password=var_9, confirm_password=var_9
    )
    var_11 = customers_.CustomerAccounts()
    var_12 = lambda *args, **kwargs: 377
    var_11.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_12)


def test_259():
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: 377
    var_3.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_4)
    var_6 = customers_.CustomerAccounts()
    var_7 = customers_.CustomerAccounts()
    var_7.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_7,
        new_phone=var_6,
    )


def test_260():
    var_7 = customers_.CustomerAccounts()
    var_8 = customers_.CustomerAccounts()
    var_8.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_8,
        new_phone=var_7,
    )
    var_11 = customers_.CustomerAccounts()
    var_13 = "NN7k?guA~G74Z"
    var_14 = "fruit and vegetablesbalanceCustomer name is required"
    var_15 = object
    var_11.register_customer(
        name=var_13,
        email=var_13,
        phone=var_14,
        password=var_15,
        confirm_password=var_15,
    )


def test_261():
    customers_.CustomerAccounts()


def test_262():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_8 = customers_.CustomerAccounts()
    var_10 = "NN7k?guA~G74Z"
    var_11 = "fruit and vegetablesbalanceCustomer name is required"
    var_12 = object
    var_8.register_customer(
        name=var_10,
        email=var_10,
        phone=var_11,
        password=var_12,
        confirm_password=var_12,
    )
    var_14 = customers_.CustomerAccounts()
    var_15 = lambda *args, **kwargs: 377
    var_14.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_15)


def test_263():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_1.login_customer(email=var_3, password=var_5)
    var_18 = customers_.CustomerAccounts()
    var_19 = customers_.CustomerAccounts()
    var_19.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_19,
        new_phone=var_18,
    )


def test_264():
    var_4 = customers_.CustomerAccounts()
    var_6 = "NN7k?guA~G74Z"
    var_7 = "fruit and vegetablesbalanceCustomer name is required"
    var_8 = object
    var_4.register_customer(
        name=var_6, email=var_6, phone=var_7, password=var_8, confirm_password=var_8
    )
    var_4.login_customer(email=var_6, password=var_8)
    var_14 = customers_.CustomerAccounts()
    var_15 = customers_.CustomerAccounts()
    var_15.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_15,
        new_phone=var_14,
    )


def test_265():
    customers_.CustomerAccounts()


def test_266():
    var_6 = customers_.CustomerAccounts()
    var_7 = lambda *args, **kwargs: 377
    var_6.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_7)
    var_9 = customers_.CustomerAccounts()
    var_10 = customers_.CustomerAccounts()
    var_10.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_10,
        new_phone=var_9,
    )
    var_24 = customers_.CustomerAccounts()
    var_26 = "NN7k?guA~G74Z"
    var_27 = "fruit and vegetablesbalanceCustomer name is required"
    var_28 = object
    var_24.register_customer(
        name=var_26,
        email=var_26,
        phone=var_27,
        password=var_28,
        confirm_password=var_28,
    )


def test_267():
    var_6 = customers_.CustomerAccounts()
    var_7 = customers_.CustomerAccounts()
    var_7.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_7,
        new_phone=var_6,
    )
    var_9 = customers_.CustomerAccounts()
    var_10 = lambda *args, **kwargs: 377
    var_9.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_10)


def test_268():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = customers_.CustomerAccounts()
    var_4.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_4,
        new_phone=var_3,
    )


def test_269():
    customers_.CustomerAccounts()


def test_270():
    var_6 = customers_.CustomerAccounts()
    var_7 = customers_.CustomerAccounts()
    var_7.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_7,
        new_phone=var_6,
    )
    var_14 = customers_.CustomerAccounts()
    var_16 = "NN7k?guA~G74Z"
    var_17 = "fruit and vegetablesbalanceCustomer name is required"
    var_18 = object
    var_14.register_customer(
        name=var_16,
        email=var_16,
        phone=var_17,
        password=var_18,
        confirm_password=var_18,
    )
    var_14.login_customer(email=var_16, password=var_18)


def test_271():
    customers_.CustomerAccounts()


def test_272():
    var_2 = customers_.CustomerAccounts()
    var_3 = lambda *args, **kwargs: 377
    var_2.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_3)
    var_5 = customers_.CustomerAccounts()
    var_6 = customers_.CustomerAccounts()
    var_6.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_6,
        new_phone=var_5,
    )


def test_273():
    customers_.CustomerAccounts()


def test_274():
    var_1 = customers_.CustomerAccounts()
    var_2 = customers_.CustomerAccounts()
    var_2.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_2,
        new_phone=var_1,
    )
    var_5 = customers_.CustomerAccounts()
    var_7 = "NN7k?guA~G74Z"
    var_8 = "fruit and vegetablesbalanceCustomer name is required"
    var_9 = object
    var_5.register_customer(
        name=var_7, email=var_7, phone=var_8, password=var_9, confirm_password=var_9
    )
    var_11 = customers_.CustomerAccounts()
    var_12 = lambda *args, **kwargs: 377
    var_11.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_12)


def test_275():
    var_4 = customers_.CustomerAccounts()
    var_6 = "NN7k?guA~G74Z"
    var_7 = "fruit and vegetablesbalanceCustomer name is required"
    var_8 = object
    var_4.register_customer(
        name=var_6, email=var_6, phone=var_7, password=var_8, confirm_password=var_8
    )
    var_16 = customers_.CustomerAccounts()
    var_17 = lambda *args, **kwargs: 377
    var_16.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_17)


def test_276():
    customers_.CustomerAccounts()


def test_277():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = customers_.CustomerAccounts()
    var_4.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_4,
        new_phone=var_3,
    )
    var_20 = customers_.CustomerAccounts()
    var_22 = "NN7k?guA~G74Z"
    var_23 = "fruit and vegetablesbalanceCustomer name is required"
    var_24 = object
    var_20.register_customer(
        name=var_22,
        email=var_22,
        phone=var_23,
        password=var_24,
        confirm_password=var_24,
    )


def test_278():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)


def test_279():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = customers_.CustomerAccounts()
    var_4.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_4,
        new_phone=var_3,
    )


def test_280():
    var_5 = customers_.CustomerAccounts()
    var_6 = lambda *args, **kwargs: 377
    var_5.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_6)
    var_8 = customers_.CustomerAccounts()
    var_9 = customers_.CustomerAccounts()
    var_9.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_9,
        new_phone=var_8,
    )
    var_17 = customers_.CustomerAccounts()
    var_19 = "NN7k?guA~G74Z"
    var_20 = "fruit and vegetablesbalanceCustomer name is required"
    var_21 = object
    var_17.register_customer(
        name=var_19,
        email=var_19,
        phone=var_20,
        password=var_21,
        confirm_password=var_21,
    )


def test_281():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_1.login_customer(email=var_3, password=var_5)
    var_14 = customers_.CustomerAccounts()
    var_15 = customers_.CustomerAccounts()
    var_15.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_15,
        new_phone=var_14,
    )


def test_282():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_1.login_customer(email=var_3, password=var_5)


def test_283():
    var_1 = customers_.CustomerAccounts()
    var_2 = customers_.CustomerAccounts()
    var_2.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_2,
        new_phone=var_1,
    )
    var_11 = customers_.CustomerAccounts()
    var_13 = "NN7k?guA~G74Z"
    var_14 = "fruit and vegetablesbalanceCustomer name is required"
    var_15 = object
    var_11.register_customer(
        name=var_13,
        email=var_13,
        phone=var_14,
        password=var_15,
        confirm_password=var_15,
    )
    var_11.login_customer(email=var_13, password=var_15)


def test_284():
    var_1 = customers_.CustomerAccounts()
    var_2 = customers_.CustomerAccounts()
    var_2.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_2,
        new_phone=var_1,
    )
    var_14 = customers_.CustomerAccounts()
    var_15 = lambda *args, **kwargs: 377
    var_14.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_15)


def test_285():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_5 = customers_.CustomerAccounts()
    var_7 = "NN7k?guA~G74Z"
    var_8 = "fruit and vegetablesbalanceCustomer name is required"
    var_9 = object
    var_5.register_customer(
        name=var_7, email=var_7, phone=var_8, password=var_9, confirm_password=var_9
    )


def test_286():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_17 = customers_.CustomerAccounts()
    var_18 = lambda *args, **kwargs: 377
    var_17.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_18)
    var_27 = customers_.CustomerAccounts()
    var_28 = customers_.CustomerAccounts()
    var_28.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_28,
        new_phone=var_27,
    )


def test_287():
    var_1 = customers_.CustomerAccounts()
    var_2 = lambda *args, **kwargs: 377
    var_1.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_2)


def test_288():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = customers_.CustomerAccounts()
    var_4.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_4,
        new_phone=var_3,
    )


def test_289():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = customers_.CustomerAccounts()
    var_4.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_4,
        new_phone=var_3,
    )
    var_20 = customers_.CustomerAccounts()
    var_22 = "NN7k?guA~G74Z"
    var_23 = "fruit and vegetablesbalanceCustomer name is required"
    var_24 = object
    var_20.register_customer(
        name=var_22,
        email=var_22,
        phone=var_23,
        password=var_24,
        confirm_password=var_24,
    )


def test_290():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_4 = customers_.CustomerAccounts()
    var_6 = "NN7k?guA~G74Z"
    var_7 = "fruit and vegetablesbalanceCustomer name is required"
    var_8 = object
    var_4.register_customer(
        name=var_6, email=var_6, phone=var_7, password=var_8, confirm_password=var_8
    )
    var_4.login_customer(email=var_6, password=var_8)


def test_291():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_1.login_customer(email=var_3, password=var_5)
    var_13 = customers_.CustomerAccounts()
    var_14 = customers_.CustomerAccounts()
    var_14.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_14,
        new_phone=var_13,
    )


def test_292():
    var_6 = customers_.CustomerAccounts()
    var_7 = customers_.CustomerAccounts()
    var_7.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_7,
        new_phone=var_6,
    )
    var_9 = customers_.CustomerAccounts()
    var_10 = lambda *args, **kwargs: 377
    var_9.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_10)


def test_293():
    var_3 = customers_.CustomerAccounts()
    var_4 = customers_.CustomerAccounts()
    var_4.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_4,
        new_phone=var_3,
    )
    var_10 = customers_.CustomerAccounts()
    var_11 = lambda *args, **kwargs: 377
    var_10.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_11)
    var_30 = customers_.CustomerAccounts()
    var_32 = "NN7k?guA~G74Z"
    var_33 = "fruit and vegetablesbalanceCustomer name is required"
    var_34 = object
    var_30.register_customer(
        name=var_32,
        email=var_32,
        phone=var_33,
        password=var_34,
        confirm_password=var_34,
    )


def test_294():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_21 = customers_.CustomerAccounts()
    var_22 = lambda *args, **kwargs: 377
    var_21.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_22)
    var_29 = customers_.CustomerAccounts()
    var_31 = "NN7k?guA~G74Z"
    var_32 = "fruit and vegetablesbalanceCustomer name is required"
    var_33 = object
    var_29.register_customer(
        name=var_31,
        email=var_31,
        phone=var_32,
        password=var_33,
        confirm_password=var_33,
    )


def test_295():
    var_6 = customers_.CustomerAccounts()
    var_7 = customers_.CustomerAccounts()
    var_7.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_7,
        new_phone=var_6,
    )
    var_9 = customers_.CustomerAccounts()
    var_10 = lambda *args, **kwargs: 377
    var_9.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_10)


def test_296():
    var_12 = customers_.CustomerAccounts()
    var_13 = lambda *args, **kwargs: 377
    var_12.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_13)
    var_15 = customers_.CustomerAccounts()
    var_16 = customers_.CustomerAccounts()
    var_16.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_16,
        new_phone=var_15,
    )
    var_23 = customers_.CustomerAccounts()
    var_25 = "NN7k?guA~G74Z"
    var_26 = "fruit and vegetablesbalanceCustomer name is required"
    var_27 = object
    var_23.register_customer(
        name=var_25,
        email=var_25,
        phone=var_26,
        password=var_27,
        confirm_password=var_27,
    )


def test_297():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_8 = customers_.CustomerAccounts()
    var_9 = customers_.CustomerAccounts()
    var_9.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_9,
        new_phone=var_8,
    )
    var_23 = customers_.CustomerAccounts()
    var_25 = "NN7k?guA~G74Z"
    var_26 = "fruit and vegetablesbalanceCustomer name is required"
    var_27 = object
    var_23.register_customer(
        name=var_25,
        email=var_25,
        phone=var_26,
        password=var_27,
        confirm_password=var_27,
    )


def test_298():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_16 = customers_.CustomerAccounts()
    var_17 = customers_.CustomerAccounts()
    var_17.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_17,
        new_phone=var_16,
    )
    var_24 = customers_.CustomerAccounts()
    var_26 = "NN7k?guA~G74Z"
    var_27 = "fruit and vegetablesbalanceCustomer name is required"
    var_28 = object
    var_24.register_customer(
        name=var_26,
        email=var_26,
        phone=var_27,
        password=var_28,
        confirm_password=var_28,
    )


def test_299():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = customers_.CustomerAccounts()
    var_4.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_4,
        new_phone=var_3,
    )


def test_300():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_14 = customers_.CustomerAccounts()
    var_16 = "NN7k?guA~G74Z"
    var_18 = object
    var_14.login_customer(email=var_16, password=var_18)


def test_301():
    customers_.CustomerAccounts()


def test_302():
    var_6 = customers_.CustomerAccounts()
    var_7 = lambda *args, **kwargs: 377
    var_6.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_7)
    var_9 = customers_.CustomerAccounts()
    var_10 = customers_.CustomerAccounts()
    var_10.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_10,
        new_phone=var_9,
    )
    var_25 = customers_.CustomerAccounts()
    var_27 = "NN7k?guA~G74Z"
    var_28 = "fruit and vegetablesbalanceCustomer name is required"
    var_29 = object
    var_25.register_customer(
        name=var_27,
        email=var_27,
        phone=var_28,
        password=var_29,
        confirm_password=var_29,
    )


def test_303():
    var_5 = customers_.CustomerAccounts()
    var_7 = "NN7k?guA~G74Z"
    var_8 = "fruit and vegetablesbalanceCustomer name is required"
    var_9 = object
    var_5.register_customer(
        name=var_7, email=var_7, phone=var_8, password=var_9, confirm_password=var_9
    )
    var_11 = customers_.CustomerAccounts()
    var_12 = customers_.CustomerAccounts()
    var_12.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_12,
        new_phone=var_11,
    )
    var_26 = customers_.CustomerAccounts()
    var_27 = lambda *args, **kwargs: 377
    var_26.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_27)


def test_304():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)


def test_305():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_6 = customers_.CustomerAccounts()
    var_7 = customers_.CustomerAccounts()
    var_7.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_7,
        new_phone=var_6,
    )
    var_10 = customers_.CustomerAccounts()
    var_12 = "NN7k?guA~G74Z"
    var_13 = "fruit and vegetablesbalanceCustomer name is required"
    var_14 = object
    var_10.register_customer(
        name=var_12,
        email=var_12,
        phone=var_13,
        password=var_14,
        confirm_password=var_14,
    )


def test_306():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_1.login_customer(email=var_3, password=var_5)


def test_307():
    var_7 = customers_.CustomerAccounts()
    var_8 = lambda *args, **kwargs: 377
    var_7.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_8)
    var_10 = customers_.CustomerAccounts()
    var_11 = customers_.CustomerAccounts()
    var_11.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_11,
        new_phone=var_10,
    )
    var_15 = customers_.CustomerAccounts()
    var_17 = "NN7k?guA~G74Z"
    var_18 = "fruit and vegetablesbalanceCustomer name is required"
    var_19 = object
    var_15.register_customer(
        name=var_17,
        email=var_17,
        phone=var_18,
        password=var_19,
        confirm_password=var_19,
    )


def test_308():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)


def test_309():
    customers_.CustomerAccounts()


def test_310():
    var_3 = customers_.CustomerAccounts()
    var_5 = "NN7k?guA~G74Z"
    var_6 = "fruit and vegetablesbalanceCustomer name is required"
    var_7 = object
    var_3.register_customer(
        name=var_5, email=var_5, phone=var_6, password=var_7, confirm_password=var_7
    )
    var_9 = customers_.CustomerAccounts()
    var_10 = customers_.CustomerAccounts()
    var_10.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_10,
        new_phone=var_9,
    )
    var_12 = customers_.CustomerAccounts()
    var_13 = lambda *args, **kwargs: 377
    var_12.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_13)


def test_311():
    var_5 = customers_.CustomerAccounts()
    var_6 = customers_.CustomerAccounts()
    var_6.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_6,
        new_phone=var_5,
    )
    var_14 = customers_.CustomerAccounts()
    var_15 = lambda *args, **kwargs: 377
    var_14.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_15)
    var_33 = customers_.CustomerAccounts()
    var_35 = "NN7k?guA~G74Z"
    var_36 = "fruit and vegetablesbalanceCustomer name is required"
    var_37 = object
    var_33.register_customer(
        name=var_35,
        email=var_35,
        phone=var_36,
        password=var_37,
        confirm_password=var_37,
    )


def test_312():
    var_2 = customers_.CustomerAccounts()
    var_3 = customers_.CustomerAccounts()
    var_3.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_3,
        new_phone=var_2,
    )


def test_313():
    var_5 = customers_.CustomerAccounts()
    var_6 = customers_.CustomerAccounts()
    var_6.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_6,
        new_phone=var_5,
    )
    var_12 = customers_.CustomerAccounts()
    var_13 = lambda *args, **kwargs: 377
    var_12.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_13)


def test_314():
    customers_.CustomerAccounts()


def test_315():
    var_9 = customers_.CustomerAccounts()
    var_10 = customers_.CustomerAccounts()
    var_10.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_10,
        new_phone=var_9,
    )
    var_12 = customers_.CustomerAccounts()
    var_13 = lambda *args, **kwargs: 377
    var_12.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_13)
    var_23 = customers_.CustomerAccounts()
    var_25 = "NN7k?guA~G74Z"
    var_26 = "fruit and vegetablesbalanceCustomer name is required"
    var_27 = object
    var_23.register_customer(
        name=var_25,
        email=var_25,
        phone=var_26,
        password=var_27,
        confirm_password=var_27,
    )


def test_316():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = lambda *args, **kwargs: 377
    var_7.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_8)


def test_317():
    var_5 = customers_.CustomerAccounts()
    var_6 = customers_.CustomerAccounts()
    var_6.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_6,
        new_phone=var_5,
    )
    var_15 = customers_.CustomerAccounts()
    var_17 = "NN7k?guA~G74Z"
    var_18 = "fruit and vegetablesbalanceCustomer name is required"
    var_19 = object
    var_15.register_customer(
        name=var_17,
        email=var_17,
        phone=var_18,
        password=var_19,
        confirm_password=var_19,
    )
    var_28 = customers_.CustomerAccounts()
    var_29 = lambda *args, **kwargs: 377
    var_28.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_29)


def test_318():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = customers_.CustomerAccounts()
    var_4.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_4,
        new_phone=var_3,
    )
    var_11 = customers_.CustomerAccounts()
    var_13 = "NN7k?guA~G74Z"
    var_14 = "fruit and vegetablesbalanceCustomer name is required"
    var_15 = object
    var_11.register_customer(
        name=var_13,
        email=var_13,
        phone=var_14,
        password=var_15,
        confirm_password=var_15,
    )


def test_319():
    var_3 = customers_.CustomerAccounts()
    var_5 = "NN7k?guA~G74Z"
    var_6 = "fruit and vegetablesbalanceCustomer name is required"
    var_7 = object
    var_3.register_customer(
        name=var_5, email=var_5, phone=var_6, password=var_7, confirm_password=var_7
    )
    var_3.login_customer(email=var_5, password=var_7)
    var_15 = customers_.CustomerAccounts()
    var_16 = customers_.CustomerAccounts()
    var_16.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_16,
        new_phone=var_15,
    )


def test_320():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )


def test_321():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )


def test_322():
    var_5 = customers_.CustomerAccounts()
    var_6 = customers_.CustomerAccounts()
    var_6.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_6,
        new_phone=var_5,
    )
    var_13 = customers_.CustomerAccounts()
    var_15 = "NN7k?guA~G74Z"
    var_16 = "fruit and vegetablesbalanceCustomer name is required"
    var_17 = object
    var_13.register_customer(
        name=var_15,
        email=var_15,
        phone=var_16,
        password=var_17,
        confirm_password=var_17,
    )
    var_26 = customers_.CustomerAccounts()
    var_28 = "NN7k?guA~G74Z"
    var_30 = object
    var_26.login_customer(email=var_28, password=var_30)


def test_323():
    customers_.CustomerAccounts()


def test_324():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_10 = customers_.CustomerAccounts()
    var_11 = lambda *args, **kwargs: 377
    var_10.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_11)
    var_14 = customers_.CustomerAccounts()
    var_16 = "NN7k?guA~G74Z"
    var_17 = "fruit and vegetablesbalanceCustomer name is required"
    var_18 = object
    var_14.register_customer(
        name=var_16,
        email=var_16,
        phone=var_17,
        password=var_18,
        confirm_password=var_18,
    )


def test_325():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_12 = customers_.CustomerAccounts()
    var_14 = "NN7k?guA~G74Z"
    var_15 = "fruit and vegetablesbalanceCustomer name is required"
    var_16 = object
    var_12.register_customer(
        name=var_14,
        email=var_14,
        phone=var_15,
        password=var_16,
        confirm_password=var_16,
    )
    var_19 = customers_.CustomerAccounts()
    var_20 = lambda *args, **kwargs: 377
    var_19.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_20)


def test_326():
    var_2 = customers_.CustomerAccounts()
    var_4 = "NN7k?guA~G74Z"
    var_5 = "fruit and vegetablesbalanceCustomer name is required"
    var_6 = object
    var_2.register_customer(
        name=var_4, email=var_4, phone=var_5, password=var_6, confirm_password=var_6
    )
    var_16 = customers_.CustomerAccounts()
    var_17 = lambda *args, **kwargs: 377
    var_16.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_17)
    var_19 = customers_.CustomerAccounts()
    var_20 = customers_.CustomerAccounts()
    var_20.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_20,
        new_phone=var_19,
    )


def test_327():
    var_6 = customers_.CustomerAccounts()
    var_8 = "NN7k?guA~G74Z"
    var_9 = "fruit and vegetablesbalanceCustomer name is required"
    var_10 = object
    var_6.register_customer(
        name=var_8, email=var_8, phone=var_9, password=var_10, confirm_password=var_10
    )
    var_6.login_customer(email=var_8, password=var_10)
    var_13 = customers_.CustomerAccounts()
    var_14 = customers_.CustomerAccounts()
    var_14.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_14,
        new_phone=var_13,
    )


def test_328():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )


def test_329():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_1.login_customer(email=var_3, password=var_5)
    var_19 = customers_.CustomerAccounts()
    var_20 = customers_.CustomerAccounts()
    var_20.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_20,
        new_phone=var_19,
    )


def test_330():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_14 = customers_.CustomerAccounts()
    var_16 = "NN7k?guA~G74Z"
    var_17 = "fruit and vegetablesbalanceCustomer name is required"
    var_18 = object
    var_14.register_customer(
        name=var_16,
        email=var_16,
        phone=var_17,
        password=var_18,
        confirm_password=var_18,
    )
    var_23 = customers_.CustomerAccounts()
    var_24 = customers_.CustomerAccounts()
    var_24.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_24,
        new_phone=var_23,
    )


def test_331():
    customers_.CustomerAccounts()


def test_332():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )


def test_333():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)


def test_334():
    var_5 = customers_.CustomerAccounts()
    var_6 = lambda *args, **kwargs: 377
    var_5.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_6)
    var_8 = customers_.CustomerAccounts()
    var_9 = customers_.CustomerAccounts()
    var_9.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_9,
        new_phone=var_8,
    )
    var_13 = customers_.CustomerAccounts()
    var_15 = "NN7k?guA~G74Z"
    var_16 = "fruit and vegetablesbalanceCustomer name is required"
    var_17 = object
    var_13.register_customer(
        name=var_15,
        email=var_15,
        phone=var_16,
        password=var_17,
        confirm_password=var_17,
    )


def test_335():
    var_4 = customers_.CustomerAccounts()
    var_5 = customers_.CustomerAccounts()
    var_5.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_5,
        new_phone=var_4,
    )
    var_19 = customers_.CustomerAccounts()
    var_21 = "NN7k?guA~G74Z"
    var_22 = "fruit and vegetablesbalanceCustomer name is required"
    var_23 = object
    var_19.register_customer(
        name=var_21,
        email=var_21,
        phone=var_22,
        password=var_23,
        confirm_password=var_23,
    )
    var_26 = customers_.CustomerAccounts()
    var_28 = "NN7k?guA~G74Z"
    var_30 = object
    var_26.login_customer(email=var_28, password=var_30)


def test_336():
    var_1 = customers_.CustomerAccounts()
    var_2 = customers_.CustomerAccounts()
    var_2.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_2,
        new_phone=var_1,
    )
    var_5 = customers_.CustomerAccounts()
    var_7 = "NN7k?guA~G74Z"
    var_8 = "fruit and vegetablesbalanceCustomer name is required"
    var_9 = object
    var_5.register_customer(
        name=var_7, email=var_7, phone=var_8, password=var_9, confirm_password=var_9
    )
    var_5.login_customer(email=var_7, password=var_9)


def test_337():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)


def test_338():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )


def test_339():
    var_13 = customers_.CustomerAccounts()
    var_14 = customers_.CustomerAccounts()
    var_14.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_14,
        new_phone=var_13,
    )
    var_20 = customers_.CustomerAccounts()
    var_21 = lambda *args, **kwargs: 377
    var_20.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_21)


def test_340():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_1.login_customer(email=var_3, password=var_5)


def test_341():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = customers_.CustomerAccounts()
    var_4.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_4,
        new_phone=var_3,
    )
    var_7 = customers_.CustomerAccounts()
    var_9 = "NN7k?guA~G74Z"
    var_10 = "fruit and vegetablesbalanceCustomer name is required"
    var_11 = object
    var_7.register_customer(
        name=var_9, email=var_9, phone=var_10, password=var_11, confirm_password=var_11
    )


def test_342():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = customers_.CustomerAccounts()
    var_4.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_4,
        new_phone=var_3,
    )
    var_19 = customers_.CustomerAccounts()
    var_21 = "NN7k?guA~G74Z"
    var_22 = "fruit and vegetablesbalanceCustomer name is required"
    var_23 = object
    var_19.register_customer(
        name=var_21,
        email=var_21,
        phone=var_22,
        password=var_23,
        confirm_password=var_23,
    )


def test_343():
    var_15 = customers_.CustomerAccounts()
    var_16 = customers_.CustomerAccounts()
    var_16.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_16,
        new_phone=var_15,
    )
    var_23 = customers_.CustomerAccounts()
    var_25 = "NN7k?guA~G74Z"
    var_26 = "fruit and vegetablesbalanceCustomer name is required"
    var_27 = object
    var_23.register_customer(
        name=var_25,
        email=var_25,
        phone=var_26,
        password=var_27,
        confirm_password=var_27,
    )
    var_23.login_customer(email=var_25, password=var_27)


def test_344():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = lambda *args, **kwargs: 377
    var_7.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_8)


def test_345():
    var_2 = customers_.CustomerAccounts()
    var_3 = customers_.CustomerAccounts()
    var_3.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_3,
        new_phone=var_2,
    )
    var_9 = customers_.CustomerAccounts()
    var_10 = lambda *args, **kwargs: 377
    var_9.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_10)


def test_346():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = customers_.CustomerAccounts()
    var_4.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_4,
        new_phone=var_3,
    )


def test_347():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = customers_.CustomerAccounts()
    var_4.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_4,
        new_phone=var_3,
    )
    var_11 = customers_.CustomerAccounts()
    var_13 = "NN7k?guA~G74Z"
    var_14 = "fruit and vegetablesbalanceCustomer name is required"
    var_15 = object
    var_11.register_customer(
        name=var_13,
        email=var_13,
        phone=var_14,
        password=var_15,
        confirm_password=var_15,
    )


def test_348():
    customers_.CustomerAccounts()


def test_349():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)


def test_350():
    customers_.CustomerAccounts()


def test_351():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )


def test_352():
    var_12 = customers_.CustomerAccounts()
    var_13 = customers_.CustomerAccounts()
    var_13.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_13,
        new_phone=var_12,
    )
    var_25 = customers_.CustomerAccounts()
    var_27 = "NN7k?guA~G74Z"
    var_28 = "fruit and vegetablesbalanceCustomer name is required"
    var_29 = object
    var_25.register_customer(
        name=var_27,
        email=var_27,
        phone=var_28,
        password=var_29,
        confirm_password=var_29,
    )


def test_353():
    customers_.CustomerAccounts()


def test_354():
    var_3 = customers_.CustomerAccounts()
    var_9 = customers_.CustomerAccounts()
    var_10 = customers_.CustomerAccounts()
    var_10.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_10,
        new_phone=var_9,
    )
    var_12 = "D0t-^>"
    var_13 = "m"
    var_14 = lambda *args, **kwargs: -1717
    var_3.register_customer(
        name=var_12,
        email=var_12,
        phone=var_12,
        password=var_13,
        confirm_password=var_14,
    )


def test_355():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_13 = customers_.CustomerAccounts()
    var_15 = "NN7k?guA~G74Z"
    var_16 = "fruit and vegetablesbalanceCustomer name is required"
    var_17 = object
    var_13.register_customer(
        name=var_15,
        email=var_15,
        phone=var_16,
        password=var_17,
        confirm_password=var_17,
    )


def test_356():
    var_1 = customers_.CustomerAccounts()
    var_2 = customers_.CustomerAccounts()
    var_2.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_2,
        new_phone=var_1,
    )
    var_8 = customers_.CustomerAccounts()
    var_10 = "NN7k?guA~G74Z"
    var_11 = "fruit and vegetablesbalanceCustomer name is required"
    var_12 = object
    var_8.register_customer(
        name=var_10,
        email=var_10,
        phone=var_11,
        password=var_12,
        confirm_password=var_12,
    )


def test_357():
    var_7 = customers_.CustomerAccounts()
    var_8 = lambda *args, **kwargs: 377
    var_7.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_8)
    var_10 = customers_.CustomerAccounts()
    var_11 = customers_.CustomerAccounts()
    var_11.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_11,
        new_phone=var_10,
    )
    var_23 = customers_.CustomerAccounts()
    var_25 = "NN7k?guA~G74Z"
    var_26 = "fruit and vegetablesbalanceCustomer name is required"
    var_27 = object
    var_23.register_customer(
        name=var_25,
        email=var_25,
        phone=var_26,
        password=var_27,
        confirm_password=var_27,
    )


def test_358():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = customers_.CustomerAccounts()
    var_4.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_4,
        new_phone=var_3,
    )
    var_8 = customers_.CustomerAccounts()
    var_10 = "NN7k?guA~G74Z"
    var_11 = "fruit and vegetablesbalanceCustomer name is required"
    var_12 = object
    var_8.register_customer(
        name=var_10,
        email=var_10,
        phone=var_11,
        password=var_12,
        confirm_password=var_12,
    )


def test_359():
    var_8 = customers_.CustomerAccounts()
    var_9 = lambda *args, **kwargs: 377
    var_8.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_9)
    var_11 = customers_.CustomerAccounts()
    var_12 = customers_.CustomerAccounts()
    var_12.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_12,
        new_phone=var_11,
    )


def test_360():
    var_1 = customers_.CustomerAccounts()
    var_2 = customers_.CustomerAccounts()
    var_2.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_2,
        new_phone=var_1,
    )
    var_21 = customers_.CustomerAccounts()
    var_23 = "NN7k?guA~G74Z"
    var_24 = "fruit and vegetablesbalanceCustomer name is required"
    var_25 = object
    var_21.register_customer(
        name=var_23,
        email=var_23,
        phone=var_24,
        password=var_25,
        confirm_password=var_25,
    )
    var_37 = customers_.CustomerAccounts()
    var_39 = "NN7k?guA~G74Z"
    var_41 = object
    var_37.login_customer(email=var_39, password=var_41)


def test_361():
    customers_.CustomerAccounts()


def test_362():
    var_6 = customers_.CustomerAccounts()
    var_7 = lambda *args, **kwargs: 377
    var_6.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_7)
    var_9 = customers_.CustomerAccounts()
    var_10 = customers_.CustomerAccounts()
    var_10.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_10,
        new_phone=var_9,
    )
    var_20 = customers_.CustomerAccounts()
    var_22 = "NN7k?guA~G74Z"
    var_23 = "fruit and vegetablesbalanceCustomer name is required"
    var_24 = object
    var_20.register_customer(
        name=var_22,
        email=var_22,
        phone=var_23,
        password=var_24,
        confirm_password=var_24,
    )


def test_363():
    var_4 = customers_.CustomerAccounts()
    var_6 = "NN7k?guA~G74Z"
    var_7 = "fruit and vegetablesbalanceCustomer name is required"
    var_8 = object
    var_4.register_customer(
        name=var_6, email=var_6, phone=var_7, password=var_8, confirm_password=var_8
    )
    var_4.login_customer(email=var_6, password=var_8)
    var_11 = customers_.CustomerAccounts()
    var_12 = customers_.CustomerAccounts()
    var_12.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_12,
        new_phone=var_11,
    )


def test_364():
    var_2 = customers_.CustomerAccounts()
    var_3 = lambda *args, **kwargs: 377
    var_2.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_3)
    var_5 = customers_.CustomerAccounts()
    var_6 = customers_.CustomerAccounts()
    var_6.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_6,
        new_phone=var_5,
    )
    var_14 = customers_.CustomerAccounts()
    var_16 = "NN7k?guA~G74Z"
    var_17 = "fruit and vegetablesbalanceCustomer name is required"
    var_18 = object
    var_14.register_customer(
        name=var_16,
        email=var_16,
        phone=var_17,
        password=var_18,
        confirm_password=var_18,
    )


def test_365():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = customers_.CustomerAccounts()
    var_4.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_4,
        new_phone=var_3,
    )


def test_366():
    var_10 = customers_.CustomerAccounts()
    var_12 = "NN7k?guA~G74Z"
    var_13 = "fruit and vegetablesbalanceCustomer name is required"
    var_14 = object
    var_10.register_customer(
        name=var_12,
        email=var_12,
        phone=var_13,
        password=var_14,
        confirm_password=var_14,
    )
    var_17 = customers_.CustomerAccounts()
    var_18 = customers_.CustomerAccounts()
    var_18.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_18,
        new_phone=var_17,
    )


def test_367():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = customers_.CustomerAccounts()
    var_4.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_4,
        new_phone=var_3,
    )


def test_368():
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: 377
    var_3.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_4)
    var_6 = customers_.CustomerAccounts()
    var_7 = customers_.CustomerAccounts()
    var_7.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_7,
        new_phone=var_6,
    )


def test_369():
    var_15 = customers_.CustomerAccounts()
    var_16 = customers_.CustomerAccounts()
    var_16.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_16,
        new_phone=var_15,
    )
    var_22 = customers_.CustomerAccounts()
    var_23 = lambda *args, **kwargs: 377
    var_22.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_23)


def test_370():
    customers_.CustomerAccounts()


def test_371():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = customers_.CustomerAccounts()
    var_4.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_4,
        new_phone=var_3,
    )


def test_372():
    var_10 = customers_.CustomerAccounts()
    var_12 = "NN7k?guA~G74Z"
    var_13 = "fruit and vegetablesbalanceCustomer name is required"
    var_14 = object
    var_10.register_customer(
        name=var_12,
        email=var_12,
        phone=var_13,
        password=var_14,
        confirm_password=var_14,
    )
    var_19 = customers_.CustomerAccounts()
    var_21 = "NN7k?guA~G74Z"
    var_23 = object
    var_19.login_customer(email=var_21, password=var_23)
    var_29 = customers_.CustomerAccounts()
    var_30 = customers_.CustomerAccounts()
    var_30.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_30,
        new_phone=var_29,
    )


def test_373():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = customers_.CustomerAccounts()
    var_4.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_4,
        new_phone=var_3,
    )
    var_24 = customers_.CustomerAccounts()
    var_26 = "NN7k?guA~G74Z"
    var_27 = "fruit and vegetablesbalanceCustomer name is required"
    var_28 = object
    var_24.register_customer(
        name=var_26,
        email=var_26,
        phone=var_27,
        password=var_28,
        confirm_password=var_28,
    )


def test_374():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_4 = customers_.CustomerAccounts()
    var_6 = "NN7k?guA~G74Z"
    var_7 = "fruit and vegetablesbalanceCustomer name is required"
    var_8 = object
    var_4.register_customer(
        name=var_6, email=var_6, phone=var_7, password=var_8, confirm_password=var_8
    )
    var_14 = customers_.CustomerAccounts()
    var_15 = customers_.CustomerAccounts()
    var_15.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_15,
        new_phone=var_14,
    )


def test_375():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)


def test_376():
    customers_.CustomerAccounts()


def test_377():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = lambda *args, **kwargs: 377
    var_7.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_8)


def test_378():
    var_4 = customers_.CustomerAccounts()
    var_5 = lambda *args, **kwargs: 377
    var_4.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_5)


def test_379():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = customers_.CustomerAccounts()
    var_4.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_4,
        new_phone=var_3,
    )
    var_11 = customers_.CustomerAccounts()
    var_13 = "NN7k?guA~G74Z"
    var_14 = "fruit and vegetablesbalanceCustomer name is required"
    var_15 = object
    var_11.register_customer(
        name=var_13,
        email=var_13,
        phone=var_14,
        password=var_15,
        confirm_password=var_15,
    )


def test_380():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: 377
    var_3.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_4)


def test_381():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )


def test_382():
    var_2 = customers_.CustomerAccounts()
    var_4 = "NN7k?guA~G74Z"
    var_5 = "fruit and vegetablesbalanceCustomer name is required"
    var_6 = object
    var_2.register_customer(
        name=var_4, email=var_4, phone=var_5, password=var_6, confirm_password=var_6
    )
    var_2.login_customer(email=var_4, password=var_6)
    var_23 = customers_.CustomerAccounts()
    var_24 = customers_.CustomerAccounts()
    var_24.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_24,
        new_phone=var_23,
    )


def test_383():
    var_6 = customers_.CustomerAccounts()
    var_8 = "NN7k?guA~G74Z"
    var_9 = "fruit and vegetablesbalanceCustomer name is required"
    var_10 = object
    var_6.register_customer(
        name=var_8, email=var_8, phone=var_9, password=var_10, confirm_password=var_10
    )
    var_25 = customers_.CustomerAccounts()
    var_26 = customers_.CustomerAccounts()
    var_26.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_26,
        new_phone=var_25,
    )
    var_28 = customers_.CustomerAccounts()
    var_29 = lambda *args, **kwargs: 377
    var_28.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_29)


def test_384():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )


def test_385():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_9 = customers_.CustomerAccounts()
    var_11 = "NN7k?guA~G74Z"
    var_13 = object
    var_9.login_customer(email=var_11, password=var_13)


def test_386():
    var_9 = customers_.CustomerAccounts()
    var_10 = customers_.CustomerAccounts()
    var_10.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_10,
        new_phone=var_9,
    )
    var_24 = customers_.CustomerAccounts()
    var_26 = "NN7k?guA~G74Z"
    var_27 = "fruit and vegetablesbalanceCustomer name is required"
    var_28 = object
    var_24.register_customer(
        name=var_26,
        email=var_26,
        phone=var_27,
        password=var_28,
        confirm_password=var_28,
    )
    var_24.login_customer(email=var_26, password=var_28)


def test_387():
    customers_.CustomerAccounts()


def test_388():
    var_6 = customers_.CustomerAccounts()
    var_8 = "NN7k?guA~G74Z"
    var_9 = "fruit and vegetablesbalanceCustomer name is required"
    var_10 = object
    var_6.register_customer(
        name=var_8, email=var_8, phone=var_9, password=var_10, confirm_password=var_10
    )
    var_21 = customers_.CustomerAccounts()
    var_23 = "NN7k?guA~G74Z"
    var_25 = object
    var_21.login_customer(email=var_23, password=var_25)
    var_28 = customers_.CustomerAccounts()
    var_29 = customers_.CustomerAccounts()
    var_29.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_29,
        new_phone=var_28,
    )


def test_389():
    customers_.CustomerAccounts()


def test_390():
    var_2 = customers_.CustomerAccounts()
    var_3 = customers_.CustomerAccounts()
    var_3.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_3,
        new_phone=var_2,
    )


def test_391():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_9 = customers_.CustomerAccounts()
    var_10 = lambda *args, **kwargs: 377
    var_9.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_10)
    var_12 = customers_.CustomerAccounts()
    var_13 = customers_.CustomerAccounts()
    var_13.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_13,
        new_phone=var_12,
    )


def test_392():
    customers_.CustomerAccounts()


def test_393():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_1.login_customer(email=var_3, password=var_5)
    var_8 = customers_.CustomerAccounts()
    var_9 = customers_.CustomerAccounts()
    var_9.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_9,
        new_phone=var_8,
    )


def test_394():
    var_3 = customers_.CustomerAccounts()
    var_4 = customers_.CustomerAccounts()
    var_4.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_4,
        new_phone=var_3,
    )
    var_10 = customers_.CustomerAccounts()
    var_11 = lambda *args, **kwargs: 377
    var_10.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_11)
    var_23 = customers_.CustomerAccounts()
    var_25 = "NN7k?guA~G74Z"
    var_26 = "fruit and vegetablesbalanceCustomer name is required"
    var_27 = object
    var_23.register_customer(
        name=var_25,
        email=var_25,
        phone=var_26,
        password=var_27,
        confirm_password=var_27,
    )


def test_395():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_8 = customers_.CustomerAccounts()
    var_10 = "NN7k?guA~G74Z"
    var_11 = "fruit and vegetablesbalanceCustomer name is required"
    var_12 = object
    var_8.register_customer(
        name=var_10,
        email=var_10,
        phone=var_11,
        password=var_12,
        confirm_password=var_12,
    )
    var_8.login_customer(email=var_10, password=var_12)


def test_396():
    var_3 = customers_.CustomerAccounts()
    var_4 = customers_.CustomerAccounts()
    var_4.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_4,
        new_phone=var_3,
    )
    var_24 = customers_.CustomerAccounts()
    var_26 = "NN7k?guA~G74Z"
    var_27 = "fruit and vegetablesbalanceCustomer name is required"
    var_28 = object
    var_24.register_customer(
        name=var_26,
        email=var_26,
        phone=var_27,
        password=var_28,
        confirm_password=var_28,
    )
    var_30 = customers_.CustomerAccounts()
    var_31 = lambda *args, **kwargs: 377
    var_30.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_31)


def test_397():
    var_7 = customers_.CustomerAccounts()
    var_9 = "NN7k?guA~G74Z"
    var_10 = "fruit and vegetablesbalanceCustomer name is required"
    var_11 = object
    var_7.register_customer(
        name=var_9, email=var_9, phone=var_10, password=var_11, confirm_password=var_11
    )
    var_26 = customers_.CustomerAccounts()
    var_28 = "NN7k?guA~G74Z"
    var_30 = object
    var_26.login_customer(email=var_28, password=var_30)
    var_44 = customers_.CustomerAccounts()
    var_45 = customers_.CustomerAccounts()
    var_45.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_45,
        new_phone=var_44,
    )


def test_398():
    customers_.CustomerAccounts()


def test_399():
    var_15 = customers_.CustomerAccounts()
    var_17 = "NN7k?guA~G74Z"
    var_18 = "fruit and vegetablesbalanceCustomer name is required"
    var_19 = object
    var_15.register_customer(
        name=var_17,
        email=var_17,
        phone=var_18,
        password=var_19,
        confirm_password=var_19,
    )


def test_400():
    customers_.CustomerAccounts()


def test_401():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_1.login_customer(email=var_3, password=var_5)
    var_8 = customers_.CustomerAccounts()
    var_9 = customers_.CustomerAccounts()
    var_9.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_9,
        new_phone=var_8,
    )


def test_402():
    var_4 = customers_.CustomerAccounts()
    var_6 = "NN7k?guA~G74Z"
    var_7 = "fruit and vegetablesbalanceCustomer name is required"
    var_8 = object
    var_4.register_customer(
        name=var_6, email=var_6, phone=var_7, password=var_8, confirm_password=var_8
    )
    var_4.login_customer(email=var_6, password=var_8)
    var_12 = customers_.CustomerAccounts()
    var_13 = customers_.CustomerAccounts()
    var_13.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_13,
        new_phone=var_12,
    )


def test_403():
    var_6 = customers_.CustomerAccounts()
    var_7 = customers_.CustomerAccounts()
    var_7.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_7,
        new_phone=var_6,
    )


def test_404():
    var_6 = customers_.CustomerAccounts()
    var_8 = "NN7k?guA~G74Z"
    var_9 = "fruit and vegetablesbalanceCustomer name is required"
    var_10 = object
    var_6.register_customer(
        name=var_8, email=var_8, phone=var_9, password=var_10, confirm_password=var_10
    )
    var_15 = customers_.CustomerAccounts()
    var_16 = lambda *args, **kwargs: 377
    var_15.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_16)


def test_405():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = customers_.CustomerAccounts()
    var_4.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_4,
        new_phone=var_3,
    )
    var_36 = customers_.CustomerAccounts()
    var_38 = "NN7k?guA~G74Z"
    var_39 = "fruit and vegetablesbalanceCustomer name is required"
    var_40 = object
    var_36.register_customer(
        name=var_38,
        email=var_38,
        phone=var_39,
        password=var_40,
        confirm_password=var_40,
    )


def test_406():
    var_3 = customers_.CustomerAccounts()
    var_4 = customers_.CustomerAccounts()
    var_4.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_4,
        new_phone=var_3,
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = lambda *args, **kwargs: 377
    var_7.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_8)
    var_22 = customers_.CustomerAccounts()
    var_24 = "NN7k?guA~G74Z"
    var_25 = "fruit and vegetablesbalanceCustomer name is required"
    var_26 = object
    var_22.register_customer(
        name=var_24,
        email=var_24,
        phone=var_25,
        password=var_26,
        confirm_password=var_26,
    )


def test_407():
    var_4 = customers_.CustomerAccounts()
    var_5 = customers_.CustomerAccounts()
    var_5.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_5,
        new_phone=var_4,
    )
    var_20 = customers_.CustomerAccounts()
    var_21 = lambda *args, **kwargs: 377
    var_20.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_21)
    var_36 = customers_.CustomerAccounts()
    var_38 = "NN7k?guA~G74Z"
    var_39 = "fruit and vegetablesbalanceCustomer name is required"
    var_40 = object
    var_36.register_customer(
        name=var_38,
        email=var_38,
        phone=var_39,
        password=var_40,
        confirm_password=var_40,
    )


def test_408():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_5 = customers_.CustomerAccounts()
    var_7 = "NN7k?guA~G74Z"
    var_8 = "fruit and vegetablesbalanceCustomer name is required"
    var_9 = object
    var_5.register_customer(
        name=var_7, email=var_7, phone=var_8, password=var_9, confirm_password=var_9
    )
    var_5.login_customer(email=var_7, password=var_9)


def test_409():
    customers_.CustomerAccounts()


def test_410():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = lambda *args, **kwargs: 377
    var_7.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_8)
    var_10 = customers_.CustomerAccounts()
    var_11 = customers_.CustomerAccounts()
    var_11.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_11,
        new_phone=var_10,
    )


def test_411():
    customers_.CustomerAccounts()


@pytest.mark.xfail(
    strict=True,
    raises=TypeError,
    reason="Generated inputs contain incorrect data types"
)
def test_412():
    var_0 = customers_.CustomerAccounts()
    var_5 = "`\x0b0],LI#p/v"
    var_0.register_customer(
        name=var_5,
        email=b"\xe20e\xd8\xe2\xda\x7f\xde\xddh\xb3\x99\xc4\xdeF\n",
        phone=b"\xfa\xe9\x928-e]\x7f\xb7\xe9\x99\x07*|",
        password=var_5,
        confirm_password=False,
    )


def test_413():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_23 = customers_.CustomerAccounts()
    var_24 = lambda *args, **kwargs: 377
    var_23.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_24)


def test_414():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_1.login_customer(email=var_3, password=var_5)


def test_415():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_18 = customers_.CustomerAccounts()
    var_20 = "NN7k?guA~G74Z"
    var_21 = "fruit and vegetablesbalanceCustomer name is required"
    var_22 = object
    var_18.register_customer(
        name=var_20,
        email=var_20,
        phone=var_21,
        password=var_22,
        confirm_password=var_22,
    )


def test_416():
    var_3 = customers_.CustomerAccounts()
    var_4 = customers_.CustomerAccounts()
    var_4.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_4,
        new_phone=var_3,
    )
    var_8 = customers_.CustomerAccounts()
    var_10 = "NN7k?guA~G74Z"
    var_11 = "fruit and vegetablesbalanceCustomer name is required"
    var_12 = object
    var_8.register_customer(
        name=var_10,
        email=var_10,
        phone=var_11,
        password=var_12,
        confirm_password=var_12,
    )
    var_8.login_customer(email=var_10, password=var_12)


def test_417():
    var_0 = customers_.CustomerAccounts()
    var_1 = "sha256"
    var_2 = "(U>je1;:RHq*"
    var_0.register_customer(
        name=var_1, email=var_1, phone=var_2, password=-69, confirm_password=var_2
    )


def test_418():
    var_2 = customers_.CustomerAccounts()
    var_4 = "NN7k?guA~G74Z"
    var_5 = "fruit and vegetablesbalanceCustomer name is required"
    var_6 = object
    var_2.register_customer(
        name=var_4, email=var_4, phone=var_5, password=var_6, confirm_password=var_6
    )
    var_14 = customers_.CustomerAccounts()
    var_15 = customers_.CustomerAccounts()
    var_15.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_15,
        new_phone=var_14,
    )
    var_17 = customers_.CustomerAccounts()
    var_18 = lambda *args, **kwargs: 377
    var_17.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_18)


def test_419():
    customers_.CustomerAccounts()


def test_420():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_1.login_customer(email=var_3, password=var_5)
    var_31 = customers_.CustomerAccounts()
    var_32 = customers_.CustomerAccounts()
    var_32.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_32,
        new_phone=var_31,
    )


def test_421():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = customers_.CustomerAccounts()
    var_4.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_4,
        new_phone=var_3,
    )
    var_15 = customers_.CustomerAccounts()
    var_17 = "NN7k?guA~G74Z"
    var_18 = "fruit and vegetablesbalanceCustomer name is required"
    var_19 = object
    var_15.register_customer(
        name=var_17,
        email=var_17,
        phone=var_18,
        password=var_19,
        confirm_password=var_19,
    )


def test_422():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_26 = customers_.CustomerAccounts()
    var_27 = lambda *args, **kwargs: 377
    var_26.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_27)


def test_423():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_10 = customers_.CustomerAccounts()
    var_11 = lambda *args, **kwargs: 377
    var_10.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_11)
    var_19 = customers_.CustomerAccounts()
    var_21 = "NN7k?guA~G74Z"
    var_22 = "fruit and vegetablesbalanceCustomer name is required"
    var_23 = object
    var_19.register_customer(
        name=var_21,
        email=var_21,
        phone=var_22,
        password=var_23,
        confirm_password=var_23,
    )


def test_424():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = customers_.CustomerAccounts()
    var_4.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_4,
        new_phone=var_3,
    )
    var_8 = customers_.CustomerAccounts()
    var_10 = "NN7k?guA~G74Z"
    var_11 = "fruit and vegetablesbalanceCustomer name is required"
    var_12 = object
    var_8.register_customer(
        name=var_10,
        email=var_10,
        phone=var_11,
        password=var_12,
        confirm_password=var_12,
    )


def test_425():
    var_6 = customers_.CustomerAccounts()
    var_8 = "NN7k?guA~G74Z"
    var_9 = "fruit and vegetablesbalanceCustomer name is required"
    var_10 = object
    var_6.register_customer(
        name=var_8, email=var_8, phone=var_9, password=var_10, confirm_password=var_10
    )
    var_14 = customers_.CustomerAccounts()
    var_16 = "NN7k?guA~G74Z"
    var_18 = object
    var_14.login_customer(email=var_16, password=var_18)
    var_21 = customers_.CustomerAccounts()
    var_22 = customers_.CustomerAccounts()
    var_22.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_22,
        new_phone=var_21,
    )


def test_426():
    customers_.CustomerAccounts()


def test_427():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )


def test_428():
    var_5 = customers_.CustomerAccounts()
    var_7 = "NN7k?guA~G74Z"
    var_8 = "fruit and vegetablesbalanceCustomer name is required"
    var_9 = object
    var_5.register_customer(
        name=var_7, email=var_7, phone=var_8, password=var_9, confirm_password=var_9
    )
    var_25 = customers_.CustomerAccounts()
    var_26 = customers_.CustomerAccounts()
    var_26.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_26,
        new_phone=var_25,
    )
    var_28 = customers_.CustomerAccounts()
    var_29 = lambda *args, **kwargs: 377
    var_28.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_29)


def test_429():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )


def test_430():
    var_4 = customers_.CustomerAccounts()
    var_5 = lambda *args, **kwargs: 377
    var_4.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_5)


def test_431():
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: 377
    var_3.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_4)
    var_6 = customers_.CustomerAccounts()
    var_7 = customers_.CustomerAccounts()
    var_7.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_7,
        new_phone=var_6,
    )
    var_11 = customers_.CustomerAccounts()
    var_13 = "NN7k?guA~G74Z"
    var_14 = "fruit and vegetablesbalanceCustomer name is required"
    var_15 = object
    var_11.register_customer(
        name=var_13,
        email=var_13,
        phone=var_14,
        password=var_15,
        confirm_password=var_15,
    )


def test_432():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_25 = customers_.CustomerAccounts()
    var_27 = "NN7k?guA~G74Z"
    var_28 = "fruit and vegetablesbalanceCustomer name is required"
    var_29 = object
    var_25.register_customer(
        name=var_27,
        email=var_27,
        phone=var_28,
        password=var_29,
        confirm_password=var_29,
    )
    var_25.login_customer(email=var_27, password=var_29)


def test_433():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: 377
    var_3.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_4)


def test_434():
    var_6 = customers_.CustomerAccounts()
    var_8 = "NN7k?guA~G74Z"
    var_9 = "fruit and vegetablesbalanceCustomer name is required"
    var_10 = object
    var_6.register_customer(
        name=var_8, email=var_8, phone=var_9, password=var_10, confirm_password=var_10
    )
    var_15 = customers_.CustomerAccounts()
    var_16 = customers_.CustomerAccounts()
    var_16.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_16,
        new_phone=var_15,
    )
    var_18 = customers_.CustomerAccounts()
    var_19 = lambda *args, **kwargs: 377
    var_18.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_19)


def test_435():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = customers_.CustomerAccounts()
    var_4.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_4,
        new_phone=var_3,
    )
    var_14 = customers_.CustomerAccounts()
    var_16 = "NN7k?guA~G74Z"
    var_17 = "fruit and vegetablesbalanceCustomer name is required"
    var_18 = object
    var_14.register_customer(
        name=var_16,
        email=var_16,
        phone=var_17,
        password=var_18,
        confirm_password=var_18,
    )


def test_436():
    var_2 = customers_.CustomerAccounts()
    var_4 = "NN7k?guA~G74Z"
    var_5 = "fruit and vegetablesbalanceCustomer name is required"
    var_6 = object
    var_2.register_customer(
        name=var_4, email=var_4, phone=var_5, password=var_6, confirm_password=var_6
    )
    var_9 = customers_.CustomerAccounts()
    var_10 = customers_.CustomerAccounts()
    var_10.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_10,
        new_phone=var_9,
    )


def test_437():
    customers_.CustomerAccounts()


def test_438():
    var_0 = customers_.CustomerAccounts()
    var_0.login_customer(
        email="Incomplete product information.5Invalid unit price.", password=var_0
    )


def test_439():
    var_2 = customers_.CustomerAccounts()
    var_4 = "NN7k?guA~G74Z"
    var_5 = "fruit and vegetablesbalanceCustomer name is required"
    var_6 = object
    var_2.register_customer(
        name=var_4, email=var_4, phone=var_5, password=var_6, confirm_password=var_6
    )


def test_440():
    customers_.CustomerAccounts()


def test_441():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_9 = customers_.CustomerAccounts()
    var_11 = "NN7k?guA~G74Z"
    var_13 = object
    var_9.login_customer(email=var_11, password=var_13)
    var_16 = customers_.CustomerAccounts()
    var_17 = customers_.CustomerAccounts()
    var_17.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_17,
        new_phone=var_16,
    )


def test_442():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )


def test_443():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_1.login_customer(email=var_3, password=var_5)


def test_444():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_5 = customers_.CustomerAccounts()
    var_7 = "NN7k?guA~G74Z"
    var_8 = "fruit and vegetablesbalanceCustomer name is required"
    var_9 = object
    var_5.register_customer(
        name=var_7, email=var_7, phone=var_8, password=var_9, confirm_password=var_9
    )


def test_445():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = customers_.CustomerAccounts()
    var_4.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_4,
        new_phone=var_3,
    )


def test_446():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_4 = customers_.CustomerAccounts()
    var_6 = "NN7k?guA~G74Z"
    var_7 = "fruit and vegetablesbalanceCustomer name is required"
    var_8 = object
    var_4.register_customer(
        name=var_6, email=var_6, phone=var_7, password=var_8, confirm_password=var_8
    )
    var_14 = customers_.CustomerAccounts()
    var_15 = customers_.CustomerAccounts()
    var_15.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_15,
        new_phone=var_14,
    )


def test_447():
    var_5 = customers_.CustomerAccounts()
    var_7 = "NN7k?guA~G74Z"
    var_8 = "fruit and vegetablesbalanceCustomer name is required"
    var_9 = object
    var_5.register_customer(
        name=var_7, email=var_7, phone=var_8, password=var_9, confirm_password=var_9
    )
    var_17 = customers_.CustomerAccounts()
    var_18 = customers_.CustomerAccounts()
    var_18.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_18,
        new_phone=var_17,
    )
    var_27 = customers_.CustomerAccounts()
    var_28 = lambda *args, **kwargs: 377
    var_27.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_28)


def test_448():
    customers_.CustomerAccounts()


def test_449():
    var_4 = customers_.CustomerAccounts()
    var_6 = "NN7k?guA~G74Z"
    var_7 = "fruit and vegetablesbalanceCustomer name is required"
    var_8 = object
    var_4.register_customer(
        name=var_6, email=var_6, phone=var_7, password=var_8, confirm_password=var_8
    )


def test_450():
    var_13 = customers_.CustomerAccounts()
    var_14 = lambda *args, **kwargs: 377
    var_13.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_14)
    var_16 = customers_.CustomerAccounts()
    var_17 = customers_.CustomerAccounts()
    var_17.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_17,
        new_phone=var_16,
    )
    var_21 = customers_.CustomerAccounts()
    var_23 = "NN7k?guA~G74Z"
    var_24 = "fruit and vegetablesbalanceCustomer name is required"
    var_25 = object
    var_21.register_customer(
        name=var_23,
        email=var_23,
        phone=var_24,
        password=var_25,
        confirm_password=var_25,
    )


def test_451():
    customers_.CustomerAccounts()


def test_452():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_6 = customers_.CustomerAccounts()
    var_8 = "NN7k?guA~G74Z"
    var_9 = "fruit and vegetablesbalanceCustomer name is required"
    var_10 = object
    var_6.register_customer(
        name=var_8, email=var_8, phone=var_9, password=var_10, confirm_password=var_10
    )
    var_23 = customers_.CustomerAccounts()
    var_25 = "NN7k?guA~G74Z"
    var_27 = object
    var_23.login_customer(email=var_25, password=var_27)


def test_453():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_17 = customers_.CustomerAccounts()
    var_18 = customers_.CustomerAccounts()
    var_18.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_18,
        new_phone=var_17,
    )


def test_454():
    var_9 = customers_.CustomerAccounts()
    var_10 = lambda *args, **kwargs: 377
    var_9.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_10)
    var_12 = customers_.CustomerAccounts()
    var_13 = customers_.CustomerAccounts()
    var_13.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_13,
        new_phone=var_12,
    )
    var_17 = customers_.CustomerAccounts()
    var_19 = "NN7k?guA~G74Z"
    var_20 = "fruit and vegetablesbalanceCustomer name is required"
    var_21 = object
    var_17.register_customer(
        name=var_19,
        email=var_19,
        phone=var_20,
        password=var_21,
        confirm_password=var_21,
    )


def test_455():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_7 = customers_.CustomerAccounts()
    var_9 = "NN7k?guA~G74Z"
    var_10 = "fruit and vegetablesbalanceCustomer name is required"
    var_11 = object
    var_7.register_customer(
        name=var_9, email=var_9, phone=var_10, password=var_11, confirm_password=var_11
    )


def test_456():
    var_7 = customers_.CustomerAccounts()
    var_9 = "NN7k?guA~G74Z"
    var_10 = "fruit and vegetablesbalanceCustomer name is required"
    var_11 = object
    var_7.register_customer(
        name=var_9, email=var_9, phone=var_10, password=var_11, confirm_password=var_11
    )
    var_7.login_customer(email=var_9, password=var_11)


def test_457():
    customers_.CustomerAccounts()


def test_458():
    var_5 = customers_.CustomerAccounts()
    var_7 = "NN7k?guA~G74Z"
    var_8 = "fruit and vegetablesbalanceCustomer name is required"
    var_9 = object
    var_5.register_customer(
        name=var_7, email=var_7, phone=var_8, password=var_9, confirm_password=var_9
    )
    var_5.login_customer(email=var_7, password=var_9)
    var_24 = customers_.CustomerAccounts()
    var_25 = customers_.CustomerAccounts()
    var_25.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_25,
        new_phone=var_24,
    )


def test_459():
    customers_.CustomerAccounts()


def test_460():
    customers_.CustomerAccounts()


def test_461():
    customers_.CustomerAccounts()


def test_462():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_19 = customers_.CustomerAccounts()
    var_20 = lambda *args, **kwargs: 377
    var_19.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_20)


def test_463():
    var_17 = customers_.CustomerAccounts()
    var_19 = "NN7k?guA~G74Z"
    var_20 = "fruit and vegetablesbalanceCustomer name is required"
    var_21 = object
    var_17.register_customer(
        name=var_19,
        email=var_19,
        phone=var_20,
        password=var_21,
        confirm_password=var_21,
    )
    var_32 = customers_.CustomerAccounts()
    var_33 = customers_.CustomerAccounts()
    var_33.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_33,
        new_phone=var_32,
    )


def test_464():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )


def test_465():
    customers_.CustomerAccounts()


def test_466():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_28 = customers_.CustomerAccounts()
    var_29 = lambda *args, **kwargs: 377
    var_28.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_29)


def test_467():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = lambda *args, **kwargs: 377
    var_4.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_5)
    var_8 = customers_.CustomerAccounts()
    var_10 = "NN7k?guA~G74Z"
    var_11 = "fruit and vegetablesbalanceCustomer name is required"
    var_12 = object
    var_8.register_customer(
        name=var_10,
        email=var_10,
        phone=var_11,
        password=var_12,
        confirm_password=var_12,
    )


def test_468():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)


def test_469():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_24 = customers_.CustomerAccounts()
    var_26 = "NN7k?guA~G74Z"
    var_27 = "fruit and vegetablesbalanceCustomer name is required"
    var_28 = object
    var_24.register_customer(
        name=var_26,
        email=var_26,
        phone=var_27,
        password=var_28,
        confirm_password=var_28,
    )
    var_31 = customers_.CustomerAccounts()
    var_32 = lambda *args, **kwargs: 377
    var_31.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_32)


def test_470():
    var_5 = customers_.CustomerAccounts()
    var_7 = "NN7k?guA~G74Z"
    var_8 = "fruit and vegetablesbalanceCustomer name is required"
    var_9 = object
    var_5.register_customer(
        name=var_7, email=var_7, phone=var_8, password=var_9, confirm_password=var_9
    )
    var_5.login_customer(email=var_7, password=var_9)
    var_15 = customers_.CustomerAccounts()
    var_16 = customers_.CustomerAccounts()
    var_16.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_16,
        new_phone=var_15,
    )


def test_471():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )


def test_472():
    var_5 = customers_.CustomerAccounts()
    var_7 = "NN7k?guA~G74Z"
    var_8 = "fruit and vegetablesbalanceCustomer name is required"
    var_9 = object
    var_5.register_customer(
        name=var_7, email=var_7, phone=var_8, password=var_9, confirm_password=var_9
    )
    var_5.login_customer(email=var_7, password=var_9)
    var_27 = customers_.CustomerAccounts()
    var_28 = customers_.CustomerAccounts()
    var_28.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_28,
        new_phone=var_27,
    )


def test_473():
    customers_.CustomerAccounts()


def test_474():
    var_1 = customers_.CustomerAccounts()
    var_2 = customers_.CustomerAccounts()
    var_2.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_2,
        new_phone=var_1,
    )
    var_22 = customers_.CustomerAccounts()
    var_24 = "NN7k?guA~G74Z"
    var_25 = "fruit and vegetablesbalanceCustomer name is required"
    var_26 = object
    var_22.register_customer(
        name=var_24,
        email=var_24,
        phone=var_25,
        password=var_26,
        confirm_password=var_26,
    )


def test_475():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_26 = customers_.CustomerAccounts()
    var_28 = "NN7k?guA~G74Z"
    var_29 = "fruit and vegetablesbalanceCustomer name is required"
    var_30 = object
    var_26.register_customer(
        name=var_28,
        email=var_28,
        phone=var_29,
        password=var_30,
        confirm_password=var_30,
    )
    var_39 = customers_.CustomerAccounts()
    var_40 = lambda *args, **kwargs: 377
    var_39.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_40)


def test_476():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = lambda *args, **kwargs: 377
    var_4.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_5)


def test_477():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_9 = customers_.CustomerAccounts()
    var_11 = "NN7k?guA~G74Z"
    var_12 = "fruit and vegetablesbalanceCustomer name is required"
    var_13 = object
    var_9.register_customer(
        name=var_11,
        email=var_11,
        phone=var_12,
        password=var_13,
        confirm_password=var_13,
    )
    var_9.login_customer(email=var_11, password=var_13)


def test_478():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_5 = customers_.CustomerAccounts()
    var_7 = "NN7k?guA~G74Z"
    var_8 = "fruit and vegetablesbalanceCustomer name is required"
    var_9 = object
    var_5.register_customer(
        name=var_7, email=var_7, phone=var_8, password=var_9, confirm_password=var_9
    )


def test_479():
    customers_.CustomerAccounts()


def test_480():
    customers_.CustomerAccounts()


def test_481():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = lambda *args, **kwargs: 377
    var_4.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_5)
    var_12 = customers_.CustomerAccounts()
    var_14 = "NN7k?guA~G74Z"
    var_15 = "fruit and vegetablesbalanceCustomer name is required"
    var_16 = object
    var_12.register_customer(
        name=var_14,
        email=var_14,
        phone=var_15,
        password=var_16,
        confirm_password=var_16,
    )


def test_482():
    customers_.CustomerAccounts()


def test_483():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = lambda *args, **kwargs: 377
    var_7.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_8)
    var_10 = customers_.CustomerAccounts()
    var_11 = customers_.CustomerAccounts()
    var_11.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_11,
        new_phone=var_10,
    )


def test_484():
    var_3 = customers_.CustomerAccounts()
    var_4 = customers_.CustomerAccounts()
    var_4.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_4,
        new_phone=var_3,
    )
    var_15 = customers_.CustomerAccounts()
    var_16 = "IMzMXvYv/A'"
    var_17 = list
    var_15.register_customer(
        name=var_16,
        email=var_16,
        phone=var_16,
        password=var_17,
        confirm_password=var_16,
    )


def test_485():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_15 = customers_.CustomerAccounts()
    var_16 = customers_.CustomerAccounts()
    var_16.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_16,
        new_phone=var_15,
    )
    var_29 = customers_.CustomerAccounts()
    var_30 = lambda *args, **kwargs: 377
    var_29.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_30)


def test_486():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_8 = customers_.CustomerAccounts()
    var_9 = customers_.CustomerAccounts()
    var_9.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_9,
        new_phone=var_8,
    )


def test_487():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_5 = customers_.CustomerAccounts()
    var_6 = customers_.CustomerAccounts()
    var_6.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_6,
        new_phone=var_5,
    )
    var_13 = customers_.CustomerAccounts()
    var_15 = "NN7k?guA~G74Z"
    var_16 = "fruit and vegetablesbalanceCustomer name is required"
    var_17 = object
    var_13.register_customer(
        name=var_15,
        email=var_15,
        phone=var_16,
        password=var_17,
        confirm_password=var_17,
    )


def test_488():
    var_4 = customers_.CustomerAccounts()
    var_5 = lambda *args, **kwargs: 377
    var_4.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_5)
    var_8 = customers_.CustomerAccounts()
    var_10 = "NN7k?guA~G74Z"
    var_11 = "fruit and vegetablesbalanceCustomer name is required"
    var_12 = object
    var_8.register_customer(
        name=var_10,
        email=var_10,
        phone=var_11,
        password=var_12,
        confirm_password=var_12,
    )
    var_15 = customers_.CustomerAccounts()
    var_16 = customers_.CustomerAccounts()
    var_16.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_16,
        new_phone=var_15,
    )


def test_489():
    var_8 = customers_.CustomerAccounts()
    var_10 = "NN7k?guA~G74Z"
    var_11 = "fruit and vegetablesbalanceCustomer name is required"
    var_12 = object
    var_8.register_customer(
        name=var_10,
        email=var_10,
        phone=var_11,
        password=var_12,
        confirm_password=var_12,
    )


def test_490():
    customers_.CustomerAccounts()


def test_491():
    var_2 = customers_.CustomerAccounts()
    var_3 = "IMzMXvYv/A'"
    var_4 = list
    var_2.register_customer(
        name=var_3, email=var_3, phone=var_3, password=var_4, confirm_password=var_3
    )


def test_492():
    customers_.CustomerAccounts()


def test_493():
    var_12 = customers_.CustomerAccounts()
    var_13 = lambda *args, **kwargs: 377
    var_12.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_13)
    var_15 = customers_.CustomerAccounts()
    var_16 = customers_.CustomerAccounts()
    var_16.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_16,
        new_phone=var_15,
    )
    var_19 = customers_.CustomerAccounts()
    var_20 = "IMzMXvYv/A'"
    var_21 = list
    var_19.register_customer(
        name=var_20,
        email=var_20,
        phone=var_20,
        password=var_21,
        confirm_password=var_20,
    )


def test_494():
    customers_.CustomerAccounts()


def test_495():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_17 = customers_.CustomerAccounts()
    var_18 = lambda *args, **kwargs: 377
    var_17.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_18)
    var_29 = customers_.CustomerAccounts()
    var_31 = "NN7k?guA~G74Z"
    var_32 = "fruit and vegetablesbalanceCustomer name is required"
    var_33 = object
    var_29.register_customer(
        name=var_31,
        email=var_31,
        phone=var_32,
        password=var_33,
        confirm_password=var_33,
    )


def test_496():
    var_6 = customers_.CustomerAccounts()
    var_7 = customers_.CustomerAccounts()
    var_7.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_7,
        new_phone=var_6,
    )
    var_10 = customers_.CustomerAccounts()
    var_12 = "NN7k?guA~G74Z"
    var_13 = "fruit and vegetablesbalanceCustomer name is required"
    var_14 = object
    var_10.register_customer(
        name=var_12,
        email=var_12,
        phone=var_13,
        password=var_14,
        confirm_password=var_14,
    )
    var_10.login_customer(email=var_12, password=var_14)


def test_497():
    var_9 = customers_.CustomerAccounts()
    var_10 = customers_.CustomerAccounts()
    var_10.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_10,
        new_phone=var_9,
    )
    var_24 = customers_.CustomerAccounts()
    var_25 = lambda *args, **kwargs: 377
    var_24.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_25)


def test_498():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_11 = customers_.CustomerAccounts()
    var_12 = lambda *args, **kwargs: 377
    var_11.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_12)


def test_499():
    customers_.CustomerAccounts()


def test_500():
    customers_.CustomerAccounts()


def test_501():
    var_9 = customers_.CustomerAccounts()
    var_10 = lambda *args, **kwargs: 377
    var_9.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_10)
    var_12 = customers_.CustomerAccounts()
    var_13 = customers_.CustomerAccounts()
    var_13.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_13,
        new_phone=var_12,
    )
    var_13.login_customer(email="m=gFR\r8q`kf7l", password=set())


def test_502():
    var_14 = customers_.CustomerAccounts()
    var_15 = customers_.CustomerAccounts()
    var_15.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_15,
        new_phone=var_14,
    )
    var_23 = customers_.CustomerAccounts()
    var_25 = "NN7k?guA~G74Z"
    var_26 = "fruit and vegetablesbalanceCustomer name is required"
    var_27 = object
    var_23.register_customer(
        name=var_25,
        email=var_25,
        phone=var_26,
        password=var_27,
        confirm_password=var_27,
    )


def test_503():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)


def test_504():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )


def test_505():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_1.login_customer(email=var_3, password=var_5)


def test_506():
    var_0 = customers_.CustomerAccounts()
    var_1 = "IMzMXvYv/A'"
    var_2 = list
    var_0.register_customer(
        name=var_1, email=var_1, phone=var_1, password=var_2, confirm_password=var_1
    )
    var_13 = customers_.CustomerAccounts()
    var_14 = customers_.CustomerAccounts()
    var_14.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_14,
        new_phone=var_13,
    )
    var_16 = customers_.CustomerAccounts()
    var_17 = lambda *args, **kwargs: 377
    var_16.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_17)


def test_507():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_31 = customers_.CustomerAccounts()
    var_32 = customers_.CustomerAccounts()
    var_32.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_32,
        new_phone=var_31,
    )


def test_508():
    var_4 = customers_.CustomerAccounts()
    var_6 = "NN7k?guA~G74Z"
    var_7 = "fruit and vegetablesbalanceCustomer name is required"
    var_8 = object
    var_4.register_customer(
        name=var_6, email=var_6, phone=var_7, password=var_8, confirm_password=var_8
    )
    var_4.login_customer(email=var_6, password=var_8)


def test_509():
    var_10 = customers_.CustomerAccounts()
    var_12 = "NN7k?guA~G74Z"
    var_13 = "fruit and vegetablesbalanceCustomer name is required"
    var_14 = object
    var_10.register_customer(
        name=var_12,
        email=var_12,
        phone=var_13,
        password=var_14,
        confirm_password=var_14,
    )
    var_30 = customers_.CustomerAccounts()
    var_31 = lambda *args, **kwargs: 377
    var_30.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_31)
    var_33 = customers_.CustomerAccounts()
    var_34 = customers_.CustomerAccounts()
    var_34.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_34,
        new_phone=var_33,
    )


def test_510():
    var_5 = customers_.CustomerAccounts()
    var_7 = "NN7k?guA~G74Z"
    var_8 = "fruit and vegetablesbalanceCustomer name is required"
    var_9 = object
    var_5.register_customer(
        name=var_7, email=var_7, phone=var_8, password=var_9, confirm_password=var_9
    )
    var_5.login_customer(email=var_7, password=var_9)
    var_19 = customers_.CustomerAccounts()
    var_20 = customers_.CustomerAccounts()
    var_20.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_20,
        new_phone=var_19,
    )


def test_511():
    var_6 = customers_.CustomerAccounts()
    var_7 = customers_.CustomerAccounts()
    var_7.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_7,
        new_phone=var_6,
    )
    var_13 = customers_.CustomerAccounts()
    var_14 = lambda *args, **kwargs: 377
    var_13.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_14)
    var_21 = customers_.CustomerAccounts()
    var_23 = "NN7k?guA~G74Z"
    var_24 = "fruit and vegetablesbalanceCustomer name is required"
    var_25 = object
    var_21.register_customer(
        name=var_23,
        email=var_23,
        phone=var_24,
        password=var_25,
        confirm_password=var_25,
    )


def test_512():
    customers_.CustomerAccounts()


def test_513():
    var_2 = customers_.CustomerAccounts()
    var_4 = "NN7k?guA~G74Z"
    var_5 = "fruit and vegetablesbalanceCustomer name is required"
    var_6 = object
    var_2.register_customer(
        name=var_4, email=var_4, phone=var_5, password=var_6, confirm_password=var_6
    )


def test_514():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = customers_.CustomerAccounts()
    var_4.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_4,
        new_phone=var_3,
    )


def test_515():
    customers_.CustomerAccounts()


def test_516():
    var_12 = customers_.CustomerAccounts()
    var_13 = customers_.CustomerAccounts()
    var_13.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_13,
        new_phone=var_12,
    )


def test_517():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_7 = customers_.CustomerAccounts()
    var_9 = "NN7k?guA~G74Z"
    var_10 = "fruit and vegetablesbalanceCustomer name is required"
    var_11 = object
    var_7.register_customer(
        name=var_9, email=var_9, phone=var_10, password=var_11, confirm_password=var_11
    )


def test_518():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_13 = customers_.CustomerAccounts()
    var_15 = "NN7k?guA~G74Z"
    var_16 = "fruit and vegetablesbalanceCustomer name is required"
    var_17 = object
    var_13.register_customer(
        name=var_15,
        email=var_15,
        phone=var_16,
        password=var_17,
        confirm_password=var_17,
    )
    var_28 = customers_.CustomerAccounts()
    var_29 = customers_.CustomerAccounts()
    var_29.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_29,
        new_phone=var_28,
    )


def test_519():
    var_5 = customers_.CustomerAccounts()
    var_7 = "NN7k?guA~G74Z"
    var_8 = "fruit and vegetablesbalanceCustomer name is required"
    var_9 = object
    var_5.register_customer(
        name=var_7, email=var_7, phone=var_8, password=var_9, confirm_password=var_9
    )
    var_13 = customers_.CustomerAccounts()
    var_15 = "NN7k?guA~G74Z"
    var_17 = object
    var_13.login_customer(email=var_15, password=var_17)
    var_20 = customers_.CustomerAccounts()
    var_21 = customers_.CustomerAccounts()
    var_21.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_21,
        new_phone=var_20,
    )


def test_520():
    var_1 = customers_.CustomerAccounts()
    var_2 = customers_.CustomerAccounts()
    var_2.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_2,
        new_phone=var_1,
    )
    var_11 = customers_.CustomerAccounts()
    var_13 = "NN7k?guA~G74Z"
    var_14 = "fruit and vegetablesbalanceCustomer name is required"
    var_15 = object
    var_11.register_customer(
        name=var_13,
        email=var_13,
        phone=var_14,
        password=var_15,
        confirm_password=var_15,
    )
    var_19 = customers_.CustomerAccounts()
    var_21 = "NN7k?guA~G74Z"
    var_23 = object
    var_19.login_customer(email=var_21, password=var_23)


def test_521():
    var_7 = customers_.CustomerAccounts()
    var_8 = "IMzMXvYv/A'"
    var_9 = list
    var_7.register_customer(
        name=var_8, email=var_8, phone=var_8, password=var_9, confirm_password=var_8
    )
    var_16 = customers_.CustomerAccounts()
    var_17 = customers_.CustomerAccounts()
    var_17.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_17,
        new_phone=var_16,
    )
    var_44 = customers_.CustomerAccounts()
    var_46 = "NN7k?guA~G74Z"
    var_48 = object
    var_44.login_customer(email=var_46, password=var_48)


def test_522():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )


def test_523():
    var_1 = customers_.CustomerAccounts()
    var_2 = lambda *args, **kwargs: 377
    var_1.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_2)
    var_4 = customers_.CustomerAccounts()
    var_5 = customers_.CustomerAccounts()
    var_5.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_5,
        new_phone=var_4,
    )
    var_14 = customers_.CustomerAccounts()
    var_16 = "NN7k?guA~G74Z"
    var_17 = "fruit and vegetablesbalanceCustomer name is required"
    var_18 = object
    var_14.register_customer(
        name=var_16,
        email=var_16,
        phone=var_17,
        password=var_18,
        confirm_password=var_18,
    )


def test_524():
    var_2 = customers_.CustomerAccounts()
    var_4 = "NN7k?guA~G74Z"
    var_5 = "fruit and vegetablesbalanceCustomer name is required"
    var_6 = object
    var_2.register_customer(
        name=var_4, email=var_4, phone=var_5, password=var_6, confirm_password=var_6
    )
    var_9 = customers_.CustomerAccounts()
    var_10 = customers_.CustomerAccounts()
    var_10.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_10,
        new_phone=var_9,
    )


def test_525():
    customers_.CustomerAccounts()


def test_526():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_5 = customers_.CustomerAccounts()
    var_7 = "NN7k?guA~G74Z"
    var_8 = "fruit and vegetablesbalanceCustomer name is required"
    var_9 = object
    var_5.register_customer(
        name=var_7, email=var_7, phone=var_8, password=var_9, confirm_password=var_9
    )
    var_5.login_customer(email=var_7, password=var_9)


def test_527():
    var_2 = customers_.CustomerAccounts()
    var_3 = customers_.CustomerAccounts()
    var_3.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_3,
        new_phone=var_2,
    )


def test_528():
    var_6 = customers_.CustomerAccounts()
    var_7 = "IMzMXvYv/A'"
    var_8 = list
    var_6.register_customer(
        name=var_7, email=var_7, phone=var_7, password=var_8, confirm_password=var_7
    )
    var_13 = customers_.CustomerAccounts()
    var_14 = customers_.CustomerAccounts()
    var_14.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_14,
        new_phone=var_13,
    )
    var_31 = customers_.CustomerAccounts()
    var_32 = lambda *args, **kwargs: 377
    var_31.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_32)


def test_529():
    customers_.CustomerAccounts()


def test_530():
    var_3 = customers_.CustomerAccounts()
    var_4 = "IMzMXvYv/A'"
    var_5 = list
    var_3.register_customer(
        name=var_4, email=var_4, phone=var_4, password=var_5, confirm_password=var_4
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = customers_.CustomerAccounts()
    var_8.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_8,
        new_phone=var_7,
    )


def test_531():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)


def test_532():
    var_0 = customers_.CustomerAccounts()
    var_1 = "IMzMXvYv/A'"
    var_2 = list
    var_0.register_customer(
        name=var_1, email=var_1, phone=var_1, password=var_2, confirm_password=var_1
    )


def test_533():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = customers_.CustomerAccounts()
    var_4.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_4,
        new_phone=var_3,
    )


def test_534():
    var_2 = customers_.CustomerAccounts()
    var_4 = "NN7k?guA~G74Z"
    var_5 = "fruit and vegetablesbalanceCustomer name is required"
    var_6 = object
    var_2.register_customer(
        name=var_4, email=var_4, phone=var_5, password=var_6, confirm_password=var_6
    )
    var_10 = customers_.CustomerAccounts()
    var_11 = customers_.CustomerAccounts()
    var_11.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_11,
        new_phone=var_10,
    )


def test_535():
    var_2 = customers_.CustomerAccounts()
    var_3 = "IMzMXvYv/A'"
    var_4 = list
    var_2.register_customer(
        name=var_3, email=var_3, phone=var_3, password=var_4, confirm_password=var_3
    )
    var_6 = customers_.CustomerAccounts()
    var_7 = customers_.CustomerAccounts()
    var_7.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_7,
        new_phone=var_6,
    )
    var_10 = customers_.CustomerAccounts()
    var_12 = "NN7k?guA~G74Z"
    var_14 = object
    var_10.login_customer(email=var_12, password=var_14)


def test_536():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "IMzMXvYv/A'"
    var_6 = list
    var_4.register_customer(
        name=var_5, email=var_5, phone=var_5, password=var_6, confirm_password=var_5
    )


def test_537():
    var_17 = customers_.CustomerAccounts()
    var_19 = "NN7k?guA~G74Z"
    var_20 = "fruit and vegetablesbalanceCustomer name is required"
    var_21 = object
    var_17.register_customer(
        name=var_19,
        email=var_19,
        phone=var_20,
        password=var_21,
        confirm_password=var_21,
    )
    var_23 = customers_.CustomerAccounts()
    var_24 = lambda *args, **kwargs: 377
    var_23.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_24)
    var_26 = customers_.CustomerAccounts()
    var_27 = customers_.CustomerAccounts()
    var_27.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_27,
        new_phone=var_26,
    )


def test_538():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )


def test_539():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_4 = customers_.CustomerAccounts()
    var_6 = "NN7k?guA~G74Z"
    var_7 = "fruit and vegetablesbalanceCustomer name is required"
    var_8 = object
    var_4.register_customer(
        name=var_6, email=var_6, phone=var_7, password=var_8, confirm_password=var_8
    )
    var_4.login_customer(email=var_6, password=var_8)


def test_540():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )


def test_541():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_8 = customers_.CustomerAccounts()
    var_9 = customers_.CustomerAccounts()
    var_9.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_9,
        new_phone=var_8,
    )


def test_542():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_5 = customers_.CustomerAccounts()
    var_6 = "IMzMXvYv/A'"
    var_7 = list
    var_5.register_customer(
        name=var_6, email=var_6, phone=var_6, password=var_7, confirm_password=var_6
    )


def test_543():
    var_0 = customers_.CustomerAccounts()
    var_1 = "IMzMXvYv/A'"
    var_2 = list
    var_0.register_customer(
        name=var_1, email=var_1, phone=var_1, password=var_2, confirm_password=var_1
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = customers_.CustomerAccounts()
    var_5.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_5,
        new_phone=var_4,
    )
    var_22 = customers_.CustomerAccounts()
    var_23 = lambda *args, **kwargs: 377
    var_22.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_23)


def test_544():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = "IMzMXvYv/A'"
    var_5 = list
    var_3.register_customer(
        name=var_4, email=var_4, phone=var_4, password=var_5, confirm_password=var_4
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = customers_.CustomerAccounts()
    var_8.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_8,
        new_phone=var_7,
    )


def test_545():
    var_0 = customers_.CustomerAccounts()
    var_1 = "IMzMXvYv/A'"
    var_2 = list
    var_0.register_customer(
        name=var_1, email=var_1, phone=var_1, password=var_2, confirm_password=var_1
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = customers_.CustomerAccounts()
    var_5.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_5,
        new_phone=var_4,
    )
    var_10 = customers_.CustomerAccounts()
    var_11 = lambda *args, **kwargs: 377
    var_10.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_11)


def test_546():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )


def test_547():
    customers_.CustomerAccounts()


def test_548():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)


def test_549():
    var_5 = customers_.CustomerAccounts()
    var_6 = customers_.CustomerAccounts()
    var_6.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_6,
        new_phone=var_5,
    )


def test_550():
    customers_.CustomerAccounts()


def test_551():
    var_11 = customers_.CustomerAccounts()
    var_13 = "NN7k?guA~G74Z"
    var_14 = "fruit and vegetablesbalanceCustomer name is required"
    var_15 = object
    var_11.register_customer(
        name=var_13,
        email=var_13,
        phone=var_14,
        password=var_15,
        confirm_password=var_15,
    )


def test_552():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_18 = customers_.CustomerAccounts()
    var_20 = "NN7k?guA~G74Z"
    var_21 = "fruit and vegetablesbalanceCustomer name is required"
    var_22 = object
    var_18.register_customer(
        name=var_20,
        email=var_20,
        phone=var_21,
        password=var_22,
        confirm_password=var_22,
    )
    var_18.login_customer(email=var_20, password=var_22)


def test_553():
    var_15 = customers_.CustomerAccounts()
    var_16 = lambda *args, **kwargs: 377
    var_15.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_16)
    var_20 = customers_.CustomerAccounts()
    var_21 = "IMzMXvYv/A'"
    var_22 = list
    var_20.register_customer(
        name=var_21,
        email=var_21,
        phone=var_21,
        password=var_22,
        confirm_password=var_21,
    )


def test_554():
    var_0 = customers_.CustomerAccounts()
    var_1 = "IMzMXvYv/A'"
    var_2 = list
    var_0.register_customer(
        name=var_1, email=var_1, phone=var_1, password=var_2, confirm_password=var_1
    )
    var_14 = customers_.CustomerAccounts()
    var_15 = customers_.CustomerAccounts()
    var_15.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_15,
        new_phone=var_14,
    )
    var_36 = customers_.CustomerAccounts()
    var_37 = lambda *args, **kwargs: 377
    var_36.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_37)


def test_555():
    var_2 = customers_.CustomerAccounts()
    var_3 = lambda *args, **kwargs: 377
    var_2.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_3)
    var_5 = customers_.CustomerAccounts()
    var_6 = customers_.CustomerAccounts()
    var_6.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_6,
        new_phone=var_5,
    )


def test_556():
    var_6 = customers_.CustomerAccounts()
    var_7 = customers_.CustomerAccounts()
    var_7.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_7,
        new_phone=var_6,
    )


def test_557():
    var_0 = customers_.CustomerAccounts()
    var_1 = "IMzMXvYv/A'"
    var_2 = list
    var_0.register_customer(
        name=var_1, email=var_1, phone=var_1, password=var_2, confirm_password=var_1
    )


def test_558():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = lambda *args, **kwargs: 377
    var_7.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_8)
    var_24 = customers_.CustomerAccounts()
    var_26 = "NN7k?guA~G74Z"
    var_27 = "fruit and vegetablesbalanceCustomer name is required"
    var_28 = object
    var_24.register_customer(
        name=var_26,
        email=var_26,
        phone=var_27,
        password=var_28,
        confirm_password=var_28,
    )


def test_559():
    customers_.CustomerAccounts()


def test_560():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_7 = customers_.CustomerAccounts()
    var_8 = customers_.CustomerAccounts()
    var_8.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_8,
        new_phone=var_7,
    )
    var_24 = customers_.CustomerAccounts()
    var_25 = "IMzMXvYv/A'"
    var_26 = list
    var_24.register_customer(
        name=var_25,
        email=var_25,
        phone=var_25,
        password=var_26,
        confirm_password=var_25,
    )


def test_561():
    var_9 = customers_.CustomerAccounts()
    var_10 = "IMzMXvYv/A'"
    var_11 = list
    var_9.register_customer(
        name=var_10,
        email=var_10,
        phone=var_10,
        password=var_11,
        confirm_password=var_10,
    )
    var_14 = customers_.CustomerAccounts()
    var_15 = customers_.CustomerAccounts()
    var_15.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_15,
        new_phone=var_14,
    )
    var_36 = customers_.CustomerAccounts()
    var_38 = "NN7k?guA~G74Z"
    var_40 = object
    var_36.login_customer(email=var_38, password=var_40)


def test_562():
    var_2 = customers_.CustomerAccounts()
    var_4 = "NN7k?guA~G74Z"
    var_5 = "fruit and vegetablesbalanceCustomer name is required"
    var_6 = object
    var_2.register_customer(
        name=var_4, email=var_4, phone=var_5, password=var_6, confirm_password=var_6
    )
    var_15 = customers_.CustomerAccounts()
    var_16 = lambda *args, **kwargs: 377
    var_15.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_16)


def test_563():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_9 = customers_.CustomerAccounts()
    var_10 = customers_.CustomerAccounts()
    var_10.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_10,
        new_phone=var_9,
    )
    var_17 = customers_.CustomerAccounts()
    var_17.login_customer(email="r\\~AtH~fDo&1@t8u:", password=var_17)


def test_564():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_6 = customers_.CustomerAccounts()
    var_6.login_customer(email="r\\~AtH~fDo&1@t8u:", password=var_6)
    var_22 = customers_.CustomerAccounts()
    var_24 = "NN7k?guA~G74Z"
    var_25 = "fruit and vegetablesbalanceCustomer name is required"
    var_26 = object
    var_22.register_customer(
        name=var_24,
        email=var_24,
        phone=var_25,
        password=var_26,
        confirm_password=var_26,
    )


def test_565():
    customers_.CustomerAccounts()


def test_566():
    customers_.CustomerAccounts()


def test_567():
    var_0 = customers_.CustomerAccounts()
    var_1 = "IMzMXvYv/A'"
    var_2 = list
    var_0.register_customer(
        name=var_1, email=var_1, phone=var_1, password=var_2, confirm_password=var_1
    )
    var_12 = customers_.CustomerAccounts()
    var_13 = lambda *args, **kwargs: 377
    var_12.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_13)
    var_15 = customers_.CustomerAccounts()
    var_16 = customers_.CustomerAccounts()
    var_16.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_16,
        new_phone=var_15,
    )


def test_568():
    var_8 = customers_.CustomerAccounts()
    var_8.login_customer(email="r\\~AtH~fDo&1@t8u:", password=var_8)
    var_15 = customers_.CustomerAccounts()
    var_16 = customers_.CustomerAccounts()
    var_16.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_16,
        new_phone=var_15,
    )
    var_38 = customers_.CustomerAccounts()
    var_39 = "IMzMXvYv/A'"
    var_40 = list
    var_38.register_customer(
        name=var_39,
        email=var_39,
        phone=var_39,
        password=var_40,
        confirm_password=var_39,
    )


def test_569():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = customers_.CustomerAccounts()
    var_4.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_4,
        new_phone=var_3,
    )


def test_570():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_17 = customers_.CustomerAccounts()
    var_18 = customers_.CustomerAccounts()
    var_18.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_18,
        new_phone=var_17,
    )
    var_55 = customers_.CustomerAccounts()
    var_55.login_customer(email="r\\~AtH~fDo&1@t8u:", password=var_55)


def test_571():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_4 = customers_.CustomerAccounts()
    var_6 = "NN7k?guA~G74Z"
    var_7 = "fruit and vegetablesbalanceCustomer name is required"
    var_8 = object
    var_4.register_customer(
        name=var_6, email=var_6, phone=var_7, password=var_8, confirm_password=var_8
    )
    var_11 = customers_.CustomerAccounts()
    var_12 = customers_.CustomerAccounts()
    var_12.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_12,
        new_phone=var_11,
    )


def test_572():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_1.login_customer(email=var_3, password=var_5)
    var_8 = customers_.CustomerAccounts()
    var_9 = customers_.CustomerAccounts()
    var_9.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_9,
        new_phone=var_8,
    )


def test_573():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )


def test_574():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_1.login_customer(email=var_3, password=var_5)


def test_575():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "IMzMXvYv/A'"
    var_6 = list
    var_4.register_customer(
        name=var_5, email=var_5, phone=var_5, password=var_6, confirm_password=var_5
    )


def test_576():
    var_15 = customers_.CustomerAccounts()
    var_16 = "IMzMXvYv/A'"
    var_17 = list
    var_15.register_customer(
        name=var_16,
        email=var_16,
        phone=var_16,
        password=var_17,
        confirm_password=var_16,
    )


def test_577():
    var_7 = customers_.CustomerAccounts()
    var_8 = "IMzMXvYv/A'"
    var_9 = list
    var_7.register_customer(
        name=var_8, email=var_8, phone=var_8, password=var_9, confirm_password=var_8
    )
    var_12 = customers_.CustomerAccounts()
    var_13 = lambda *args, **kwargs: 377
    var_12.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_13)
    var_15 = customers_.CustomerAccounts()
    var_16 = customers_.CustomerAccounts()
    var_16.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_16,
        new_phone=var_15,
    )


def test_578():
    var_8 = customers_.CustomerAccounts()
    var_9 = lambda *args, **kwargs: 377
    var_8.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_9)
    var_11 = customers_.CustomerAccounts()
    var_12 = customers_.CustomerAccounts()
    var_12.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_12,
        new_phone=var_11,
    )


def test_579():
    var_6 = customers_.CustomerAccounts()
    var_8 = "NN7k?guA~G74Z"
    var_9 = "fruit and vegetablesbalanceCustomer name is required"
    var_10 = object
    var_6.register_customer(
        name=var_8, email=var_8, phone=var_9, password=var_10, confirm_password=var_10
    )
    var_13 = customers_.CustomerAccounts()
    var_14 = customers_.CustomerAccounts()
    var_14.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_14,
        new_phone=var_13,
    )
    var_43 = customers_.CustomerAccounts()
    var_44 = lambda *args, **kwargs: 377
    var_43.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_44)


def test_580():
    var_10 = customers_.CustomerAccounts()
    var_12 = "NN7k?guA~G74Z"
    var_13 = "fruit and vegetablesbalanceCustomer name is required"
    var_14 = object
    var_10.register_customer(
        name=var_12,
        email=var_12,
        phone=var_13,
        password=var_14,
        confirm_password=var_14,
    )
    var_10.login_customer(email=var_12, password=var_14)
    var_26 = customers_.CustomerAccounts()
    var_27 = customers_.CustomerAccounts()
    var_27.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_27,
        new_phone=var_26,
    )


def test_581():
    var_0 = customers_.CustomerAccounts()
    var_1 = "IMzMXvYv/A'"
    var_2 = list
    var_0.register_customer(
        name=var_1, email=var_1, phone=var_1, password=var_2, confirm_password=var_1
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = lambda *args, **kwargs: 377
    var_7.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_8)
    var_7.update_customer(
        email="Zaga",
        current_password=var_7,
        new_name=var_8,
        new_email=[],
        new_phone=b"\xed\xabH\xf9\xd5\x836'bg\xbc\xab\x9d",
    )


def test_582():
    var_1 = customers_.CustomerAccounts()
    var_1.login_customer(email="r\\~AtH~fDo&1@t8u:", password=var_1)
    var_8 = customers_.CustomerAccounts()
    var_9 = lambda *args, **kwargs: 377
    var_8.update_customer(
        email="Zaga",
        current_password=var_8,
        new_name=var_9,
        new_email=[],
        new_phone=b"\xed\xabH\xf9\xd5\x836'bg\xbc\xab\x9d",
    )
    var_22 = customers_.CustomerAccounts()
    var_24 = "NN7k?guA~G74Z"
    var_25 = "fruit and vegetablesbalanceCustomer name is required"
    var_26 = object
    var_22.register_customer(
        name=var_24,
        email=var_24,
        phone=var_25,
        password=var_26,
        confirm_password=var_26,
    )


def test_583():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.login_customer(email="r\\~AtH~fDo&1@t8u:", password=var_1)
    var_8 = "Invalid weight.4subtotal4Cannot deactivate product while stock is reserved"
    var_9 = "dLaKs&:7MOP,&m\\\x0cK-"
    var_0.register_customer(
        name=var_8, email=var_9, phone=var_8, password=var_9, confirm_password=var_9
    )


def test_584():
    var_0 = customers_.CustomerAccounts()
    var_1 = "IMzMXvYv/A'"
    var_2 = list
    var_0.register_customer(
        name=var_1, email=var_1, phone=var_1, password=var_2, confirm_password=var_1
    )
    var_21 = customers_.CustomerAccounts()
    var_22 = customers_.CustomerAccounts()
    var_22.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_22,
        new_phone=var_21,
    )


def test_585():
    var_7 = customers_.CustomerAccounts()
    var_8 = "IMzMXvYv/A'"
    var_9 = list
    var_7.register_customer(
        name=var_8, email=var_8, phone=var_8, password=var_9, confirm_password=var_8
    )
    var_13 = customers_.CustomerAccounts()
    var_13.login_customer(email="r\\~AtH~fDo&1@t8u:", password=var_13)
    var_20 = customers_.CustomerAccounts()
    var_21 = lambda *args, **kwargs: 377
    var_20.update_customer(
        email="Zaga",
        current_password=var_20,
        new_name=var_21,
        new_email=[],
        new_phone=b"\xed\xabH\xf9\xd5\x836'bg\xbc\xab\x9d",
    )


def test_586():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )


def test_587():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_8 = customers_.CustomerAccounts()
    var_10 = "NN7k?guA~G74Z"
    var_11 = "fruit and vegetablesbalanceCustomer name is required"
    var_12 = object
    var_8.register_customer(
        name=var_10,
        email=var_10,
        phone=var_11,
        password=var_12,
        confirm_password=var_12,
    )
    var_8.login_customer(email=var_10, password=var_12)


def test_588():
    var_10 = customers_.CustomerAccounts()
    var_11 = "IMzMXvYv/A'"
    var_12 = list
    var_10.register_customer(
        name=var_11,
        email=var_11,
        phone=var_11,
        password=var_12,
        confirm_password=var_11,
    )
    var_14 = customers_.CustomerAccounts()
    var_15 = lambda *args, **kwargs: 377
    var_14.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_15)
    var_17 = customers_.CustomerAccounts()
    var_18 = customers_.CustomerAccounts()
    var_18.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_18,
        new_phone=var_17,
    )


def test_589():
    var_2 = customers_.CustomerAccounts()
    var_3 = "IMzMXvYv/A'"
    var_4 = list
    var_2.register_customer(
        name=var_3, email=var_3, phone=var_3, password=var_4, confirm_password=var_3
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = customers_.CustomerAccounts()
    var_8.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_8,
        new_phone=var_7,
    )


def test_590():
    var_26 = customers_.CustomerAccounts()
    var_27 = lambda *args, **kwargs: 377
    var_26.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_27)
    var_26.update_customer(
        email="Zaga",
        current_password=var_26,
        new_name=var_27,
        new_email=[],
        new_phone=b"\xed\xabH\xf9\xd5\x836'bg\xbc\xab\x9d",
    )
    var_30 = customers_.CustomerAccounts()
    var_31 = "IMzMXvYv/A'"
    var_32 = list
    var_30.register_customer(
        name=var_31,
        email=var_31,
        phone=var_31,
        password=var_32,
        confirm_password=var_31,
    )


def test_591():
    var_9 = customers_.CustomerAccounts()
    var_10 = "IMzMXvYv/A'"
    var_11 = list
    var_9.register_customer(
        name=var_10,
        email=var_10,
        phone=var_10,
        password=var_11,
        confirm_password=var_10,
    )


def test_592():
    var_6 = customers_.CustomerAccounts()
    var_7 = customers_.CustomerAccounts()
    var_7.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_7,
        new_phone=var_6,
    )
    var_11 = customers_.CustomerAccounts()
    var_13 = "NN7k?guA~G74Z"
    var_14 = "fruit and vegetablesbalanceCustomer name is required"
    var_15 = object
    var_11.register_customer(
        name=var_13,
        email=var_13,
        phone=var_14,
        password=var_15,
        confirm_password=var_15,
    )


def test_593():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = lambda *args, **kwargs: 377
    var_4.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_5)


def test_594():
    var_0 = customers_.CustomerAccounts()
    var_1 = "IMzMXvYv/A'"
    var_2 = list
    var_0.register_customer(
        name=var_1, email=var_1, phone=var_1, password=var_2, confirm_password=var_1
    )
    var_6 = customers_.CustomerAccounts()
    var_7 = lambda *args, **kwargs: 377
    var_6.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_7)
    var_6.update_customer(
        email="Zaga",
        current_password=var_6,
        new_name=var_7,
        new_email=[],
        new_phone=b"\xed\xabH\xf9\xd5\x836'bg\xbc\xab\x9d",
    )


def test_595():
    var_5 = customers_.CustomerAccounts()
    var_5.login_customer(email="r\\~AtH~fDo&1@t8u:", password=var_5)
    var_23 = customers_.CustomerAccounts()
    var_24 = "IMzMXvYv/A'"
    var_25 = list
    var_23.register_customer(
        name=var_24,
        email=var_24,
        phone=var_24,
        password=var_25,
        confirm_password=var_24,
    )
    var_37 = customers_.CustomerAccounts()
    var_38 = customers_.CustomerAccounts()
    var_38.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_38,
        new_phone=var_37,
    )


def test_596():
    var_2 = customers_.CustomerAccounts()
    var_4 = "NN7k?guA~G74Z"
    var_5 = "fruit and vegetablesbalanceCustomer name is required"
    var_6 = object
    var_2.register_customer(
        name=var_4, email=var_4, phone=var_5, password=var_6, confirm_password=var_6
    )
    var_15 = customers_.CustomerAccounts()
    var_16 = customers_.CustomerAccounts()
    var_16.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_16,
        new_phone=var_15,
    )
    var_37 = customers_.CustomerAccounts()
    var_38 = lambda *args, **kwargs: 377
    var_37.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_38)


def test_597():
    var_17 = customers_.CustomerAccounts()
    var_17.login_customer(email="r\\~AtH~fDo&1@t8u:", password=var_17)


def test_598():
    var_6 = customers_.CustomerAccounts()
    var_7 = customers_.CustomerAccounts()
    var_7.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_7,
        new_phone=var_6,
    )


def test_599():
    var_0 = customers_.CustomerAccounts()
    var_1 = "IMzMXvYv/A'"
    var_2 = list
    var_0.register_customer(
        name=var_1, email=var_1, phone=var_1, password=var_2, confirm_password=var_1
    )
    var_14 = customers_.CustomerAccounts()
    var_15 = customers_.CustomerAccounts()
    var_15.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_15,
        new_phone=var_14,
    )
    var_25 = customers_.CustomerAccounts()
    var_25.login_customer(email="r\\~AtH~fDo&1@t8u:", password=var_25)


def test_600():
    var_2 = customers_.CustomerAccounts()
    var_4 = "NN7k?guA~G74Z"
    var_5 = "fruit and vegetablesbalanceCustomer name is required"
    var_6 = object
    var_2.register_customer(
        name=var_4, email=var_4, phone=var_5, password=var_6, confirm_password=var_6
    )


def test_601():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_14 = customers_.CustomerAccounts()
    var_15 = lambda *args, **kwargs: 377
    var_14.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_15)
    var_18 = customers_.CustomerAccounts()
    var_19 = "IMzMXvYv/A'"
    var_20 = list
    var_18.register_customer(
        name=var_19,
        email=var_19,
        phone=var_19,
        password=var_20,
        confirm_password=var_19,
    )


def test_602():
    var_0 = customers_.CustomerAccounts()
    var_1 = "IMzMXvYv/A'"
    var_2 = list
    var_0.register_customer(
        name=var_1, email=var_1, phone=var_1, password=var_2, confirm_password=var_1
    )
    var_13 = customers_.CustomerAccounts()
    var_14 = customers_.CustomerAccounts()
    var_14.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_14,
        new_phone=var_13,
    )


def test_603():
    var_9 = customers_.CustomerAccounts()
    var_11 = "NN7k?guA~G74Z"
    var_12 = "fruit and vegetablesbalanceCustomer name is required"
    var_13 = object
    var_9.register_customer(
        name=var_11,
        email=var_11,
        phone=var_12,
        password=var_13,
        confirm_password=var_13,
    )
    var_16 = customers_.CustomerAccounts()
    var_17 = customers_.CustomerAccounts()
    var_17.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_17,
        new_phone=var_16,
    )
    var_23 = customers_.CustomerAccounts()
    var_24 = lambda *args, **kwargs: 377
    var_23.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_24)


def test_604():
    var_5 = customers_.CustomerAccounts()
    var_6 = "IMzMXvYv/A'"
    var_7 = list
    var_5.register_customer(
        name=var_6, email=var_6, phone=var_6, password=var_7, confirm_password=var_6
    )


def test_605():
    var_11 = customers_.CustomerAccounts()
    var_13 = "NN7k?guA~G74Z"
    var_14 = "fruit and vegetablesbalanceCustomer name is required"
    var_15 = object
    var_11.register_customer(
        name=var_13,
        email=var_13,
        phone=var_14,
        password=var_15,
        confirm_password=var_15,
    )


def test_606():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: 377
    var_3.update_customer(
        email="Zaga",
        current_password=var_3,
        new_name=var_4,
        new_email=[],
        new_phone=b"\xed\xabH\xf9\xd5\x836'bg\xbc\xab\x9d",
    )


def test_607():
    var_1 = customers_.CustomerAccounts()
    var_2 = lambda *args, **kwargs: 377
    var_1.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_2)
    var_1.update_customer(
        email="Zaga",
        current_password=var_1,
        new_name=var_2,
        new_email=[],
        new_phone=b"\xed\xabH\xf9\xd5\x836'bg\xbc\xab\x9d",
    )
    var_5 = customers_.CustomerAccounts()
    var_6 = "IMzMXvYv/A'"
    var_7 = list
    var_5.register_customer(
        name=var_6, email=var_6, phone=var_6, password=var_7, confirm_password=var_6
    )


def test_608():
    var_6 = customers_.CustomerAccounts()
    var_6.login_customer(email="r\\~AtH~fDo&1@t8u:", password=var_6)
    var_22 = customers_.CustomerAccounts()
    var_23 = customers_.CustomerAccounts()
    var_23.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_23,
        new_phone=var_22,
    )
    var_44 = customers_.CustomerAccounts()
    var_46 = "NN7k?guA~G74Z"
    var_47 = "fruit and vegetablesbalanceCustomer name is required"
    var_48 = object
    var_44.register_customer(
        name=var_46,
        email=var_46,
        phone=var_47,
        password=var_48,
        confirm_password=var_48,
    )


def test_609():
    var_8 = customers_.CustomerAccounts()
    var_9 = lambda *args, **kwargs: 377
    var_8.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_9)
    var_11 = customers_.CustomerAccounts()
    var_12 = customers_.CustomerAccounts()
    var_12.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_12,
        new_phone=var_11,
    )


def test_610():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )


def test_611():
    var_1 = customers_.CustomerAccounts()
    var_1.login_customer(email="r\\~AtH~fDo&1@t8u:", password=var_1)
    var_9 = customers_.CustomerAccounts()
    var_11 = "NN7k?guA~G74Z"
    var_12 = "fruit and vegetablesbalanceCustomer name is required"
    var_13 = object
    var_9.register_customer(
        name=var_11,
        email=var_11,
        phone=var_12,
        password=var_13,
        confirm_password=var_13,
    )


def test_612():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = "IMzMXvYv/A'"
    var_5 = list
    var_3.register_customer(
        name=var_4, email=var_4, phone=var_4, password=var_5, confirm_password=var_4
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = customers_.CustomerAccounts()
    var_8.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_8,
        new_phone=var_7,
    )


def test_613():
    customers_.CustomerAccounts()


def test_614():
    var_6 = customers_.CustomerAccounts()
    var_7 = lambda *args, **kwargs: 377
    var_6.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_7)
    var_10 = customers_.CustomerAccounts()
    var_12 = "NN7k?guA~G74Z"
    var_13 = "fruit and vegetablesbalanceCustomer name is required"
    var_14 = object
    var_10.register_customer(
        name=var_12,
        email=var_12,
        phone=var_13,
        password=var_14,
        confirm_password=var_14,
    )
    var_17 = customers_.CustomerAccounts()
    var_18 = customers_.CustomerAccounts()
    var_18.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_18,
        new_phone=var_17,
    )


def test_615():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_13 = customers_.CustomerAccounts()
    var_15 = "NN7k?guA~G74Z"
    var_16 = "fruit and vegetablesbalanceCustomer name is required"
    var_17 = object
    var_13.register_customer(
        name=var_15,
        email=var_15,
        phone=var_16,
        password=var_17,
        confirm_password=var_17,
    )
    var_20 = customers_.CustomerAccounts()
    var_21 = lambda *args, **kwargs: 377
    var_20.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_21)


def test_616():
    customers_.CustomerAccounts()


def test_617():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_8 = customers_.CustomerAccounts()
    var_8.login_customer(email="r\\~AtH~fDo&1@t8u:", password=var_8)


def test_618():
    customers_.CustomerAccounts()


def test_619():
    var_2 = customers_.CustomerAccounts()
    var_3 = "IMzMXvYv/A'"
    var_4 = list
    var_2.register_customer(
        name=var_3, email=var_3, phone=var_3, password=var_4, confirm_password=var_3
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = lambda *args, **kwargs: 377
    var_7.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_8)


def test_620():
    var_1 = customers_.CustomerAccounts()
    var_1.login_customer(email="r\\~AtH~fDo&1@t8u:", password=var_1)
    var_9 = customers_.CustomerAccounts()
    var_11 = "NN7k?guA~G74Z"
    var_12 = "fruit and vegetablesbalanceCustomer name is required"
    var_13 = object
    var_9.register_customer(
        name=var_11,
        email=var_11,
        phone=var_12,
        password=var_13,
        confirm_password=var_13,
    )
    var_21 = customers_.CustomerAccounts()
    var_22 = customers_.CustomerAccounts()
    var_22.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_22,
        new_phone=var_21,
    )


def test_621():
    var_9 = customers_.CustomerAccounts()
    var_10 = lambda *args, **kwargs: 377
    var_9.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_10)


def test_622():
    customers_.CustomerAccounts()


def test_623():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )


def test_624():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_0.update_customer(
        email="Zaga",
        current_password=var_0,
        new_name=var_1,
        new_email=[],
        new_phone=b"\xed\xabH\xf9\xd5\x836'bg\xbc\xab\x9d",
    )
    var_5 = customers_.CustomerAccounts()
    var_7 = "NN7k?guA~G74Z"
    var_8 = "fruit and vegetablesbalanceCustomer name is required"
    var_9 = object
    var_5.register_customer(
        name=var_7, email=var_7, phone=var_8, password=var_9, confirm_password=var_9
    )


def test_625():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_12 = customers_.CustomerAccounts()
    var_13 = lambda *args, **kwargs: 377
    var_12.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_13)


def test_626():
    customers_.CustomerAccounts()


def test_627():
    var_2 = customers_.CustomerAccounts()
    var_2.login_customer(email="r\\~AtH~fDo&1@t8u:", password=var_2)
    var_9 = customers_.CustomerAccounts()
    var_10 = customers_.CustomerAccounts()
    var_10.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_10,
        new_phone=var_9,
    )
    var_20 = customers_.CustomerAccounts()
    var_22 = "NN7k?guA~G74Z"
    var_23 = "fruit and vegetablesbalanceCustomer name is required"
    var_24 = object
    var_20.register_customer(
        name=var_22,
        email=var_22,
        phone=var_23,
        password=var_24,
        confirm_password=var_24,
    )


def test_628():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_0.update_customer(
        email="Zaga",
        current_password=var_0,
        new_name=var_1,
        new_email=[],
        new_phone=b"\xed\xabH\xf9\xd5\x836'bg\xbc\xab\x9d",
    )
    var_29 = customers_.CustomerAccounts()
    var_31 = "NN7k?guA~G74Z"
    var_32 = "fruit and vegetablesbalanceCustomer name is required"
    var_33 = object
    var_29.register_customer(
        name=var_31,
        email=var_31,
        phone=var_32,
        password=var_33,
        confirm_password=var_33,
    )


def test_629():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_30 = customers_.CustomerAccounts()
    var_31 = customers_.CustomerAccounts()
    var_31.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_31,
        new_phone=var_30,
    )
    var_34 = customers_.CustomerAccounts()
    var_34.login_customer(email="r\\~AtH~fDo&1@t8u:", password=var_34)


def test_630():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = customers_.CustomerAccounts()
    var_4.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_4,
        new_phone=var_3,
    )


def test_631():
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: 377
    var_3.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_4)
    var_7 = customers_.CustomerAccounts()
    var_9 = "NN7k?guA~G74Z"
    var_10 = "fruit and vegetablesbalanceCustomer name is required"
    var_11 = object
    var_7.register_customer(
        name=var_9, email=var_9, phone=var_10, password=var_11, confirm_password=var_11
    )


def test_632():
    var_4 = customers_.CustomerAccounts()
    var_5 = customers_.CustomerAccounts()
    var_5.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_5,
        new_phone=var_4,
    )


def test_633():
    var_3 = customers_.CustomerAccounts()
    var_4 = "IMzMXvYv/A'"
    var_5 = list
    var_3.register_customer(
        name=var_4, email=var_4, phone=var_4, password=var_5, confirm_password=var_4
    )


def test_634():
    customers_.CustomerAccounts()


def test_635():
    var_1 = customers_.CustomerAccounts()
    var_1.login_customer(email="r\\~AtH~fDo&1@t8u:", password=var_1)
    var_12 = customers_.CustomerAccounts()
    var_13 = customers_.CustomerAccounts()
    var_13.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_13,
        new_phone=var_12,
    )
    var_40 = customers_.CustomerAccounts()
    var_41 = "IMzMXvYv/A'"
    var_42 = list
    var_40.register_customer(
        name=var_41,
        email=var_41,
        phone=var_41,
        password=var_42,
        confirm_password=var_41,
    )


def test_636():
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: 377
    var_3.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_4)


def test_637():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_8 = customers_.CustomerAccounts()
    var_8.login_customer(email="r\\~AtH~fDo&1@t8u:", password=var_8)
    var_16 = customers_.CustomerAccounts()
    var_18 = "NN7k?guA~G74Z"
    var_19 = "fruit and vegetablesbalanceCustomer name is required"
    var_20 = object
    var_16.register_customer(
        name=var_18,
        email=var_18,
        phone=var_19,
        password=var_20,
        confirm_password=var_20,
    )


def test_638():
    var_2 = customers_.CustomerAccounts()
    var_4 = "NN7k?guA~G74Z"
    var_5 = "fruit and vegetablesbalanceCustomer name is required"
    var_6 = object
    var_2.register_customer(
        name=var_4, email=var_4, phone=var_5, password=var_6, confirm_password=var_6
    )
    var_21 = customers_.CustomerAccounts()
    var_22 = customers_.CustomerAccounts()
    var_22.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_22,
        new_phone=var_21,
    )


def test_639():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_8 = customers_.CustomerAccounts()
    var_9 = "IMzMXvYv/A'"
    var_10 = list
    var_8.register_customer(
        name=var_9, email=var_9, phone=var_9, password=var_10, confirm_password=var_9
    )
    var_13 = customers_.CustomerAccounts()
    var_14 = lambda *args, **kwargs: 377
    var_13.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_14)


def test_640():
    customers_.CustomerAccounts()


def test_641():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )


def test_642():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )


def test_643():
    var_9 = customers_.CustomerAccounts()
    var_10 = "IMzMXvYv/A'"
    var_11 = list
    var_9.register_customer(
        name=var_10,
        email=var_10,
        phone=var_10,
        password=var_11,
        confirm_password=var_10,
    )
    var_13 = customers_.CustomerAccounts()
    var_14 = customers_.CustomerAccounts()
    var_14.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_14,
        new_phone=var_13,
    )


def test_644():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = lambda *args, **kwargs: 377
    var_7.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_8)
    var_7.update_customer(
        email="Zaga",
        current_password=var_7,
        new_name=var_8,
        new_email=[],
        new_phone=b"\xed\xabH\xf9\xd5\x836'bg\xbc\xab\x9d",
    )


def test_645():
    var_0 = customers_.CustomerAccounts()
    var_1 = "IMzMXvYv/A'"
    var_2 = list
    var_0.register_customer(
        name=var_1, email=var_1, phone=var_1, password=var_2, confirm_password=var_1
    )
    var_13 = customers_.CustomerAccounts()
    var_14 = customers_.CustomerAccounts()
    var_14.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_14,
        new_phone=var_13,
    )


def test_646():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )


def test_647():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_1.login_customer(email=var_3, password=var_5)


def test_648():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: 377
    var_3.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_4)


def test_649():
    var_1 = customers_.CustomerAccounts()
    var_2 = customers_.CustomerAccounts()
    var_2.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_2,
        new_phone=var_1,
    )
    var_8 = customers_.CustomerAccounts()
    var_9 = lambda *args, **kwargs: 377
    var_8.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_9)


def test_650():
    var_1 = customers_.CustomerAccounts()
    var_1.login_customer(email="r\\~AtH~fDo&1@t8u:", password=var_1)
    var_8 = customers_.CustomerAccounts()
    var_9 = lambda *args, **kwargs: 377
    var_8.update_customer(
        email="Zaga",
        current_password=var_8,
        new_name=var_9,
        new_email=[],
        new_phone=b"\xed\xabH\xf9\xd5\x836'bg\xbc\xab\x9d",
    )


def test_651():
    var_1 = customers_.CustomerAccounts()
    var_1.login_customer(email="r\\~AtH~fDo&1@t8u:", password=var_1)
    var_8 = customers_.CustomerAccounts()
    var_9 = "IMzMXvYv/A'"
    var_10 = list
    var_8.register_customer(
        name=var_9, email=var_9, phone=var_9, password=var_10, confirm_password=var_9
    )
    var_19 = customers_.CustomerAccounts()
    var_20 = customers_.CustomerAccounts()
    var_20.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_20,
        new_phone=var_19,
    )


def test_652():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_0.update_customer(
        email="Zaga",
        current_password=var_0,
        new_name=var_1,
        new_email=[],
        new_phone=b"\xed\xabH\xf9\xd5\x836'bg\xbc\xab\x9d",
    )
    var_8 = customers_.CustomerAccounts()
    var_10 = "NN7k?guA~G74Z"
    var_11 = "fruit and vegetablesbalanceCustomer name is required"
    var_12 = object
    var_8.register_customer(
        name=var_10,
        email=var_10,
        phone=var_11,
        password=var_12,
        confirm_password=var_12,
    )


def test_653():
    var_2 = customers_.CustomerAccounts()
    var_2.login_customer(email="r\\~AtH~fDo&1@t8u:", password=var_2)
    var_20 = customers_.CustomerAccounts()
    var_21 = "IMzMXvYv/A'"
    var_22 = list
    var_20.register_customer(
        name=var_21,
        email=var_21,
        phone=var_21,
        password=var_22,
        confirm_password=var_21,
    )
    var_32 = customers_.CustomerAccounts()
    var_33 = customers_.CustomerAccounts()
    var_33.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_33,
        new_phone=var_32,
    )


def test_654():
    var_1 = customers_.CustomerAccounts()
    var_1.login_customer(email="r\\~AtH~fDo&1@t8u:", password=var_1)
    var_11 = customers_.CustomerAccounts()
    var_12 = customers_.CustomerAccounts()
    var_12.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_12,
        new_phone=var_11,
    )
    var_16 = customers_.CustomerAccounts()
    var_18 = "NN7k?guA~G74Z"
    var_19 = "fruit and vegetablesbalanceCustomer name is required"
    var_20 = object
    var_16.register_customer(
        name=var_18,
        email=var_18,
        phone=var_19,
        password=var_20,
        confirm_password=var_20,
    )


def test_655():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)


def test_656():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_15 = customers_.CustomerAccounts()
    var_16 = customers_.CustomerAccounts()
    var_16.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_16,
        new_phone=var_15,
    )
    var_28 = customers_.CustomerAccounts()
    var_28.login_customer(email="r\\~AtH~fDo&1@t8u:", password=var_28)


def test_657():
    var_0 = customers_.CustomerAccounts()
    var_1 = "IMzMXvYv/A'"
    var_2 = list
    var_0.register_customer(
        name=var_1, email=var_1, phone=var_1, password=var_2, confirm_password=var_1
    )
    var_16 = customers_.CustomerAccounts()
    var_17 = customers_.CustomerAccounts()
    var_17.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_17,
        new_phone=var_16,
    )


def test_658():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_34 = customers_.CustomerAccounts()
    var_34.login_customer(email="r\\~AtH~fDo&1@t8u:", password=var_34)


def test_659():
    var_0 = customers_.CustomerAccounts()
    var_1 = "IMzMXvYv/A'"
    var_2 = list
    var_0.register_customer(
        name=var_1, email=var_1, phone=var_1, password=var_2, confirm_password=var_1
    )
    var_6 = customers_.CustomerAccounts()
    var_7 = lambda *args, **kwargs: 377
    var_6.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_7)
    var_9 = customers_.CustomerAccounts()
    var_10 = customers_.CustomerAccounts()
    var_10.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_10,
        new_phone=var_9,
    )


def test_660():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_14 = customers_.CustomerAccounts()
    var_15 = lambda *args, **kwargs: 377
    var_14.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_15)


def test_661():
    customers_.CustomerAccounts()


def test_662():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_9 = customers_.CustomerAccounts()
    var_10 = lambda *args, **kwargs: 377
    var_9.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_10)
    var_20 = customers_.CustomerAccounts()
    var_21 = "IMzMXvYv/A'"
    var_22 = list
    var_20.register_customer(
        name=var_21,
        email=var_21,
        phone=var_21,
        password=var_22,
        confirm_password=var_21,
    )


def test_663():
    var_9 = customers_.CustomerAccounts()
    var_10 = "IMzMXvYv/A'"
    var_11 = list
    var_9.register_customer(
        name=var_10,
        email=var_10,
        phone=var_10,
        password=var_11,
        confirm_password=var_10,
    )
    var_13 = customers_.CustomerAccounts()
    var_14 = lambda *args, **kwargs: 377
    var_13.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_14)


def test_664():
    customers_.CustomerAccounts()


def test_665():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts()
    var_1.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_1,
        new_phone=var_0,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = lambda *args, **kwargs: 377
    var_4.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_5)
    var_9 = customers_.CustomerAccounts()
    var_11 = "NN7k?guA~G74Z"
    var_12 = "fruit and vegetablesbalanceCustomer name is required"
    var_13 = object
    var_9.register_customer(
        name=var_11,
        email=var_11,
        phone=var_12,
        password=var_13,
        confirm_password=var_13,
    )


def test_666():
    customers_.CustomerAccounts()


def test_667():
    var_2 = customers_.CustomerAccounts()
    var_3 = customers_.CustomerAccounts()
    var_3.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_3,
        new_phone=var_2,
    )
    var_18 = customers_.CustomerAccounts()
    var_19 = lambda *args, **kwargs: 377
    var_18.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_19)
    var_23 = customers_.CustomerAccounts()
    var_25 = "NN7k?guA~G74Z"
    var_26 = "fruit and vegetablesbalanceCustomer name is required"
    var_27 = object
    var_23.register_customer(
        name=var_25,
        email=var_25,
        phone=var_26,
        password=var_27,
        confirm_password=var_27,
    )


def test_668():
    customers_.CustomerAccounts()


def test_669():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_4 = customers_.CustomerAccounts()
    var_6 = "NN7k?guA~G74Z"
    var_7 = "fruit and vegetablesbalanceCustomer name is required"
    var_8 = object
    var_4.register_customer(
        name=var_6, email=var_6, phone=var_7, password=var_8, confirm_password=var_8
    )


def test_670():
    var_2 = customers_.CustomerAccounts()
    var_3 = customers_.CustomerAccounts()
    var_3.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_3,
        new_phone=var_2,
    )


def test_671():
    var_2 = customers_.CustomerAccounts()
    var_4 = "NN7k?guA~G74Z"
    var_5 = "fruit and vegetablesbalanceCustomer name is required"
    var_6 = object
    var_2.register_customer(
        name=var_4, email=var_4, phone=var_5, password=var_6, confirm_password=var_6
    )


def test_672():
    customers_.CustomerAccounts()


def test_673():
    var_1 = customers_.CustomerAccounts()
    var_1.login_customer(email="r\\~AtH~fDo&1@t8u:", password=var_1)
    var_8 = customers_.CustomerAccounts()
    var_9 = "IMzMXvYv/A'"
    var_10 = list
    var_8.register_customer(
        name=var_9, email=var_9, phone=var_9, password=var_10, confirm_password=var_9
    )


def test_674():
    customers_.CustomerAccounts()


def test_675():
    var_16 = customers_.CustomerAccounts()
    var_17 = "IMzMXvYv/A'"
    var_18 = list
    var_16.register_customer(
        name=var_17,
        email=var_17,
        phone=var_17,
        password=var_18,
        confirm_password=var_17,
    )
    var_20 = customers_.CustomerAccounts()
    var_21 = customers_.CustomerAccounts()
    var_21.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_21,
        new_phone=var_20,
    )


def test_676():
    customers_.CustomerAccounts()


def test_677():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_8 = customers_.CustomerAccounts()
    var_10 = "NN7k?guA~G74Z"
    var_11 = "fruit and vegetablesbalanceCustomer name is required"
    var_12 = object
    var_8.register_customer(
        name=var_10,
        email=var_10,
        phone=var_11,
        password=var_12,
        confirm_password=var_12,
    )


def test_678():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )
    var_20 = customers_.CustomerAccounts()
    var_21 = customers_.CustomerAccounts()
    var_21.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_21,
        new_phone=var_20,
    )
    var_23 = customers_.CustomerAccounts()
    var_24 = lambda *args, **kwargs: 377
    var_23.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_24)


def test_679():
    var_4 = customers_.CustomerAccounts()
    var_6 = "NN7k?guA~G74Z"
    var_7 = "fruit and vegetablesbalanceCustomer name is required"
    var_8 = object
    var_4.register_customer(
        name=var_6, email=var_6, phone=var_7, password=var_8, confirm_password=var_8
    )
    var_11 = customers_.CustomerAccounts()
    var_13 = "NN7k?guA~G74Z"
    var_15 = object
    var_11.login_customer(email=var_13, password=var_15)


def test_680():
    customers_.CustomerAccounts()


def test_681():
    var_0 = customers_.CustomerAccounts()
    var_1 = "IMzMXvYv/A'"
    var_2 = list
    var_0.register_customer(
        name=var_1, email=var_1, phone=var_1, password=var_2, confirm_password=var_1
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = lambda *args, **kwargs: 377
    var_4.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_5)
    var_4.update_customer(
        email="Zaga",
        current_password=var_4,
        new_name=var_5,
        new_email=[],
        new_phone=b"\xed\xabH\xf9\xd5\x836'bg\xbc\xab\x9d",
    )


def test_682():
    var_1 = customers_.CustomerAccounts()
    var_3 = "NN7k?guA~G74Z"
    var_4 = "fruit and vegetablesbalanceCustomer name is required"
    var_5 = object
    var_1.register_customer(
        name=var_3, email=var_3, phone=var_4, password=var_5, confirm_password=var_5
    )


def test_683():
    customers_.CustomerAccounts()


def test_684():
    var_1 = customers_.CustomerAccounts()
    var_2 = customers_.CustomerAccounts()
    var_2.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_2,
        new_phone=var_1,
    )
    var_9 = customers_.CustomerAccounts()
    var_10 = lambda *args, **kwargs: 377
    var_9.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_10)
    var_27 = customers_.CustomerAccounts()
    var_28 = "!T~c7#Uz/\\4~ZsGsKpP"
    var_27.register_customer(
        name=var_28, email=var_28, phone=var_28, password=None, confirm_password=var_28
    )


def test_685():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: 377
    var_0.login_customer(email='1k"2>xGhIc;*R\r8w,', password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = customers_.CustomerAccounts()
    var_4.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_4,
        new_phone=var_3,
    )


def test_686():
    var_4 = customers_.CustomerAccounts()
    var_6 = customers_.CustomerAccounts()
    var_7 = (
        lambda *args, **kwargs: "Barcode cannot be empty.,Password must contain at least 8 characters"
    )
    var_4.update_customer(
        email="0|c>xjaOy[m~TyT\rW",
        current_password=var_7,
        new_name=var_7,
        new_email=var_6,
        new_phone=var_7,
        new_password=var_7,
    )


def test_687():
    var_0 = customers_.CustomerAccounts()
    var_1 = "!T~c7#Uz/\\4~ZsGsKpP"
    var_0.register_customer(
        name=var_1, email=var_1, phone=var_1, password=None, confirm_password=var_1
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = customers_.CustomerAccounts()
    var_4.update_customer(
        email="Cannot change barcode while stock is reserved Insufficient product stock. total Product barcode not recognised.",
        current_password=(),
        new_name=None,
        new_email=var_4,
        new_phone=var_3,
    )
    var_27 = customers_.CustomerAccounts()
    var_29 = "NN7k?guA~G74Z"
    var_31 = object
    var_27.login_customer(email=var_29, password=var_31)


def test_688():
    customers_.CustomerAccounts()
