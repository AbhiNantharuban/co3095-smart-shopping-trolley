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
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)


def test_2():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)


def test_3():
    var_0 = customers_.CustomerAccounts()
    var_1 = "/!i"
    var_0.login_customer(email=var_1, password=-2759)


def test_4():
    var_0 = customers_.CustomerAccounts()
    var_1 = "/!i"
    var_0.login_customer(email=var_1, password=-2759)


def test_5():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)


def test_6():
    var_0 = customers_.CustomerAccounts()
    var_0.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_0)


def test_7():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )


def test_8():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_12 = customers_.CustomerAccounts()
    var_13 = lambda *args, **kwargs: False
    var_12.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_13,
        new_name=var_13,
        new_email=True,
        new_phone=var_12,
        confirm_password=var_13,
    )


def test_9():
    var_0 = customers_.CustomerAccounts()
    var_1 = "/!i"
    var_0.login_customer(email=var_1, password=-2759)


def test_10():
    var_0 = customers_.CustomerAccounts()
    var_1 = "/!i"
    var_0.login_customer(email=var_1, password=-2759)
    var_5 = customers_.CustomerAccounts()
    var_6 = lambda *args, **kwargs: False
    var_5.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_6,
        new_name=var_6,
        new_email=True,
        new_phone=var_5,
        confirm_password=var_6,
    )


def test_11():
    var_0 = customers_.CustomerAccounts()
    var_0.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_0)
    var_17 = customers_.CustomerAccounts()
    var_18 = lambda *args, **kwargs: False
    var_17.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_18,
        new_name=var_18,
        new_email=True,
        new_phone=var_17,
        confirm_password=var_18,
    )


def test_12():
    var_0 = customers_.CustomerAccounts()
    var_0.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_0)


def test_13():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)


def test_14():
    var_0 = customers_.CustomerAccounts()
    var_1 = "/!i"
    var_0.login_customer(email=var_1, password=-2759)


def test_15():
    var_0 = customers_.CustomerAccounts()
    var_0.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_0)
    var_15 = customers_.CustomerAccounts()
    var_16 = lambda *args, **kwargs: False
    var_15.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_16,
        new_name=var_16,
        new_email=True,
        new_phone=var_15,
        confirm_password=var_16,
    )


def test_16():
    var_0 = customers_.CustomerAccounts()
    var_1 = "/!i"
    var_0.login_customer(email=var_1, password=-2759)
    var_6 = '8"xC\x0bQNN7k'
    var_15 = "r].R-zV"
    var_17 = "3?%caGJc"
    var_0.register_customer(
        name=var_15, email=var_17, phone=var_1, password=True, confirm_password=var_6
    )


def test_17():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: False
    var_3.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_4,
        new_name=var_4,
        new_email=True,
        new_phone=var_3,
        confirm_password=var_4,
    )


def test_18():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_4 = customers_.CustomerAccounts()
    var_6 = "/!i"
    var_8 = customers_.CustomerAccounts()
    var_9 = lambda *args, **kwargs: False
    var_8.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_9,
        new_name=var_9,
        new_email=True,
        new_phone=var_8,
        confirm_password=var_9,
    )
    var_11 = "productsInvalid barcode format"
    var_12 = "valid4Card details are required4Unsupported pricing type."
    var_4.register_customer(
        name=var_11, email=var_6, phone=var_11, password=var_9, confirm_password=var_12
    )


def test_19():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: False
    var_3.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_4,
        new_name=var_4,
        new_email=True,
        new_phone=var_3,
        confirm_password=var_4,
    )


def test_20():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_8 = customers_.CustomerAccounts()
    var_9 = lambda *args, **kwargs: False
    var_8.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_9,
        new_name=var_9,
        new_email=True,
        new_phone=var_8,
        confirm_password=var_9,
    )


def test_21():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_5 = customers_.CustomerAccounts()
    var_6 = lambda *args, **kwargs: False
    var_5.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_6,
        new_name=var_6,
        new_email=True,
        new_phone=var_5,
        confirm_password=var_6,
    )


def test_22():
    var_0 = customers_.CustomerAccounts()
    var_1 = "/!i"
    var_0.login_customer(email=var_1, password=-2759)
    var_6 = customers_.CustomerAccounts()
    var_7 = lambda *args, **kwargs: False
    var_6.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_7,
        new_name=var_7,
        new_email=True,
        new_phone=var_6,
        confirm_password=var_7,
    )


def test_23():
    var_1 = customers_.CustomerAccounts()
    var_2 = "r].R-zV"
    var_1.login_customer(email=var_2, password=var_2)
    var_4 = customers_.CustomerAccounts()
    var_5 = lambda *args, **kwargs: False
    var_4.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_5,
        new_name=var_5,
        new_email=True,
        new_phone=var_4,
        confirm_password=var_5,
    )


def test_24():
    var_0 = customers_.CustomerAccounts()
    var_0.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_0)


def test_25():
    var_0 = customers_.CustomerAccounts()
    var_0.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_0)
    var_21 = customers_.CustomerAccounts()
    var_22 = lambda *args, **kwargs: False
    var_21.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_22,
        new_name=var_22,
        new_email=True,
        new_phone=var_21,
        confirm_password=var_22,
    )


def test_26():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: False
    var_3.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_4,
        new_name=var_4,
        new_email=True,
        new_phone=var_3,
        confirm_password=var_4,
    )
    var_14 = "/!i"
    var_16 = "Trolley is empty"
    var_17 = "</\\m;UE-FT+\x0b=i"
    var_0.register_customer(
        name=var_16,
        email=var_17,
        phone=var_17,
        password=var_16,
        confirm_password=var_14,
    )


def test_27():
    var_0 = customers_.CustomerAccounts()
    var_1 = "/!i"
    var_0.login_customer(email=var_1, password=-2759)
    var_7 = customers_.CustomerAccounts()
    var_8 = lambda *args, **kwargs: False
    var_7.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_8,
        new_name=var_8,
        new_email=True,
        new_phone=var_7,
        confirm_password=var_8,
    )


def test_28():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_3 = customers_.CustomerAccounts()
    var_3.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_3)
    var_6 = "r].R-zV"
    var_14 = customers_.CustomerAccounts()
    var_15 = "Card type not supported"
    var_14.register_customer(
        name=var_15, email=var_6, phone=var_15, password=var_6, confirm_password=var_6
    )


def test_29():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "r].R-zV"
    var_4.login_customer(email=var_5, password=var_5)


def test_30():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_5 = customers_.CustomerAccounts()
    var_9 = customers_.CustomerAccounts()
    var_10 = lambda *args, **kwargs: False
    var_9.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_10,
        new_name=var_10,
        new_email=True,
        new_phone=var_9,
        confirm_password=var_10,
    )
    var_18 = "r].R-zV"
    var_33 = ""
    var_34 = "V{$`A84bIM?QM"
    var_35 = "jP]TO|\x0b.}/CY)LC"
    var_5.register_customer(
        name=var_33,
        email=var_34,
        phone=var_18,
        password=var_35,
        confirm_password=var_10,
    )


def test_31():
    var_0 = customers_.CustomerAccounts()
    var_0.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_0)
    var_6 = customers_.CustomerAccounts()
    var_7 = lambda *args, **kwargs: False
    var_6.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_7,
        new_name=var_7,
        new_email=True,
        new_phone=var_6,
        confirm_password=var_7,
    )


def test_32():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)


def test_33():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_15 = customers_.CustomerAccounts()
    var_16 = lambda *args, **kwargs: False
    var_15.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_16,
        new_name=var_16,
        new_email=True,
        new_phone=var_15,
        confirm_password=var_16,
    )


def test_34():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: False
    var_3.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_4,
        new_name=var_4,
        new_email=True,
        new_phone=var_3,
        confirm_password=var_4,
    )


def test_35():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )


def test_36():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_3 = customers_.CustomerAccounts()
    var_3.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_3)


def test_37():
    var_0 = customers_.CustomerAccounts()
    var_1 = "/!i"
    var_0.login_customer(email=var_1, password=-2759)
    var_6 = customers_.CustomerAccounts()
    var_7 = lambda *args, **kwargs: False
    var_6.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_7,
        new_name=var_7,
        new_email=True,
        new_phone=var_6,
        confirm_password=var_7,
    )


def test_38():
    var_1 = customers_.CustomerAccounts()
    var_2 = "r].R-zV"
    var_1.login_customer(email=var_2, password=var_2)
    var_6 = customers_.CustomerAccounts()
    var_15 = "r].R-zV"
    var_18 = "74ZRi!:|a]"
    var_20 = customers_.CustomerAccounts()
    var_21 = lambda *args, **kwargs: False
    var_20.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_21,
        new_name=var_21,
        new_email=True,
        new_phone=var_20,
        confirm_password=var_21,
    )
    var_23 = customers_.CustomerAccounts()
    var_23.register_customer(
        name=var_2,
        email=var_15,
        phone=var_18,
        password=["aR\n$V", "g_*K.labve"],
        confirm_password=var_6,
    )


def test_39():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)


def test_40():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_4 = customers_.CustomerAccounts()
    var_4.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_4)


def test_41():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "/!i"
    var_3.login_customer(email=var_4, password=-2759)


def test_42():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: False
    var_3.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_4,
        new_name=var_4,
        new_email=True,
        new_phone=var_3,
        confirm_password=var_4,
    )


def test_43():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_4 = customers_.CustomerAccounts()
    var_4.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_4)


def test_44():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "r].R-zV"
    var_4.login_customer(email=var_5, password=var_5)


def test_45():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_4 = customers_.CustomerAccounts()
    var_4.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_4)


def test_46():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_4 = customers_.CustomerAccounts()
    var_4.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_4)


def test_47():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "/!i"
    var_4.login_customer(email=var_5, password=-2759)


def test_48():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_4 = customers_.CustomerAccounts()
    var_4.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_4)


def test_49():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )


def test_50():
    var_0 = customers_.CustomerAccounts()
    var_1 = "/!i"
    var_0.login_customer(email=var_1, password=-2759)
    var_7 = customers_.CustomerAccounts()
    var_10 = customers_.CustomerAccounts()
    var_11 = lambda *args, **kwargs: False
    var_10.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_11,
        new_name=var_11,
        new_email=True,
        new_phone=var_10,
        confirm_password=var_11,
    )
    var_19 = "r].R-zV"
    var_7.login_customer(email=var_19, password=())


def test_51():
    var_0 = customers_.CustomerAccounts()
    var_0.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_0)
    var_2 = customers_.CustomerAccounts()
    var_4 = "/!i"
    var_9 = customers_.CustomerAccounts()
    var_10 = lambda *args, **kwargs: False
    var_9.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_10,
        new_name=var_10,
        new_email=True,
        new_phone=var_9,
        confirm_password=var_10,
    )
    var_14 = lambda *args, **kwargs: False
    var_17 = "TXN-:price_per_kg:Invalid active status"
    var_18 = "<cGm|B"
    var_2.register_customer(
        name=var_4, email=var_17, phone=var_18, password=var_14, confirm_password=var_18
    )


def test_52():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_4 = customers_.CustomerAccounts()
    var_4.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_4)


def test_53():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_5 = "quantity"
    var_0.login_customer(email=var_5, password=var_5)


def test_54():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_4 = customers_.CustomerAccounts()
    var_4.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_4)
    var_15 = customers_.CustomerAccounts()
    var_18 = customers_.CustomerAccounts()
    var_20 = "/!i"
    var_26 = "74ZRi!:|a]"
    var_29 = "r].R-zV"
    var_18.register_customer(
        name=var_29,
        email=var_26,
        phone=var_20,
        password=var_15,
        confirm_password=var_20,
    )


def test_55():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: False
    var_3.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_4,
        new_name=var_4,
        new_email=True,
        new_phone=var_3,
        confirm_password=var_4,
    )


def test_56():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_6 = customers_.CustomerAccounts()
    var_6.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_6)


def test_57():
    customers_.CustomerAccounts()


def test_58():
    var_0 = customers_.CustomerAccounts()
    var_0.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_0)


def test_59():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_14 = customers_.CustomerAccounts()
    var_15 = lambda *args, **kwargs: False
    var_14.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_15,
        new_name=var_15,
        new_email=True,
        new_phone=var_14,
        confirm_password=var_15,
    )


def test_60():
    var_0 = customers_.CustomerAccounts()
    var_0.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_0)
    var_2 = customers_.CustomerAccounts()
    var_3 = lambda *args, **kwargs: False
    var_2.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_3,
        new_name=var_3,
        new_email=True,
        new_phone=var_2,
        confirm_password=var_3,
    )


def test_61():
    var_0 = customers_.CustomerAccounts()
    var_1 = "p! vv\x0by"
    var_2 = "\tc"
    var_0.register_customer(
        name=var_1, email=var_1, phone=var_1, password=(), confirm_password=var_2
    )


def test_62():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_7 = customers_.CustomerAccounts()
    var_8 = lambda *args, **kwargs: False
    var_7.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_8,
        new_name=var_8,
        new_email=True,
        new_phone=var_7,
        confirm_password=var_8,
    )


def test_63():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "r].R-zV"
    var_3.login_customer(email=var_4, password=var_4)


def test_64():
    var_0 = customers_.CustomerAccounts()
    var_1 = "stock"
    var_2 = "password_hash"
    var_0.login_customer(email=var_1, password=var_2)


def test_65():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_7 = customers_.CustomerAccounts()
    var_8 = "p! vv\x0by"
    var_9 = "\tc"
    var_7.register_customer(
        name=var_8, email=var_8, phone=var_8, password=(), confirm_password=var_9
    )
    var_14 = customers_.CustomerAccounts()
    var_15 = lambda *args, **kwargs: False
    var_14.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_15,
        new_name=var_15,
        new_email=True,
        new_phone=var_14,
        confirm_password=var_15,
    )


def test_66():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_8 = customers_.CustomerAccounts()
    var_9 = "r].R-zV"
    var_8.login_customer(email=var_9, password=var_9)
    var_25 = customers_.CustomerAccounts()
    var_26 = "p! vv\x0by"
    var_27 = "\tc"
    var_25.register_customer(
        name=var_26, email=var_26, phone=var_26, password=(), confirm_password=var_27
    )


def test_67():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_4 = customers_.CustomerAccounts()
    var_4.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_4)


def test_68():
    var_0 = customers_.CustomerAccounts()
    var_1 = "/!i"
    var_0.login_customer(email=var_1, password=-2759)
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: False
    var_3.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_4,
        new_name=var_4,
        new_email=True,
        new_phone=var_3,
        confirm_password=var_4,
    )


def test_69():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_7 = customers_.CustomerAccounts()
    var_8 = lambda *args, **kwargs: False
    var_7.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_8,
        new_name=var_8,
        new_email=True,
        new_phone=var_7,
        confirm_password=var_8,
    )


def test_70():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_5 = "quantity"
    var_0.login_customer(email=var_5, password=var_5)


def test_71():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_5 = "quantity"
    var_0.login_customer(email=var_5, password=var_5)


def test_72():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )


def test_73():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_9 = customers_.CustomerAccounts()
    var_10 = lambda *args, **kwargs: False
    var_9.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_10,
        new_name=var_10,
        new_email=True,
        new_phone=var_9,
        confirm_password=var_10,
    )
    var_19 = " attempts remaining4valid"
    var_20 = "s$XkW:LvheD!#\\|7"
    var_3.register_customer(
        name=var_1, email=var_19, phone=var_20, password=var_20, confirm_password=[]
    )


def test_74():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_4 = customers_.CustomerAccounts()
    var_4.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_4)


def test_75():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_5 = customers_.CustomerAccounts()
    var_6 = lambda *args, **kwargs: False
    var_5.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_6,
        new_name=var_6,
        new_email=True,
        new_phone=var_5,
        confirm_password=var_6,
    )


def test_76():
    var_2 = customers_.CustomerAccounts()
    var_2.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_2)
    var_13 = customers_.CustomerAccounts()
    var_14 = lambda *args, **kwargs: False
    var_13.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_14,
        new_name=var_14,
        new_email=True,
        new_phone=var_13,
        confirm_password=var_14,
    )


def test_77():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = "/!i"
    var_7.login_customer(email=var_8, password=-2759)


def test_78():
    var_0 = customers_.CustomerAccounts()
    var_1 = "/!i"
    var_0.login_customer(email=var_1, password=-2759)
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: False
    var_3.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_4,
        new_name=var_4,
        new_email=True,
        new_phone=var_3,
        confirm_password=var_4,
    )
    var_3.login_customer(email=var_1, password=False)


def test_79():
    var_1 = customers_.CustomerAccounts()
    var_2 = lambda *args, **kwargs: False
    var_1.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_2,
        new_name=var_2,
        new_email=True,
        new_phone=var_1,
        confirm_password=var_2,
    )
    var_10 = customers_.CustomerAccounts()
    var_11 = "stock"
    var_12 = "password_hash"
    var_10.login_customer(email=var_11, password=var_12)


def test_80():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_5 = "quantity"
    var_0.login_customer(email=var_5, password=var_5)
    var_21 = customers_.CustomerAccounts()
    var_22 = "p! vv\x0by"
    var_23 = "\tc"
    var_21.register_customer(
        name=var_22, email=var_22, phone=var_22, password=(), confirm_password=var_23
    )


def test_81():
    var_0 = customers_.CustomerAccounts()
    var_1 = "stock"
    var_2 = "password_hash"
    var_0.login_customer(email=var_1, password=var_2)
    var_7 = customers_.CustomerAccounts()
    var_8 = lambda *args, **kwargs: False
    var_7.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_8,
        new_name=var_8,
        new_email=True,
        new_phone=var_7,
        confirm_password=var_8,
    )


def test_82():
    var_2 = customers_.CustomerAccounts()
    var_3 = lambda *args, **kwargs: False
    var_2.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_3,
        new_name=var_3,
        new_email=True,
        new_phone=var_2,
        confirm_password=var_3,
    )
    var_6 = customers_.CustomerAccounts()
    var_6.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_6)


def test_83():
    var_1 = customers_.CustomerAccounts()
    var_2 = lambda *args, **kwargs: False
    var_1.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_2,
        new_name=var_2,
        new_email=True,
        new_phone=var_1,
        confirm_password=var_2,
    )
    var_6 = "quantity"
    var_1.login_customer(email=var_6, password=var_6)
    var_8 = customers_.CustomerAccounts()
    var_9 = "p! vv\x0by"
    var_10 = "\tc"
    var_8.register_customer(
        name=var_9, email=var_9, phone=var_9, password=(), confirm_password=var_10
    )


def test_84():
    var_0 = customers_.CustomerAccounts()
    var_1 = "stock"
    var_2 = "password_hash"
    var_0.login_customer(email=var_1, password=var_2)
    var_4 = customers_.CustomerAccounts()
    var_5 = lambda *args, **kwargs: False
    var_4.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_5,
        new_name=var_5,
        new_email=True,
        new_phone=var_4,
        confirm_password=var_5,
    )
    var_8 = customers_.CustomerAccounts()
    var_9 = "r].R-zV"
    var_20 = "Gift card payment accepted4Basket pricing calculated."
    var_0.register_customer(
        name=var_1, email=var_9, phone=var_20, password=2340, confirm_password=var_8
    )


def test_85():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: False
    var_3.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_4,
        new_name=var_4,
        new_email=True,
        new_phone=var_3,
        confirm_password=var_4,
    )


def test_86():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_17 = customers_.CustomerAccounts()
    var_18 = lambda *args, **kwargs: False
    var_17.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_18,
        new_name=var_18,
        new_email=True,
        new_phone=var_17,
        confirm_password=var_18,
    )


def test_87():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_7 = customers_.CustomerAccounts()
    var_7.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_7)


def test_88():
    var_2 = customers_.CustomerAccounts()
    var_3 = lambda *args, **kwargs: False
    var_2.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_3,
        new_name=var_3,
        new_email=True,
        new_phone=var_2,
        confirm_password=var_3,
    )
    var_6 = customers_.CustomerAccounts()
    var_6.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_6)


def test_89():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_10 = customers_.CustomerAccounts()
    var_11 = lambda *args, **kwargs: False
    var_10.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_11,
        new_name=var_11,
        new_email=True,
        new_phone=var_10,
        confirm_password=var_11,
    )


def test_90():
    var_0 = customers_.CustomerAccounts()
    var_0.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_0)
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: False
    var_3.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_4,
        new_name=var_4,
        new_email=True,
        new_phone=var_3,
        confirm_password=var_4,
    )


def test_91():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_9 = customers_.CustomerAccounts()
    var_10 = "r].R-zV"
    var_9.login_customer(email=var_10, password=var_10)


def test_92():
    var_0 = customers_.CustomerAccounts()
    var_1 = "p! vv\x0by"
    var_2 = "\tc"
    var_0.register_customer(
        name=var_1, email=var_1, phone=var_1, password=(), confirm_password=var_2
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "r].R-zV"
    var_4.login_customer(email=var_5, password=var_5)
    var_7 = customers_.CustomerAccounts()
    var_8 = lambda *args, **kwargs: False
    var_7.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_8,
        new_name=var_8,
        new_email=True,
        new_phone=var_7,
        confirm_password=var_8,
    )


def test_93():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)


def test_94():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_6 = customers_.CustomerAccounts()
    var_7 = "p! vv\x0by"
    var_8 = "\tc"
    var_6.register_customer(
        name=var_7, email=var_7, phone=var_7, password=(), confirm_password=var_8
    )
    var_16 = customers_.CustomerAccounts()
    var_17 = lambda *args, **kwargs: False
    var_16.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_17,
        new_name=var_17,
        new_email=True,
        new_phone=var_16,
        confirm_password=var_17,
    )


def test_95():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_7 = customers_.CustomerAccounts()
    var_8 = "p! vv\x0by"
    var_9 = "\tc"
    var_7.register_customer(
        name=var_8, email=var_8, phone=var_8, password=(), confirm_password=var_9
    )
    var_25 = customers_.CustomerAccounts()
    var_26 = lambda *args, **kwargs: False
    var_25.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_26,
        new_name=var_26,
        new_email=True,
        new_phone=var_25,
        confirm_password=var_26,
    )


def test_96():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_5 = customers_.CustomerAccounts()
    var_5.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_5)


def test_97():
    var_0 = customers_.CustomerAccounts()
    var_1 = "/!i"
    var_0.login_customer(email=var_1, password=-2759)
    var_3 = customers_.CustomerAccounts()
    var_9 = str
    var_3.update_customer(
        email=b"\x81h\r\xf0H\x01\xc4\xdf",
        current_password=var_9,
        new_name=(),
        new_email=var_3,
        new_phone=False,
        confirm_password=False,
    )


def test_98():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "r].R-zV"
    var_4.login_customer(email=var_5, password=var_5)


def test_99():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_5 = customers_.CustomerAccounts()
    var_10 = "quantity"
    var_5.login_customer(email=var_10, password=var_10)


def test_100():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_5 = customers_.CustomerAccounts()
    var_6 = "r].R-zV"
    var_5.login_customer(email=var_6, password=var_6)


def test_101():
    var_0 = customers_.CustomerAccounts()
    var_1 = "/!i"
    var_0.login_customer(email=var_1, password=-2759)
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: False
    var_3.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_4,
        new_name=var_4,
        new_email=True,
        new_phone=var_3,
        confirm_password=var_4,
    )


def test_102():
    var_0 = customers_.CustomerAccounts()
    var_1 = "stock"
    var_2 = "password_hash"
    var_0.login_customer(email=var_1, password=var_2)
    var_5 = customers_.CustomerAccounts()
    var_6 = "p! vv\x0by"
    var_7 = "\tc"
    var_5.register_customer(
        name=var_6, email=var_6, phone=var_6, password=(), confirm_password=var_7
    )
    var_11 = customers_.CustomerAccounts()
    var_12 = lambda *args, **kwargs: False
    var_11.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_12,
        new_name=var_12,
        new_email=True,
        new_phone=var_11,
        confirm_password=var_12,
    )


def test_103():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )


def test_104():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_4 = customers_.CustomerAccounts()
    var_4.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_4)
    var_16 = customers_.CustomerAccounts()
    var_17 = "p! vv\x0by"
    var_18 = "\tc"
    var_16.register_customer(
        name=var_17, email=var_17, phone=var_17, password=(), confirm_password=var_18
    )


def test_105():
    var_0 = customers_.CustomerAccounts()
    var_1 = "p! vv\x0by"
    var_2 = "\tc"
    var_0.register_customer(
        name=var_1, email=var_1, phone=var_1, password=(), confirm_password=var_2
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "stock"
    var_6 = "password_hash"
    var_4.login_customer(email=var_5, password=var_6)
    var_29 = customers_.CustomerAccounts()
    var_30 = lambda *args, **kwargs: False
    var_29.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_30,
        new_name=var_30,
        new_email=True,
        new_phone=var_29,
        confirm_password=var_30,
    )


def test_106():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_10 = customers_.CustomerAccounts()
    var_10.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_10)
    var_31 = customers_.CustomerAccounts()
    var_32 = "p! vv\x0by"
    var_33 = "\tc"
    var_31.register_customer(
        name=var_32, email=var_32, phone=var_32, password=(), confirm_password=var_33
    )


def test_107():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_6 = customers_.CustomerAccounts()
    var_7 = "stock"
    var_8 = "password_hash"
    var_6.login_customer(email=var_7, password=var_8)


def test_108():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_4 = customers_.CustomerAccounts()
    var_4.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_4)


def test_109():
    var_0 = customers_.CustomerAccounts()
    var_1 = "p! vv\x0by"
    var_2 = "\tc"
    var_0.register_customer(
        name=var_1, email=var_1, phone=var_1, password=(), confirm_password=var_2
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = lambda *args, **kwargs: False
    var_4.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_5,
        new_name=var_5,
        new_email=True,
        new_phone=var_4,
        confirm_password=var_5,
    )
    var_8 = customers_.CustomerAccounts()
    var_8.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_8)


def test_110():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_11 = customers_.CustomerAccounts()
    var_12 = lambda *args, **kwargs: False
    var_11.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_12,
        new_name=var_12,
        new_email=True,
        new_phone=var_11,
        confirm_password=var_12,
    )
    var_31 = customers_.CustomerAccounts()
    var_32 = "p! vv\x0by"
    var_33 = "\tc"
    var_31.register_customer(
        name=var_32, email=var_32, phone=var_32, password=(), confirm_password=var_33
    )


def test_111():
    var_0 = customers_.CustomerAccounts()
    var_1 = "/!i"
    var_0.login_customer(email=var_1, password=-2759)
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: False
    var_3.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_4,
        new_name=var_4,
        new_email=True,
        new_phone=var_3,
        confirm_password=var_4,
    )


def test_112():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_5 = "quantity"
    var_0.login_customer(email=var_5, password=var_5)


def test_113():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_13 = customers_.CustomerAccounts()
    var_14 = lambda *args, **kwargs: False
    var_13.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_14,
        new_name=var_14,
        new_email=True,
        new_phone=var_13,
        confirm_password=var_14,
    )


def test_114():
    var_0 = customers_.CustomerAccounts()
    var_0.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_0)
    var_8 = customers_.CustomerAccounts()
    var_9 = lambda *args, **kwargs: False
    var_8.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_9,
        new_name=var_9,
        new_email=True,
        new_phone=var_8,
        confirm_password=var_9,
    )


def test_115():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_6 = customers_.CustomerAccounts()
    var_7 = "r].R-zV"
    var_6.login_customer(email=var_7, password=var_7)


def test_116():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: False
    var_3.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_4,
        new_name=var_4,
        new_email=True,
        new_phone=var_3,
        confirm_password=var_4,
    )
    var_19 = customers_.CustomerAccounts()
    var_20 = "p! vv\x0by"
    var_21 = "\tc"
    var_19.register_customer(
        name=var_20, email=var_20, phone=var_20, password=(), confirm_password=var_21
    )


def test_117():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: False
    var_3.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_4,
        new_name=var_4,
        new_email=True,
        new_phone=var_3,
        confirm_password=var_4,
    )


def test_118():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_4 = customers_.CustomerAccounts()
    var_4.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_4)


def test_119():
    var_0 = customers_.CustomerAccounts()
    var_1 = "p! vv\x0by"
    var_2 = "\tc"
    var_0.register_customer(
        name=var_1, email=var_1, phone=var_1, password=(), confirm_password=var_2
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "r].R-zV"
    var_4.login_customer(email=var_5, password=var_5)
    var_28 = customers_.CustomerAccounts()
    var_29 = lambda *args, **kwargs: False
    var_28.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_29,
        new_name=var_29,
        new_email=True,
        new_phone=var_28,
        confirm_password=var_29,
    )


def test_120():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)


def test_121():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_7 = customers_.CustomerAccounts()
    var_7.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_7)


def test_122():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )


def test_123():
    var_0 = customers_.CustomerAccounts()
    var_1 = "/!i"
    var_0.login_customer(email=var_1, password=-2759)
    var_12 = customers_.CustomerAccounts()
    var_13 = lambda *args, **kwargs: False
    var_12.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_13,
        new_name=var_13,
        new_email=True,
        new_phone=var_12,
        confirm_password=var_13,
    )


def test_124():
    var_0 = customers_.CustomerAccounts()
    var_1 = "stock"
    var_2 = "password_hash"
    var_0.login_customer(email=var_1, password=var_2)
    var_4 = customers_.CustomerAccounts()
    var_5 = lambda *args, **kwargs: False
    var_4.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_5,
        new_name=var_5,
        new_email=True,
        new_phone=var_4,
        confirm_password=var_5,
    )


def test_125():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_5 = customers_.CustomerAccounts()
    var_6 = "p! vv\x0by"
    var_7 = "\tc"
    var_5.register_customer(
        name=var_6, email=var_6, phone=var_6, password=(), confirm_password=var_7
    )
    var_12 = customers_.CustomerAccounts()
    var_13 = "r].R-zV"
    var_12.login_customer(email=var_13, password=var_13)


def test_126():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_5 = "quantity"
    var_0.login_customer(email=var_5, password=var_5)


def test_127():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_5 = customers_.CustomerAccounts()
    var_6 = "r].R-zV"
    var_5.login_customer(email=var_6, password=var_6)
    var_47 = customers_.CustomerAccounts()
    var_48 = "p! vv\x0by"
    var_49 = "\tc"
    var_47.register_customer(
        name=var_48, email=var_48, phone=var_48, password=(), confirm_password=var_49
    )


def test_128():
    var_0 = customers_.CustomerAccounts()
    var_1 = "/!i"
    var_0.login_customer(email=var_1, password=-2759)
    var_19 = customers_.CustomerAccounts()
    var_20 = lambda *args, **kwargs: False
    var_19.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_20,
        new_name=var_20,
        new_email=True,
        new_phone=var_19,
        confirm_password=var_20,
    )


def test_129():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_5 = customers_.CustomerAccounts()
    var_6 = "/!i"
    var_5.login_customer(email=var_6, password=-2759)


def test_130():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_5 = customers_.CustomerAccounts()
    var_6 = "stock"
    var_7 = "password_hash"
    var_5.login_customer(email=var_6, password=var_7)


def test_131():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_5 = "quantity"
    var_0.login_customer(email=var_5, password=var_5)


def test_132():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_4 = customers_.CustomerAccounts()
    var_4.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_4)


def test_133():
    var_0 = customers_.CustomerAccounts()
    var_1 = "#*"
    var_0.register_customer(
        name=var_1,
        email=var_1,
        phone="'616xMQP%> qD2",
        password=var_1,
        confirm_password=var_1,
    )


def test_134():
    var_0 = customers_.CustomerAccounts()
    var_1 = "Z*1OVt1\\l'&<"
    var_2 = "vco\n#})t Lr#W(K"
    var_0.login_customer(email=var_1, password=var_2)


def test_135():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_7 = customers_.CustomerAccounts()
    var_8 = lambda *args, **kwargs: False
    var_7.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_8,
        new_name=var_8,
        new_email=True,
        new_phone=var_7,
        confirm_password=var_8,
    )


def test_136():
    var_0 = customers_.CustomerAccounts()
    var_1 = "F2RO6h~Z<-qB(-woZJ"
    var_2 = "Rn*)c^`}(QY8,pw"
    var_3 = "(s-w2_\tCQNID0txPr|\n"
    var_0.register_customer(
        name=var_1, email=var_2, phone=var_2, password=var_3, confirm_password=var_2
    )


def test_137():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_6 = customers_.CustomerAccounts()
    var_7 = "stock"
    var_8 = "password_hash"
    var_6.login_customer(email=var_7, password=var_8)


def test_138():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_5 = "quantity"
    var_0.login_customer(email=var_5, password=var_5)
    var_48 = customers_.CustomerAccounts()
    var_49 = "#*"
    var_48.register_customer(
        name=var_49,
        email=var_49,
        phone="'616xMQP%> qD2",
        password=var_49,
        confirm_password=var_49,
    )


def test_139():
    var_0 = customers_.CustomerAccounts()
    var_0.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_0)
    var_6 = customers_.CustomerAccounts()
    var_7 = lambda *args, **kwargs: False
    var_6.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_7,
        new_name=var_7,
        new_email=True,
        new_phone=var_6,
        confirm_password=var_7,
    )


def test_140():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_15 = customers_.CustomerAccounts()
    var_16 = lambda *args, **kwargs: False
    var_15.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_16,
        new_name=var_16,
        new_email=True,
        new_phone=var_15,
        confirm_password=var_16,
    )


def test_141():
    var_0 = customers_.CustomerAccounts()
    var_1 = "stock"
    var_2 = "password_hash"
    var_0.login_customer(email=var_1, password=var_2)


def test_142():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_8 = customers_.CustomerAccounts()
    var_9 = lambda *args, **kwargs: False
    var_8.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_9,
        new_name=var_9,
        new_email=True,
        new_phone=var_8,
        confirm_password=var_9,
    )
    var_40 = customers_.CustomerAccounts()
    var_41 = "F2RO6h~Z<-qB(-woZJ"
    var_42 = "Rn*)c^`}(QY8,pw"
    var_43 = "(s-w2_\tCQNID0txPr|\n"
    var_40.register_customer(
        name=var_41,
        email=var_42,
        phone=var_42,
        password=var_43,
        confirm_password=var_42,
    )


def test_143():
    var_0 = customers_.CustomerAccounts()
    var_1 = "F2RO6h~Z<-qB(-woZJ"
    var_2 = "Rn*)c^`}(QY8,pw"
    var_3 = "(s-w2_\tCQNID0txPr|\n"
    var_0.register_customer(
        name=var_1, email=var_2, phone=var_2, password=var_3, confirm_password=var_2
    )
    var_5 = customers_.CustomerAccounts()
    var_6 = "r].R-zV"
    var_5.login_customer(email=var_6, password=var_6)
    var_8 = customers_.CustomerAccounts()
    var_9 = lambda *args, **kwargs: False
    var_8.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_9,
        new_name=var_9,
        new_email=True,
        new_phone=var_8,
        confirm_password=var_9,
    )


def test_144():
    var_0 = customers_.CustomerAccounts()
    var_0.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_0)
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: False
    var_3.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_4,
        new_name=var_4,
        new_email=True,
        new_phone=var_3,
        confirm_password=var_4,
    )


def test_145():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_6 = customers_.CustomerAccounts()
    var_7 = "stock"
    var_8 = "password_hash"
    var_6.login_customer(email=var_7, password=var_8)


def test_146():
    var_0 = customers_.CustomerAccounts()
    var_1 = "#*"
    var_0.register_customer(
        name=var_1,
        email=var_1,
        phone="'616xMQP%> qD2",
        password=var_1,
        confirm_password=var_1,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "/!i"
    var_3.login_customer(email=var_4, password=-2759)
    var_6 = customers_.CustomerAccounts()
    var_7 = "r].R-zV"
    var_12 = ""
    var_6.login_customer(email=var_7, password=var_12)


def test_147():
    var_1 = customers_.CustomerAccounts()
    var_2 = lambda *args, **kwargs: False
    var_1.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_2,
        new_name=var_2,
        new_email=True,
        new_phone=var_1,
        confirm_password=var_2,
    )
    var_11 = customers_.CustomerAccounts()
    var_16 = "quantity"
    var_11.login_customer(email=var_16, password=var_16)


def test_148():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_7 = customers_.CustomerAccounts()
    var_8 = "F2RO6h~Z<-qB(-woZJ"
    var_9 = "Rn*)c^`}(QY8,pw"
    var_10 = "(s-w2_\tCQNID0txPr|\n"
    var_7.register_customer(
        name=var_8, email=var_9, phone=var_9, password=var_10, confirm_password=var_9
    )


def test_149():
    var_0 = customers_.CustomerAccounts()
    var_0.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_0)
    var_3 = customers_.CustomerAccounts()
    var_4 = "F2RO6h~Z<-qB(-woZJ"
    var_5 = "Rn*)c^`}(QY8,pw"
    var_6 = "(s-w2_\tCQNID0txPr|\n"
    var_3.register_customer(
        name=var_4, email=var_5, phone=var_5, password=var_6, confirm_password=var_5
    )
    var_15 = customers_.CustomerAccounts()
    var_16 = lambda *args, **kwargs: False
    var_15.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_16,
        new_name=var_16,
        new_email=True,
        new_phone=var_15,
        confirm_password=var_16,
    )


def test_150():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: False
    var_3.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_4,
        new_name=var_4,
        new_email=True,
        new_phone=var_3,
        confirm_password=var_4,
    )


def test_151():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_5 = "quantity"
    var_0.login_customer(email=var_5, password=var_5)
    var_16 = customers_.CustomerAccounts()
    var_17 = "F2RO6h~Z<-qB(-woZJ"
    var_18 = "Rn*)c^`}(QY8,pw"
    var_19 = "(s-w2_\tCQNID0txPr|\n"
    var_16.register_customer(
        name=var_17,
        email=var_18,
        phone=var_18,
        password=var_19,
        confirm_password=var_18,
    )


def test_152():
    var_0 = customers_.CustomerAccounts()
    var_1 = "p! vv\x0by"
    var_2 = "\tc"
    var_0.register_customer(
        name=var_1, email=var_1, phone=var_1, password=(), confirm_password=var_2
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = lambda *args, **kwargs: False
    var_4.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_5,
        new_name=var_5,
        new_email=True,
        new_phone=var_4,
        confirm_password=var_5,
    )
    var_9 = "quantity"
    var_4.login_customer(email=var_9, password=var_9)


def test_153():
    var_0 = customers_.CustomerAccounts()
    var_1 = "F2RO6h~Z<-qB(-woZJ"
    var_2 = "Rn*)c^`}(QY8,pw"
    var_3 = "(s-w2_\tCQNID0txPr|\n"
    var_0.register_customer(
        name=var_1, email=var_2, phone=var_2, password=var_3, confirm_password=var_2
    )
    var_5 = customers_.CustomerAccounts()
    var_6 = "r].R-zV"
    var_5.login_customer(email=var_6, password=var_6)
    var_12 = customers_.CustomerAccounts()
    var_13 = lambda *args, **kwargs: False
    var_12.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_13,
        new_name=var_13,
        new_email=True,
        new_phone=var_12,
        confirm_password=var_13,
    )


def test_154():
    var_0 = customers_.CustomerAccounts()
    var_0.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_0)
    var_2 = customers_.CustomerAccounts()
    var_3 = lambda *args, **kwargs: False
    var_2.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_3,
        new_name=var_3,
        new_email=True,
        new_phone=var_2,
        confirm_password=var_3,
    )
    var_17 = customers_.CustomerAccounts()
    var_18 = "#*"
    var_17.register_customer(
        name=var_18,
        email=var_18,
        phone="'616xMQP%> qD2",
        password=var_18,
        confirm_password=var_18,
    )


def test_155():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_6 = customers_.CustomerAccounts()
    var_7 = lambda *args, **kwargs: False
    var_6.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_7,
        new_name=var_7,
        new_email=True,
        new_phone=var_6,
        confirm_password=var_7,
    )


def test_156():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_6 = customers_.CustomerAccounts()
    var_11 = "quantity"
    var_6.login_customer(email=var_11, password=var_11)


def test_157():
    var_0 = customers_.CustomerAccounts()
    var_1 = "Z*1OVt1\\l'&<"
    var_2 = "vco\n#})t Lr#W(K"
    var_0.login_customer(email=var_1, password=var_2)
    var_0.register_customer(
        name=var_1, email="weight", phone=var_2, password=var_2, confirm_password=var_2
    )


def test_158():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: False
    var_3.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_4,
        new_name=var_4,
        new_email=True,
        new_phone=var_3,
        confirm_password=var_4,
    )
    var_10 = "vco\n#})t Lr#W(K"
    var_15 = customers_.CustomerAccounts()
    var_27 = customers_.CustomerAccounts()
    var_30 = "/!i"
    var_52 = "message/Weight must be greater than zero./Invalid unit price./Invalid unit price."
    var_15.register_customer(
        name=b"\x06\x7f\x98\xd8[d{",
        email=var_52,
        phone=var_10,
        password=var_30,
        confirm_password=var_27,
    )


def test_159():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_5 = customers_.CustomerAccounts()
    var_6 = "F2RO6h~Z<-qB(-woZJ"
    var_7 = "Rn*)c^`}(QY8,pw"
    var_8 = "(s-w2_\tCQNID0txPr|\n"
    var_5.register_customer(
        name=var_6, email=var_7, phone=var_7, password=var_8, confirm_password=var_7
    )
    var_14 = customers_.CustomerAccounts()
    var_14.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_14)


def test_160():
    var_2 = customers_.CustomerAccounts()
    var_3 = lambda *args, **kwargs: False
    var_2.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_3,
        new_name=var_3,
        new_email=True,
        new_phone=var_2,
        confirm_password=var_3,
    )


def test_161():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_5 = customers_.CustomerAccounts()
    var_6 = "Z*1OVt1\\l'&<"
    var_7 = "vco\n#})t Lr#W(K"
    var_5.login_customer(email=var_6, password=var_7)


def test_162():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_9 = customers_.CustomerAccounts()
    var_9.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_9)


def test_163():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_4 = customers_.CustomerAccounts()
    var_4.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_4)
    var_17 = customers_.CustomerAccounts()
    var_18 = "p! vv\x0by"
    var_19 = "\tc"
    var_17.register_customer(
        name=var_18, email=var_18, phone=var_18, password=(), confirm_password=var_19
    )


def test_164():
    var_0 = customers_.CustomerAccounts()
    var_1 = "Z*1OVt1\\l'&<"
    var_2 = "vco\n#})t Lr#W(K"
    var_0.login_customer(email=var_1, password=var_2)
    var_0.register_customer(
        name=var_1, email="weight", phone=var_2, password=var_2, confirm_password=var_2
    )
    var_20 = customers_.CustomerAccounts()
    var_21 = lambda *args, **kwargs: False
    var_20.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_21,
        new_name=var_21,
        new_email=True,
        new_phone=var_20,
        confirm_password=var_21,
    )


def test_165():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)


def test_166():
    var_0 = customers_.CustomerAccounts()
    var_1 = "Z*1OVt1\\l'&<"
    var_2 = "vco\n#})t Lr#W(K"
    var_0.login_customer(email=var_1, password=var_2)
    var_4 = customers_.CustomerAccounts()
    var_5 = lambda *args, **kwargs: False
    var_4.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_5,
        new_name=var_5,
        new_email=True,
        new_phone=var_4,
        confirm_password=var_5,
    )
    var_14 = customers_.CustomerAccounts()
    var_15 = "p! vv\x0by"
    var_16 = "\tc"
    var_14.register_customer(
        name=var_15, email=var_15, phone=var_15, password=(), confirm_password=var_16
    )


def test_167():
    var_0 = customers_.CustomerAccounts()
    var_1 = "Z*1OVt1\\l'&<"
    var_2 = "vco\n#})t Lr#W(K"
    var_0.login_customer(email=var_1, password=var_2)
    var_4 = customers_.CustomerAccounts()
    var_5 = lambda *args, **kwargs: False
    var_4.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_5,
        new_name=var_5,
        new_email=True,
        new_phone=var_4,
        confirm_password=var_5,
    )
    var_10 = customers_.CustomerAccounts()
    var_11 = "#*"
    var_10.register_customer(
        name=var_11,
        email=var_11,
        phone="'616xMQP%> qD2",
        password=var_11,
        confirm_password=var_11,
    )


def test_168():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_20 = customers_.CustomerAccounts()
    var_21 = lambda *args, **kwargs: False
    var_20.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_21,
        new_name=var_21,
        new_email=True,
        new_phone=var_20,
        confirm_password=var_21,
    )


def test_169():
    var_0 = customers_.CustomerAccounts()
    var_0.update_customer(
        email="Password must contain a number4Item updated and basket total recalculated.4other",
        current_password=var_0,
        new_name=complex(1336.3036, 2998.0),
        new_email=var_0,
        new_phone=var_0,
    )


def test_170():
    var_0 = customers_.CustomerAccounts()
    var_0.update_customer(
        email="Password must contain a number4Item updated and basket total recalculated.4other",
        current_password=var_0,
        new_name=complex(1336.3036, 2998.0),
        new_email=var_0,
        new_phone=var_0,
    )
    var_3 = customers_.CustomerAccounts()
    var_8 = "quantity"
    var_3.login_customer(email=var_8, password=var_8)


def test_171():
    var_0 = customers_.CustomerAccounts()
    var_1 = "Z*1OVt1\\l'&<"
    var_2 = "vco\n#})t Lr#W(K"
    var_0.login_customer(email=var_1, password=var_2)


def test_172():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_5 = "quantity"
    var_0.login_customer(email=var_5, password=var_5)
    var_12 = customers_.CustomerAccounts()
    var_13 = "#*"
    var_12.register_customer(
        name=var_13,
        email=var_13,
        phone="'616xMQP%> qD2",
        password=var_13,
        confirm_password=var_13,
    )


def test_173():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_5 = "quantity"
    var_0.login_customer(email=var_5, password=var_5)
    var_11 = customers_.CustomerAccounts()
    var_12 = "Z*1OVt1\\l'&<"
    var_13 = "vco\n#})t Lr#W(K"
    var_11.register_customer(
        name=var_12,
        email="weight",
        phone=var_13,
        password=var_13,
        confirm_password=var_13,
    )


def test_174():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_3 = customers_.CustomerAccounts()
    var_5 = "Cc\\FlI"
    var_3.login_customer(email=var_5, password=var_5)


def test_175():
    var_0 = customers_.CustomerAccounts()
    var_1 = "#*"
    var_0.register_customer(
        name=var_1,
        email=var_1,
        phone="'616xMQP%> qD2",
        password=var_1,
        confirm_password=var_1,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: False
    var_3.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_4,
        new_name=var_4,
        new_email=True,
        new_phone=var_3,
        confirm_password=var_4,
    )
    var_6 = customers_.CustomerAccounts()
    var_7 = "/!i"
    var_6.login_customer(email=var_7, password=-2759)


def test_176():
    var_0 = customers_.CustomerAccounts()
    var_0.update_customer(
        email="Password must contain a number4Item updated and basket total recalculated.4other",
        current_password=var_0,
        new_name=complex(1336.3036, 2998.0),
        new_email=var_0,
        new_phone=var_0,
    )
    var_2 = customers_.CustomerAccounts()
    var_3 = "r].R-zV"
    var_2.login_customer(email=var_3, password=var_3)


def test_177():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_8 = customers_.CustomerAccounts()
    var_9 = lambda *args, **kwargs: False
    var_8.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_9,
        new_name=var_9,
        new_email=True,
        new_phone=var_8,
        confirm_password=var_9,
    )


def test_178():
    var_0 = customers_.CustomerAccounts()
    var_1 = "/!i"
    var_0.login_customer(email=var_1, password=-2759)
    var_12 = customers_.CustomerAccounts()
    var_13 = lambda *args, **kwargs: False
    var_12.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_13,
        new_name=var_13,
        new_email=True,
        new_phone=var_12,
        confirm_password=var_13,
    )


def test_179():
    var_2 = customers_.CustomerAccounts()
    var_3 = lambda *args, **kwargs: False
    var_2.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_3,
        new_name=var_3,
        new_email=True,
        new_phone=var_2,
        confirm_password=var_3,
    )
    var_7 = "quantity"
    var_2.login_customer(email=var_7, password=var_7)
    var_22 = customers_.CustomerAccounts()
    var_23 = "Z*1OVt1\\l'&<"
    var_24 = "vco\n#})t Lr#W(K"
    var_22.register_customer(
        name=var_23,
        email="weight",
        phone=var_24,
        password=var_24,
        confirm_password=var_24,
    )


def test_180():
    var_0 = customers_.CustomerAccounts()
    var_1 = "p! vv\x0by"
    var_2 = "\tc"
    var_0.register_customer(
        name=var_1, email=var_1, phone=var_1, password=(), confirm_password=var_2
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "r].R-zV"
    var_4.login_customer(email=var_5, password=var_5)
    var_7 = customers_.CustomerAccounts()
    var_8 = lambda *args, **kwargs: False
    var_7.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_8,
        new_name=var_8,
        new_email=True,
        new_phone=var_7,
        confirm_password=var_8,
    )


def test_181():
    customers_.CustomerAccounts()


def test_182():
    var_2 = customers_.CustomerAccounts()
    var_3 = lambda *args, **kwargs: False
    var_2.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_3,
        new_name=var_3,
        new_email=True,
        new_phone=var_2,
        confirm_password=var_3,
    )


def test_183():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: False
    var_3.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_4,
        new_name=var_4,
        new_email=True,
        new_phone=var_3,
        confirm_password=var_4,
    )


def test_184():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: False
    var_3.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_4,
        new_name=var_4,
        new_email=True,
        new_phone=var_3,
        confirm_password=var_4,
    )


def test_185():
    var_0 = customers_.CustomerAccounts()
    var_1 = "Z*1OVt1\\l'&<"
    var_2 = "vco\n#})t Lr#W(K"
    var_0.login_customer(email=var_1, password=var_2)
    var_0.register_customer(
        name=var_1, email="weight", phone=var_2, password=var_2, confirm_password=var_2
    )
    var_5 = customers_.CustomerAccounts()
    var_6 = lambda *args, **kwargs: False
    var_5.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_6,
        new_name=var_6,
        new_email=True,
        new_phone=var_5,
        confirm_password=var_6,
    )


def test_186():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_3 = customers_.CustomerAccounts()
    var_5 = "Cc\\FlI"
    var_3.login_customer(email=var_5, password=var_5)


def test_187():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "r].R-zV"
    var_3.login_customer(email=var_4, password=var_4)


def test_188():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: False
    var_3.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_4,
        new_name=var_4,
        new_email=True,
        new_phone=var_3,
        confirm_password=var_4,
    )


def test_189():
    var_2 = customers_.CustomerAccounts()
    var_3 = "r].R-zV"
    var_2.login_customer(email=var_3, password=var_3)


def test_190():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_8 = customers_.CustomerAccounts()
    var_9 = "p! vv\x0by"
    var_10 = "\tc"
    var_8.register_customer(
        name=var_9, email=var_9, phone=var_9, password=(), confirm_password=var_10
    )
    var_15 = customers_.CustomerAccounts()
    var_16 = lambda *args, **kwargs: False
    var_15.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_16,
        new_name=var_16,
        new_email=True,
        new_phone=var_15,
        confirm_password=var_16,
    )


def test_191():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_3 = customers_.CustomerAccounts()
    var_8 = "quantity"
    var_3.login_customer(email=var_8, password=var_8)
    var_38 = customers_.CustomerAccounts()
    var_39 = "Z*1OVt1\\l'&<"
    var_40 = "vco\n#})t Lr#W(K"
    var_38.register_customer(
        name=var_39,
        email="weight",
        phone=var_40,
        password=var_40,
        confirm_password=var_40,
    )


def test_192():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: False
    var_3.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_4,
        new_name=var_4,
        new_email=True,
        new_phone=var_3,
        confirm_password=var_4,
    )


def test_193():
    var_0 = customers_.CustomerAccounts()
    var_1 = "F2RO6h~Z<-qB(-woZJ"
    var_2 = "Rn*)c^`}(QY8,pw"
    var_3 = "(s-w2_\tCQNID0txPr|\n"
    var_0.register_customer(
        name=var_1, email=var_2, phone=var_2, password=var_3, confirm_password=var_2
    )
    var_5 = customers_.CustomerAccounts()
    var_5.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_5)
    var_17 = customers_.CustomerAccounts()
    var_18 = lambda *args, **kwargs: False
    var_17.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_18,
        new_name=var_18,
        new_email=True,
        new_phone=var_17,
        confirm_password=var_18,
    )


def test_194():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_7 = customers_.CustomerAccounts()
    var_7.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_7)


def test_195():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_3 = "Customer information updated successfully5shopper_id5price_per_kg"
    var_0.login_customer(email=var_3, password=False)


def test_196():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_6 = customers_.CustomerAccounts()
    var_7 = lambda *args, **kwargs: False
    var_6.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_7,
        new_name=var_7,
        new_email=True,
        new_phone=var_6,
        confirm_password=var_7,
    )
    var_30 = customers_.CustomerAccounts()
    var_31 = "F2RO6h~Z<-qB(-woZJ"
    var_32 = "Rn*)c^`}(QY8,pw"
    var_33 = "(s-w2_\tCQNID0txPr|\n"
    var_30.register_customer(
        name=var_31,
        email=var_32,
        phone=var_32,
        password=var_33,
        confirm_password=var_32,
    )


def test_197():
    var_0 = customers_.CustomerAccounts()
    var_1 = "/!i"
    var_0.login_customer(email=var_1, password=-2759)
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: False
    var_3.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_4,
        new_name=var_4,
        new_email=True,
        new_phone=var_3,
        confirm_password=var_4,
    )
    var_14 = customers_.CustomerAccounts()
    var_15 = "F2RO6h~Z<-qB(-woZJ"
    var_16 = "Rn*)c^`}(QY8,pw"
    var_17 = "(s-w2_\tCQNID0txPr|\n"
    var_14.register_customer(
        name=var_15,
        email=var_16,
        phone=var_16,
        password=var_17,
        confirm_password=var_16,
    )


def test_198():
    var_0 = customers_.CustomerAccounts()
    var_0.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_0)
    var_8 = customers_.CustomerAccounts()
    var_9 = lambda *args, **kwargs: False
    var_8.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_9,
        new_name=var_9,
        new_email=True,
        new_phone=var_8,
        confirm_password=var_9,
    )


def test_199():
    var_0 = customers_.CustomerAccounts()
    var_0.update_customer(
        email="Password must contain a number4Item updated and basket total recalculated.4other",
        current_password=var_0,
        new_name=complex(1336.3036, 2998.0),
        new_email=var_0,
        new_phone=var_0,
    )
    var_2 = customers_.CustomerAccounts()
    var_7 = "quantity"
    var_2.login_customer(email=var_7, password=var_7)


def test_200():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_5 = "quantity"
    var_0.login_customer(email=var_5, password=var_5)


def test_201():
    var_0 = customers_.CustomerAccounts()
    var_1 = "/!i"
    var_0.login_customer(email=var_1, password=-2759)


def test_202():
    var_0 = customers_.CustomerAccounts()
    var_1 = "p! vv\x0by"
    var_2 = "\tc"
    var_0.register_customer(
        name=var_1, email=var_1, phone=var_1, password=(), confirm_password=var_2
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "stock"
    var_6 = "password_hash"
    var_4.login_customer(email=var_5, password=var_6)


def test_203():
    var_0 = customers_.CustomerAccounts()
    var_0.update_customer(
        email="Password must contain a number4Item updated and basket total recalculated.4other",
        current_password=var_0,
        new_name=complex(1336.3036, 2998.0),
        new_email=var_0,
        new_phone=var_0,
    )


def test_204():
    var_0 = customers_.CustomerAccounts()
    var_1 = "p! vv\x0by"
    var_2 = "\tc"
    var_0.register_customer(
        name=var_1, email=var_1, phone=var_1, password=(), confirm_password=var_2
    )
    var_4 = customers_.CustomerAccounts()
    var_4.update_customer(
        email="Password must contain a number4Item updated and basket total recalculated.4other",
        current_password=var_4,
        new_name=complex(1336.3036, 2998.0),
        new_email=var_4,
        new_phone=var_4,
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = "r].R-zV"
    var_7.login_customer(email=var_8, password=var_8)


def test_205():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: False
    var_3.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_4,
        new_name=var_4,
        new_email=True,
        new_phone=var_3,
        confirm_password=var_4,
    )


def test_206():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_4 = customers_.CustomerAccounts()
    var_4.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_4)
    var_40 = customers_.CustomerAccounts()
    var_43 = "Customer information updated successfully5shopper_id5price_per_kg"
    var_40.login_customer(email=var_43, password=False)


def test_207():
    var_0 = customers_.CustomerAccounts()
    var_0.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_0)
    var_2 = customers_.CustomerAccounts()
    var_3 = "Z*1OVt1\\l'&<"
    var_4 = "vco\n#})t Lr#W(K"
    var_2.register_customer(
        name=var_3, email="weight", phone=var_4, password=var_4, confirm_password=var_4
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = lambda *args, **kwargs: False
    var_7.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_8,
        new_name=var_8,
        new_email=True,
        new_phone=var_7,
        confirm_password=var_8,
    )
    var_32 = customers_.CustomerAccounts()
    var_35 = "Customer information updated successfully5shopper_id5price_per_kg"
    var_32.login_customer(email=var_35, password=False)


def test_208():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_6 = customers_.CustomerAccounts()
    var_7 = "p! vv\x0by"
    var_8 = "\tc"
    var_6.register_customer(
        name=var_7, email=var_7, phone=var_7, password=(), confirm_password=var_8
    )


def test_209():
    var_0 = customers_.CustomerAccounts()
    var_0.update_customer(
        email="Password must contain a number4Item updated and basket total recalculated.4other",
        current_password=var_0,
        new_name=complex(1336.3036, 2998.0),
        new_email=var_0,
        new_phone=var_0,
    )
    var_5 = customers_.CustomerAccounts()
    var_7 = "Cc\\FlI"
    var_5.login_customer(email=var_7, password=var_7)


def test_210():
    var_0 = customers_.CustomerAccounts()
    var_0.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_0)
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: False
    var_3.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_4,
        new_name=var_4,
        new_email=True,
        new_phone=var_3,
        confirm_password=var_4,
    )


def test_211():
    var_0 = customers_.CustomerAccounts()
    var_0.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_0)
    var_2 = customers_.CustomerAccounts()
    var_2.update_customer(
        email="Password must contain a number4Item updated and basket total recalculated.4other",
        current_password=var_2,
        new_name=complex(1336.3036, 2998.0),
        new_email=var_2,
        new_phone=var_2,
    )


def test_212():
    var_0 = customers_.CustomerAccounts()
    var_0.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_0)
    var_2 = customers_.CustomerAccounts()
    var_3 = lambda *args, **kwargs: False
    var_2.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_3,
        new_name=var_3,
        new_email=True,
        new_phone=var_2,
        confirm_password=var_3,
    )


def test_213():
    var_0 = customers_.CustomerAccounts()
    var_0.update_customer(
        email="Password must contain a number4Item updated and basket total recalculated.4other",
        current_password=var_0,
        new_name=complex(1336.3036, 2998.0),
        new_email=var_0,
        new_phone=var_0,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "r].R-zV"
    var_3.login_customer(email=var_4, password=var_4)


def test_214():
    var_2 = customers_.CustomerAccounts()
    var_3 = lambda *args, **kwargs: False
    var_2.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_3,
        new_name=var_3,
        new_email=True,
        new_phone=var_2,
        confirm_password=var_3,
    )
    var_9 = customers_.CustomerAccounts()
    var_11 = "Cc\\FlI"
    var_9.login_customer(email=var_11, password=var_11)


def test_215():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_3 = customers_.CustomerAccounts()
    var_8 = "quantity"
    var_3.login_customer(email=var_8, password=var_8)


def test_216():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_7 = customers_.CustomerAccounts()
    var_8 = lambda *args, **kwargs: False
    var_7.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_8,
        new_name=var_8,
        new_email=True,
        new_phone=var_7,
        confirm_password=var_8,
    )


def test_217():
    var_2 = customers_.CustomerAccounts()
    var_3 = lambda *args, **kwargs: False
    var_2.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_3,
        new_name=var_3,
        new_email=True,
        new_phone=var_2,
        confirm_password=var_3,
    )
    var_6 = customers_.CustomerAccounts()
    var_11 = "quantity"
    var_6.login_customer(email=var_11, password=var_11)


def test_218():
    var_0 = customers_.CustomerAccounts()
    var_1 = "#*"
    var_0.register_customer(
        name=var_1,
        email=var_1,
        phone="'616xMQP%> qD2",
        password=var_1,
        confirm_password=var_1,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "Z*1OVt1\\l'&<"
    var_5 = "vco\n#})t Lr#W(K"
    var_3.login_customer(email=var_4, password=var_5)
    var_7 = customers_.CustomerAccounts()
    var_8 = lambda *args, **kwargs: False
    var_7.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_8,
        new_name=var_8,
        new_email=True,
        new_phone=var_7,
        confirm_password=var_8,
    )


def test_219():
    var_0 = customers_.CustomerAccounts()
    var_0.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_0)
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: False
    var_3.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_4,
        new_name=var_4,
        new_email=True,
        new_phone=var_3,
        confirm_password=var_4,
    )
    var_20 = customers_.CustomerAccounts()
    var_21 = "p! vv\x0by"
    var_22 = "\tc"
    var_20.register_customer(
        name=var_21, email=var_21, phone=var_21, password=(), confirm_password=var_22
    )


def test_220():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_3 = customers_.CustomerAccounts()
    var_5 = "Cc\\FlI"
    var_3.login_customer(email=var_5, password=var_5)


def test_221():
    var_0 = customers_.CustomerAccounts()
    var_1 = "F2RO6h~Z<-qB(-woZJ"
    var_2 = "Rn*)c^`}(QY8,pw"
    var_3 = "(s-w2_\tCQNID0txPr|\n"
    var_0.register_customer(
        name=var_1, email=var_2, phone=var_2, password=var_3, confirm_password=var_2
    )
    var_5 = customers_.CustomerAccounts()
    var_6 = lambda *args, **kwargs: False
    var_5.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_6,
        new_name=var_6,
        new_email=True,
        new_phone=var_5,
        confirm_password=var_6,
    )


def test_222():
    var_0 = customers_.CustomerAccounts()
    var_0.update_customer(
        email="Password must contain a number4Item updated and basket total recalculated.4other",
        current_password=var_0,
        new_name=complex(1336.3036, 2998.0),
        new_email=var_0,
        new_phone=var_0,
    )
    var_3 = customers_.CustomerAccounts()
    var_6 = "Customer information updated successfully5shopper_id5price_per_kg"
    var_3.login_customer(email=var_6, password=False)
    var_8 = customers_.CustomerAccounts()
    var_9 = "r].R-zV"
    var_8.login_customer(email=var_9, password=var_9)


def test_223():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "r].R-zV"
    var_4.login_customer(email=var_5, password=var_5)


def test_224():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_6 = customers_.CustomerAccounts()
    var_7 = lambda *args, **kwargs: False
    var_6.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_7,
        new_name=var_7,
        new_email=True,
        new_phone=var_6,
        confirm_password=var_7,
    )
    var_29 = customers_.CustomerAccounts()
    var_30 = "Z*1OVt1\\l'&<"
    var_31 = "vco\n#})t Lr#W(K"
    var_29.register_customer(
        name=var_30,
        email="weight",
        phone=var_31,
        password=var_31,
        confirm_password=var_31,
    )


def test_225():
    var_0 = customers_.CustomerAccounts()
    var_0.update_customer(
        email="Password must contain a number4Item updated and basket total recalculated.4other",
        current_password=var_0,
        new_name=complex(1336.3036, 2998.0),
        new_email=var_0,
        new_phone=var_0,
    )
    var_2 = customers_.CustomerAccounts()
    var_2.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_2)
    var_6 = "Invalid unit price."
    var_7 = "@4UURh FVYw/o[bg6]S"
    var_8 = "YM:_,^|"
    var_9 = set
    var_2.register_customer(
        name=var_6, email=var_7, phone=var_8, password=var_0, confirm_password=var_9
    )


def test_226():
    var_0 = customers_.CustomerAccounts()
    var_1 = "stock"
    var_2 = "password_hash"
    var_0.login_customer(email=var_1, password=var_2)
    var_7 = customers_.CustomerAccounts()
    var_8 = "p! vv\x0by"
    var_9 = "\tc"
    var_7.register_customer(
        name=var_8, email=var_8, phone=var_8, password=(), confirm_password=var_9
    )
    var_14 = customers_.CustomerAccounts()
    var_15 = lambda *args, **kwargs: False
    var_14.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_15,
        new_name=var_15,
        new_email=True,
        new_phone=var_14,
        confirm_password=var_15,
    )


def test_227():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_5 = "quantity"
    var_0.login_customer(email=var_5, password=var_5)
    var_48 = customers_.CustomerAccounts()
    var_49 = "Z*1OVt1\\l'&<"
    var_50 = "vco\n#})t Lr#W(K"
    var_48.register_customer(
        name=var_49,
        email="weight",
        phone=var_50,
        password=var_50,
        confirm_password=var_50,
    )


def test_228():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_3 = "Customer information updated successfully5shopper_id5price_per_kg"
    var_0.login_customer(email=var_3, password=False)
    var_5 = customers_.CustomerAccounts()
    var_6 = "r].R-zV"
    var_5.login_customer(email=var_6, password=var_6)


def test_229():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: False
    var_3.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_4,
        new_name=var_4,
        new_email=True,
        new_phone=var_3,
        confirm_password=var_4,
    )
    var_36 = customers_.CustomerAccounts()
    var_38 = "r].R-zV"
    var_51 = customers_.CustomerAccounts()
    var_52 = "#*"
    var_51.register_customer(
        name=var_52,
        email=var_52,
        phone="'616xMQP%> qD2",
        password=var_52,
        confirm_password=var_52,
    )
    var_36.login_customer(email=var_38, password=[])


def test_230():
    var_0 = customers_.CustomerAccounts()
    var_1 = ",qm\no!syO"
    var_0.login_customer(email=var_1, password=15)


def test_231():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_3 = "Customer information updated successfully5shopper_id5price_per_kg"
    var_0.login_customer(email=var_3, password=False)
    var_5 = customers_.CustomerAccounts()
    var_6 = "r].R-zV"
    var_5.login_customer(email=var_6, password=var_6)


def test_232():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_3 = customers_.CustomerAccounts()
    var_5 = "Cc\\FlI"
    var_3.login_customer(email=var_5, password=var_5)
    var_19 = customers_.CustomerAccounts()
    var_20 = "#*"
    var_19.register_customer(
        name=var_20,
        email=var_20,
        phone="'616xMQP%> qD2",
        password=var_20,
        confirm_password=var_20,
    )


def test_233():
    var_0 = customers_.CustomerAccounts()
    var_1 = "Total £4Cannot change barcode while stock is reserved"
    var_2 = "W"
    var_0.login_customer(email=var_1, password=var_2)


def test_234():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts
    var_0.update_customer(
        email="\x0cO'8",
        current_password=var_1,
        new_name=var_1,
        new_email=(),
        new_phone=complex(-4285.805, 739.7213007),
        new_password=var_0,
    )


def test_235():
    var_0 = customers_.CustomerAccounts()
    var_1 = "Total £4Cannot change barcode while stock is reserved"
    var_2 = "W"
    var_0.login_customer(email=var_1, password=var_2)


def test_236():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_3 = customers_.CustomerAccounts()
    var_5 = "Cc\\FlI"
    var_3.login_customer(email=var_5, password=var_5)
    var_0.login_customer(email=var_5, password="")


def test_237():
    var_0 = customers_.CustomerAccounts()
    var_1 = "Total £4Cannot change barcode while stock is reserved"
    var_2 = "W"
    var_0.login_customer(email=var_1, password=var_2)
    var_17 = customers_.CustomerAccounts()
    var_18 = "#*"
    var_17.register_customer(
        name=var_18,
        email=var_18,
        phone="'616xMQP%> qD2",
        password=var_18,
        confirm_password=var_18,
    )
    var_29 = customers_.CustomerAccounts()
    var_30 = lambda *args, **kwargs: False
    var_29.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_30,
        new_name=var_30,
        new_email=True,
        new_phone=var_29,
        confirm_password=var_30,
    )


def test_238():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: False
    var_3.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_4,
        new_name=var_4,
        new_email=True,
        new_phone=var_3,
        confirm_password=var_4,
    )
    var_15 = customers_.CustomerAccounts()
    var_16 = "p! vv\x0by"
    var_17 = "\tc"
    var_15.register_customer(
        name=var_16, email=var_16, phone=var_16, password=(), confirm_password=var_17
    )
    var_52 = customers_.CustomerAccounts()
    var_55 = "Customer information updated successfully5shopper_id5price_per_kg"
    var_52.login_customer(email=var_55, password=False)


def test_239():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)


def test_240():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_6 = customers_.CustomerAccounts()
    var_7 = lambda *args, **kwargs: False
    var_6.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_7,
        new_name=var_7,
        new_email=True,
        new_phone=var_6,
        confirm_password=var_7,
    )
    var_10 = customers_.CustomerAccounts()
    var_11 = "Z*1OVt1\\l'&<"
    var_12 = "vco\n#})t Lr#W(K"
    var_10.register_customer(
        name=var_11,
        email="weight",
        phone=var_12,
        password=var_12,
        confirm_password=var_12,
    )


def test_241():
    var_0 = customers_.CustomerAccounts()
    var_1 = "Total £4Cannot change barcode while stock is reserved"
    var_2 = "W"
    var_0.login_customer(email=var_1, password=var_2)
    var_9 = customers_.CustomerAccounts()
    var_10 = lambda *args, **kwargs: False
    var_9.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_10,
        new_name=var_10,
        new_email=True,
        new_phone=var_9,
        confirm_password=var_10,
    )


def test_242():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_4 = customers_.CustomerAccounts()
    var_4.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_4)


def test_243():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_6 = customers_.CustomerAccounts()
    var_7 = "stock"
    var_8 = "password_hash"
    var_6.login_customer(email=var_7, password=var_8)
    var_30 = customers_.CustomerAccounts()
    var_31 = "F2RO6h~Z<-qB(-woZJ"
    var_32 = "Rn*)c^`}(QY8,pw"
    var_33 = "(s-w2_\tCQNID0txPr|\n"
    var_30.register_customer(
        name=var_31,
        email=var_32,
        phone=var_32,
        password=var_33,
        confirm_password=var_32,
    )


def test_244():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: False
    var_3.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_4,
        new_name=var_4,
        new_email=True,
        new_phone=var_3,
        confirm_password=var_4,
    )


def test_245():
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: False
    var_3.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_4,
        new_name=var_4,
        new_email=True,
        new_phone=var_3,
        confirm_password=var_4,
    )
    var_8 = customers_.CustomerAccounts()
    var_9 = "r].R-zV"
    var_8.login_customer(email=var_9, password=var_9)


def test_246():
    var_0 = customers_.CustomerAccounts()
    var_1 = "/!i"
    var_0.login_customer(email=var_1, password=-2759)
    var_8 = customers_.CustomerAccounts()
    var_9 = lambda *args, **kwargs: False
    var_8.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_9,
        new_name=var_9,
        new_email=True,
        new_phone=var_8,
        confirm_password=var_9,
    )


def test_247():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_5 = "quantity"
    var_0.login_customer(email=var_5, password=var_5)
    var_22 = customers_.CustomerAccounts()
    var_23 = "#*"
    var_22.register_customer(
        name=var_23,
        email=var_23,
        phone="'616xMQP%> qD2",
        password=var_23,
        confirm_password=var_23,
    )


def test_248():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_4 = customers_.CustomerAccounts()
    var_4.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_4)


def test_249():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_5 = "quantity"
    var_0.login_customer(email=var_5, password=var_5)
    var_21 = customers_.CustomerAccounts()
    var_22 = "p! vv\x0by"
    var_23 = "\tc"
    var_21.register_customer(
        name=var_22, email=var_22, phone=var_22, password=(), confirm_password=var_23
    )


def test_250():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_6 = customers_.CustomerAccounts()
    var_7 = lambda *args, **kwargs: False
    var_6.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_7,
        new_name=var_7,
        new_email=True,
        new_phone=var_6,
        confirm_password=var_7,
    )
    var_11 = customers_.CustomerAccounts()
    var_12 = "Z*1OVt1\\l'&<"
    var_13 = "vco\n#})t Lr#W(K"
    var_11.register_customer(
        name=var_12,
        email="weight",
        phone=var_13,
        password=var_13,
        confirm_password=var_13,
    )


def test_251():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_3 = "Customer information updated successfully5shopper_id5price_per_kg"
    var_0.login_customer(email=var_3, password=False)
    var_5 = customers_.CustomerAccounts()
    var_6 = "r].R-zV"
    var_5.login_customer(email=var_6, password=var_6)


def test_252():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_3 = "Customer information updated successfully5shopper_id5price_per_kg"
    var_0.login_customer(email=var_3, password=False)
    var_11 = customers_.CustomerAccounts()
    var_12 = "Total £4Cannot change barcode while stock is reserved"
    var_13 = "W"
    var_11.login_customer(email=var_12, password=var_13)


def test_253():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_5 = "quantity"
    var_0.login_customer(email=var_5, password=var_5)


def test_254():
    var_0 = customers_.CustomerAccounts()
    var_1 = "/!i"
    var_0.login_customer(email=var_1, password=-2759)


def test_255():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_3 = customers_.CustomerAccounts()
    var_5 = "Cc\\FlI"
    var_3.login_customer(email=var_5, password=var_5)
    var_0.login_customer(email=var_5, password="")


def test_256():
    var_0 = customers_.CustomerAccounts()
    var_0.update_customer(
        email="Password must contain a number4Item updated and basket total recalculated.4other",
        current_password=var_0,
        new_name=complex(1336.3036, 2998.0),
        new_email=var_0,
        new_phone=var_0,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "/!i"
    var_3.login_customer(email=var_4, password=-2759)


def test_257():
    customers_.CustomerAccounts()


def test_258():
    customers_.CustomerAccounts()


def test_259():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)


def test_260():
    customers_.CustomerAccounts()


def test_261():
    var_1 = customers_.CustomerAccounts()
    var_2 = "r].R-zV"
    var_1.login_customer(email=var_2, password=var_2)


def test_262():
    customers_.CustomerAccounts()


def test_263():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)


def test_264():
    var_0 = customers_.CustomerAccounts()
    var_1 = "0.00Account locked after 3 failed attemptsInvalid expiry requirement"
    var_2 = "Not enough stock for "
    var_0.login_customer(email=var_1, password=var_2)


def test_265():
    var_1 = customers_.CustomerAccounts()
    var_2 = "/!i"
    var_1.login_customer(email=var_2, password=-2759)


def test_266():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)


def test_267():
    var_0 = customers_.CustomerAccounts()
    var_1 = "/!i"
    var_0.login_customer(email=var_1, password=-2759)


def test_268():
    var_0 = customers_.CustomerAccounts()
    var_1 = "/!i"
    var_0.login_customer(email=var_1, password=-2759)
    var_20 = customers_.CustomerAccounts()
    var_21 = lambda *args, **kwargs: False
    var_20.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_21,
        new_name=var_21,
        new_email=True,
        new_phone=var_20,
        confirm_password=var_21,
    )


def test_269():
    var_0 = customers_.CustomerAccounts()
    var_1 = "/!i"
    var_0.login_customer(email=var_1, password=-2759)
    var_13 = customers_.CustomerAccounts()
    var_14 = lambda *args, **kwargs: False
    var_13.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_14,
        new_name=var_14,
        new_email=True,
        new_phone=var_13,
        confirm_password=var_14,
    )


def test_270():
    var_1 = customers_.CustomerAccounts()
    var_2 = "r].R-zV"
    var_1.login_customer(email=var_2, password=var_2)
    var_18 = customers_.CustomerAccounts()
    var_19 = lambda *args, **kwargs: False
    var_18.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_19,
        new_name=var_19,
        new_email=True,
        new_phone=var_18,
        confirm_password=var_19,
    )


def test_271():
    customers_.CustomerAccounts()


def test_272():
    var_0 = customers_.CustomerAccounts()
    var_0.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_0)
    var_2 = customers_.CustomerAccounts()
    var_3 = lambda *args, **kwargs: False
    var_2.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_3,
        new_name=var_3,
        new_email=True,
        new_phone=var_2,
        confirm_password=var_3,
    )


def test_273():
    var_0 = customers_.CustomerAccounts()
    var_0.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_0)


def test_274():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_5 = customers_.CustomerAccounts()
    var_6 = lambda *args, **kwargs: False
    var_5.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_6,
        new_name=var_6,
        new_email=True,
        new_phone=var_5,
        confirm_password=var_6,
    )


def test_275():
    var_0 = customers_.CustomerAccounts()
    var_0.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_0)


def test_276():
    var_0 = customers_.CustomerAccounts()
    var_0.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_0)
    var_2 = customers_.CustomerAccounts()
    var_3 = lambda *args, **kwargs: False
    var_2.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_3,
        new_name=var_3,
        new_email=True,
        new_phone=var_2,
        confirm_password=var_3,
    )


def test_277():
    var_0 = customers_.CustomerAccounts()
    var_1 = "F3OY%h5a"
    var_2 = ""
    var_0.register_customer(
        name=var_1, email=var_1, phone=var_1, password=var_2, confirm_password=var_2
    )


def test_278():
    customers_.CustomerAccounts()


def test_279():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "/!i"
    var_3.login_customer(email=var_4, password=-2759)


def test_280():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_8 = customers_.CustomerAccounts()
    var_9 = lambda *args, **kwargs: False
    var_8.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_9,
        new_name=var_9,
        new_email=True,
        new_phone=var_8,
        confirm_password=var_9,
    )


def test_281():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_14 = customers_.CustomerAccounts()
    var_15 = lambda *args, **kwargs: False
    var_14.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_15,
        new_name=var_15,
        new_email=True,
        new_phone=var_14,
        confirm_password=var_15,
    )


def test_282():
    var_0 = customers_.CustomerAccounts()
    var_0.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_0)
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: False
    var_3.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_4,
        new_name=var_4,
        new_email=True,
        new_phone=var_3,
        confirm_password=var_4,
    )


def test_283():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)


def test_284():
    var_0 = customers_.CustomerAccounts()
    var_0.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_0)
    var_5 = customers_.CustomerAccounts()
    var_6 = lambda *args, **kwargs: False
    var_5.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_6,
        new_name=var_6,
        new_email=True,
        new_phone=var_5,
        confirm_password=var_6,
    )


def test_285():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_5 = customers_.CustomerAccounts()
    var_6 = lambda *args, **kwargs: False
    var_5.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_6,
        new_name=var_6,
        new_email=True,
        new_phone=var_5,
        confirm_password=var_6,
    )
    var_26 = "4v!:E*~p057hvU"
    var_27 = "health and beauty/Trolley is empty/status/Unit price must be greater than zero."
    var_28 = "X8is\ne\njOX"
    var_0.register_customer(
        name="failed_attempts-Login successful-Selected products removed successfully.",
        email=var_26,
        phone=var_27,
        password=var_28,
        confirm_password=True,
    )


def test_286():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: False
    var_3.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_4,
        new_name=var_4,
        new_email=True,
        new_phone=var_3,
        confirm_password=var_4,
    )


def test_287():
    var_0 = customers_.CustomerAccounts()
    var_1 = "/!i"
    var_0.login_customer(email=var_1, password=-2759)
    var_10 = customers_.CustomerAccounts()
    var_11 = lambda *args, **kwargs: False
    var_10.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_11,
        new_name=var_11,
        new_email=True,
        new_phone=var_10,
        confirm_password=var_11,
    )


def test_288():
    var_0 = customers_.CustomerAccounts()
    var_1 = "/!i"
    var_0.login_customer(email=var_1, password=-2759)
    var_6 = customers_.CustomerAccounts()
    var_7 = lambda *args, **kwargs: False
    var_6.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_7,
        new_name=var_7,
        new_email=True,
        new_phone=var_6,
        confirm_password=var_7,
    )


def test_289():
    var_0 = customers_.CustomerAccounts()
    var_0.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_0)


def test_290():
    var_1 = customers_.CustomerAccounts()
    var_2 = "r].R-zV"
    var_1.login_customer(email=var_2, password=var_2)
    var_23 = customers_.CustomerAccounts()
    var_24 = lambda *args, **kwargs: False
    var_23.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_24,
        new_name=var_24,
        new_email=True,
        new_phone=var_23,
        confirm_password=var_24,
    )


def test_291():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "r].R-zV"
    var_3.login_customer(email=var_4, password=var_4)


def test_292():
    var_0 = customers_.CustomerAccounts()
    var_1 = "/!i"
    var_0.login_customer(email=var_1, password=-2759)
    var_17 = customers_.CustomerAccounts()
    var_18 = lambda *args, **kwargs: False
    var_17.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_18,
        new_name=var_18,
        new_email=True,
        new_phone=var_17,
        confirm_password=var_18,
    )


def test_293():
    var_0 = customers_.CustomerAccounts()
    var_1 = "/!i"
    var_0.login_customer(email=var_1, password=-2759)


def test_294():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "r].R-zV"
    var_3.login_customer(email=var_4, password=var_4)


def test_295():
    var_0 = customers_.CustomerAccounts()
    var_1 = "/!i"
    var_0.login_customer(email=var_1, password=-2759)
    var_17 = customers_.CustomerAccounts()
    var_18 = lambda *args, **kwargs: False
    var_17.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_18,
        new_name=var_18,
        new_email=True,
        new_phone=var_17,
        confirm_password=var_18,
    )


def test_296():
    var_0 = customers_.CustomerAccounts()
    var_1 = "/!i"
    var_0.login_customer(email=var_1, password=-2759)


def test_297():
    var_0 = customers_.CustomerAccounts()
    var_1 = "/!i"
    var_0.login_customer(email=var_1, password=-2759)
    var_7 = customers_.CustomerAccounts()
    var_8 = lambda *args, **kwargs: False
    var_7.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_8,
        new_name=var_8,
        new_email=True,
        new_phone=var_7,
        confirm_password=var_8,
    )


def test_298():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "/!i"
    var_3.login_customer(email=var_4, password=-2759)


def test_299():
    var_0 = customers_.CustomerAccounts()
    var_0.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_0)
    var_3 = "]Y>=:3II"
    var_0.login_customer(email=var_3, password=None)


def test_300():
    var_0 = customers_.CustomerAccounts()
    var_1 = "/!i"
    var_0.login_customer(email=var_1, password=-2759)
    var_9 = customers_.CustomerAccounts()
    var_10 = lambda *args, **kwargs: False
    var_9.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_10,
        new_name=var_10,
        new_email=True,
        new_phone=var_9,
        confirm_password=var_10,
    )


def test_301():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "r].R-zV"
    var_3.login_customer(email=var_4, password=var_4)


def test_302():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )


def test_303():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)


def test_304():
    var_0 = customers_.CustomerAccounts()
    var_1 = "/!i"
    var_0.login_customer(email=var_1, password=-2759)
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: False
    var_3.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_4,
        new_name=var_4,
        new_email=True,
        new_phone=var_3,
        confirm_password=var_4,
    )


def test_305():
    var_0 = customers_.CustomerAccounts()
    var_0.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_0)
    var_2 = customers_.CustomerAccounts()
    var_3 = lambda *args, **kwargs: False
    var_2.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_3,
        new_name=var_3,
        new_email=True,
        new_phone=var_2,
        confirm_password=var_3,
    )


def test_306():
    customers_.CustomerAccounts()


def test_307():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_8 = customers_.CustomerAccounts()
    var_9 = lambda *args, **kwargs: False
    var_8.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_9,
        new_name=var_9,
        new_email=True,
        new_phone=var_8,
        confirm_password=var_9,
    )


def test_308():
    var_0 = customers_.CustomerAccounts()
    var_1 = "/!i"
    var_0.login_customer(email=var_1, password=-2759)


def test_309():
    var_0 = customers_.CustomerAccounts()
    var_0.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_0)


def test_310():
    var_0 = customers_.CustomerAccounts()
    var_0.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_0)
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: False
    var_3.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_4,
        new_name=var_4,
        new_email=True,
        new_phone=var_3,
        confirm_password=var_4,
    )


def test_311():
    customers_.CustomerAccounts()


def test_312():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_4 = customers_.CustomerAccounts()
    var_4.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_4)


def test_313():
    var_0 = customers_.CustomerAccounts()
    var_1 = "/!i"
    var_0.login_customer(email=var_1, password=-2759)
    var_10 = customers_.CustomerAccounts()
    var_11 = lambda *args, **kwargs: False
    var_10.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_11,
        new_name=var_11,
        new_email=True,
        new_phone=var_10,
        confirm_password=var_11,
    )


def test_314():
    customers_.CustomerAccounts()


def test_315():
    var_0 = customers_.CustomerAccounts()
    var_0.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_0)


def test_316():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "/!i"
    var_4.login_customer(email=var_5, password=-2759)


def test_317():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_5 = customers_.CustomerAccounts()
    var_5.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_5)


def test_318():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_10 = customers_.CustomerAccounts()
    var_11 = lambda *args, **kwargs: False
    var_10.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_11,
        new_name=var_11,
        new_email=True,
        new_phone=var_10,
        confirm_password=var_11,
    )


def test_319():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "r].R-zV"
    var_4.login_customer(email=var_5, password=var_5)


def test_320():
    var_0 = customers_.CustomerAccounts()
    var_1 = "/!i"
    var_0.login_customer(email=var_1, password=-2759)
    var_7 = customers_.CustomerAccounts()
    var_8 = lambda *args, **kwargs: False
    var_7.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_8,
        new_name=var_8,
        new_email=True,
        new_phone=var_7,
        confirm_password=var_8,
    )


def test_321():
    var_1 = customers_.CustomerAccounts()
    var_2 = "/!i"
    var_1.login_customer(email=var_2, password=-2759)
    var_18 = customers_.CustomerAccounts()
    var_19 = lambda *args, **kwargs: False
    var_18.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_19,
        new_name=var_19,
        new_email=True,
        new_phone=var_18,
        confirm_password=var_19,
    )


def test_322():
    customers_.CustomerAccounts()


def test_323():
    var_0 = customers_.CustomerAccounts()
    var_0.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_0)
    var_5 = customers_.CustomerAccounts()
    var_6 = lambda *args, **kwargs: False
    var_5.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_6,
        new_name=var_6,
        new_email=True,
        new_phone=var_5,
        confirm_password=var_6,
    )


def test_324():
    var_0 = customers_.CustomerAccounts()
    var_1 = "/!i"
    var_0.login_customer(email=var_1, password=-2759)
    var_23 = customers_.CustomerAccounts()
    var_24 = lambda *args, **kwargs: False
    var_23.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_24,
        new_name=var_24,
        new_email=True,
        new_phone=var_23,
        confirm_password=var_24,
    )


def test_325():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_7 = customers_.CustomerAccounts()
    var_7.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_7)


def test_326():
    var_0 = customers_.CustomerAccounts()
    var_0.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_0)


def test_327():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_5 = customers_.CustomerAccounts()
    var_6 = lambda *args, **kwargs: False
    var_5.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_6,
        new_name=var_6,
        new_email=True,
        new_phone=var_5,
        confirm_password=var_6,
    )


def test_328():
    var_0 = customers_.CustomerAccounts()
    var_1 = "/!i"
    var_0.login_customer(email=var_1, password=-2759)


def test_329():
    var_0 = customers_.CustomerAccounts()
    var_1 = "/!i"
    var_0.login_customer(email=var_1, password=-2759)
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: False
    var_3.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_4,
        new_name=var_4,
        new_email=True,
        new_phone=var_3,
        confirm_password=var_4,
    )


def test_330():
    customers_.CustomerAccounts()


def test_331():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_18 = customers_.CustomerAccounts()
    var_19 = lambda *args, **kwargs: False
    var_18.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_19,
        new_name=var_19,
        new_email=True,
        new_phone=var_18,
        confirm_password=var_19,
    )


def test_332():
    var_0 = customers_.CustomerAccounts()
    var_0.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_0)
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: False
    var_3.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_4,
        new_name=var_4,
        new_email=True,
        new_phone=var_3,
        confirm_password=var_4,
    )


def test_333():
    var_0 = customers_.CustomerAccounts()
    var_1 = "/!i"
    var_0.login_customer(email=var_1, password=-2759)
    var_9 = customers_.CustomerAccounts()
    var_10 = lambda *args, **kwargs: False
    var_9.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_10,
        new_name=var_10,
        new_email=True,
        new_phone=var_9,
        confirm_password=var_10,
    )


def test_334():
    var_0 = customers_.CustomerAccounts()
    var_1 = "/!i"
    var_0.login_customer(email=var_1, password=-2759)


def test_335():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_3 = customers_.CustomerAccounts()
    var_5 = "quantity"
    var_0.login_customer(email=var_5, password=var_5)
    var_14 = '\x0b\x0bx1"xc*jaL}'
    var_15 = "];<r*$C&vknJ8cARS"
    var_16 = lambda *args, **kwargs: -2465
    var_17 = "\n2742tF"
    var_3.register_customer(
        name=var_14,
        email=var_15,
        phone=var_15,
        password=var_16,
        confirm_password=var_17,
    )


def test_336():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_5 = "quantity"
    var_0.login_customer(email=var_5, password=var_5)


def test_337():
    var_0 = customers_.CustomerAccounts()
    var_0.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_0)


def test_338():
    var_0 = customers_.CustomerAccounts()
    var_1 = "/!i"
    var_0.login_customer(email=var_1, password=-2759)
    var_19 = customers_.CustomerAccounts()
    var_20 = lambda *args, **kwargs: False
    var_19.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_20,
        new_name=var_20,
        new_email=True,
        new_phone=var_19,
        confirm_password=var_20,
    )


def test_339():
    var_2 = customers_.CustomerAccounts()
    var_3 = "/!i"
    var_2.login_customer(email=var_3, password=-2759)
    var_5 = customers_.CustomerAccounts()
    var_6 = lambda *args, **kwargs: False
    var_5.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_6,
        new_name=var_6,
        new_email=True,
        new_phone=var_5,
        confirm_password=var_6,
    )
    var_17 = customers_.CustomerAccounts()
    var_18 = "LOj\x0b]Q'!dxSJK\x0bPJ\rQ\\"
    var_17.register_customer(
        name=var_18, email=var_18, phone=var_18, password=var_6, confirm_password=[]
    )


def test_340():
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: False
    var_3.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_4,
        new_name=var_4,
        new_email=True,
        new_phone=var_3,
        confirm_password=var_4,
    )
    var_7 = customers_.CustomerAccounts()
    var_7.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_7)


def test_341():
    var_0 = customers_.CustomerAccounts()
    var_0.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_0)
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: False
    var_3.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_4,
        new_name=var_4,
        new_email=True,
        new_phone=var_3,
        confirm_password=var_4,
    )


def test_342():
    var_1 = customers_.CustomerAccounts()
    var_2 = "r].R-zV"
    var_1.login_customer(email=var_2, password=var_2)


def test_343():
    var_0 = customers_.CustomerAccounts()
    var_1 = "/!i"
    var_0.login_customer(email=var_1, password=-2759)
    var_6 = customers_.CustomerAccounts()
    var_7 = lambda *args, **kwargs: False
    var_6.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_7,
        new_name=var_7,
        new_email=True,
        new_phone=var_6,
        confirm_password=var_7,
    )


def test_344():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = "/!i"
    var_7.login_customer(email=var_8, password=-2759)


def test_345():
    var_0 = customers_.CustomerAccounts()
    var_1 = "/!i"
    var_0.login_customer(email=var_1, password=-2759)


def test_346():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)


def test_347():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_10 = customers_.CustomerAccounts()
    var_15 = "quantity"
    var_10.login_customer(email=var_15, password=var_15)


def test_348():
    customers_.CustomerAccounts()


def test_349():
    var_0 = customers_.CustomerAccounts()
    var_1 = "/!i"
    var_0.login_customer(email=var_1, password=-2759)
    var_8 = customers_.CustomerAccounts()
    var_9 = lambda *args, **kwargs: False
    var_8.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_9,
        new_name=var_9,
        new_email=True,
        new_phone=var_8,
        confirm_password=var_9,
    )
    var_11 = customers_.CustomerAccounts()
    var_12 = "p! vv\x0by"
    var_13 = "\tc"
    var_11.register_customer(
        name=var_12, email=var_12, phone=var_12, password=(), confirm_password=var_13
    )


def test_350():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "p! vv\x0by"
    var_6 = "\tc"
    var_4.register_customer(
        name=var_5, email=var_5, phone=var_5, password=(), confirm_password=var_6
    )


def test_351():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: False
    var_3.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_4,
        new_name=var_4,
        new_email=True,
        new_phone=var_3,
        confirm_password=var_4,
    )


def test_352():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_4 = customers_.CustomerAccounts()
    var_4.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_4)


def test_353():
    var_0 = customers_.CustomerAccounts()
    var_0.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_0)
    var_5 = customers_.CustomerAccounts()
    var_6 = lambda *args, **kwargs: False
    var_5.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_6,
        new_name=var_6,
        new_email=True,
        new_phone=var_5,
        confirm_password=var_6,
    )


def test_354():
    var_0 = customers_.CustomerAccounts()
    var_0.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_0)


def test_355():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_10 = customers_.CustomerAccounts()
    var_11 = lambda *args, **kwargs: False
    var_10.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_11,
        new_name=var_11,
        new_email=True,
        new_phone=var_10,
        confirm_password=var_11,
    )


def test_356():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_4 = customers_.CustomerAccounts()
    var_4.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_4)


def test_357():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_4 = customers_.CustomerAccounts()
    var_4.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_4)


def test_358():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_7 = customers_.CustomerAccounts()
    var_7.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_7)
    var_15 = customers_.CustomerAccounts()
    var_16 = "p! vv\x0by"
    var_17 = "\tc"
    var_15.register_customer(
        name=var_16, email=var_16, phone=var_16, password=(), confirm_password=var_17
    )


def test_359():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)


def test_360():
    var_0 = customers_.CustomerAccounts()
    var_1 = "/!i"
    var_0.login_customer(email=var_1, password=-2759)


def test_361():
    var_0 = customers_.CustomerAccounts()
    var_0.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_0)
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: False
    var_3.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_4,
        new_name=var_4,
        new_email=True,
        new_phone=var_3,
        confirm_password=var_4,
    )


def test_362():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)


def test_363():
    var_0 = customers_.CustomerAccounts()
    var_0.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_0)
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: False
    var_3.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_4,
        new_name=var_4,
        new_email=True,
        new_phone=var_3,
        confirm_password=var_4,
    )
    var_8 = customers_.CustomerAccounts()
    var_9 = "p! vv\x0by"
    var_10 = "\tc"
    var_8.register_customer(
        name=var_9, email=var_9, phone=var_9, password=(), confirm_password=var_10
    )


def test_364():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_9 = customers_.CustomerAccounts()
    var_9.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_9)


def test_365():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_4 = customers_.CustomerAccounts()
    var_4.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_4)
    var_22 = customers_.CustomerAccounts()
    var_23 = "p! vv\x0by"
    var_24 = "\tc"
    var_22.register_customer(
        name=var_23, email=var_23, phone=var_23, password=(), confirm_password=var_24
    )


def test_366():
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: False
    var_3.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_4,
        new_name=var_4,
        new_email=True,
        new_phone=var_3,
        confirm_password=var_4,
    )
    var_7 = customers_.CustomerAccounts()
    var_7.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_7)


def test_367():
    var_0 = customers_.CustomerAccounts()
    var_0.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_0)
    var_11 = customers_.CustomerAccounts()
    var_12 = lambda *args, **kwargs: False
    var_11.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_12,
        new_name=var_12,
        new_email=True,
        new_phone=var_11,
        confirm_password=var_12,
    )
    var_18 = customers_.CustomerAccounts()
    var_19 = "p! vv\x0by"
    var_20 = "\tc"
    var_18.register_customer(
        name=var_19, email=var_19, phone=var_19, password=(), confirm_password=var_20
    )


def test_368():
    var_1 = customers_.CustomerAccounts()
    var_2 = "/!i"
    var_1.login_customer(email=var_2, password=-2759)
    var_10 = customers_.CustomerAccounts()
    var_11 = lambda *args, **kwargs: False
    var_10.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_11,
        new_name=var_11,
        new_email=True,
        new_phone=var_10,
        confirm_password=var_11,
    )


def test_369():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_9 = customers_.CustomerAccounts()
    var_9.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_9)


def test_370():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_5 = customers_.CustomerAccounts()
    var_6 = lambda *args, **kwargs: False
    var_5.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_6,
        new_name=var_6,
        new_email=True,
        new_phone=var_5,
        confirm_password=var_6,
    )


def test_371():
    var_0 = customers_.CustomerAccounts()
    var_1 = "/!i"
    var_0.login_customer(email=var_1, password=-2759)
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: False
    var_3.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_4,
        new_name=var_4,
        new_email=True,
        new_phone=var_3,
        confirm_password=var_4,
    )


def test_372():
    var_0 = customers_.CustomerAccounts()
    var_1 = "/!i"
    var_0.login_customer(email=var_1, password=-2759)
    var_9 = customers_.CustomerAccounts()
    var_10 = lambda *args, **kwargs: False
    var_9.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_10,
        new_name=var_10,
        new_email=True,
        new_phone=var_9,
        confirm_password=var_10,
    )


def test_373():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_4 = customers_.CustomerAccounts()
    var_4.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_4)


def test_374():
    var_0 = customers_.CustomerAccounts()
    var_1 = "/!i"
    var_0.login_customer(email=var_1, password=-2759)
    var_3 = customers_.CustomerAccounts()
    var_4 = "p! vv\x0by"
    var_5 = "\tc"
    var_3.register_customer(
        name=var_4, email=var_4, phone=var_4, password=(), confirm_password=var_5
    )
    var_8 = customers_.CustomerAccounts()
    var_9 = lambda *args, **kwargs: False
    var_8.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_9,
        new_name=var_9,
        new_email=True,
        new_phone=var_8,
        confirm_password=var_9,
    )


def test_375():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_7 = customers_.CustomerAccounts()
    var_8 = lambda *args, **kwargs: False
    var_7.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_8,
        new_name=var_8,
        new_email=True,
        new_phone=var_7,
        confirm_password=var_8,
    )
    var_28 = customers_.CustomerAccounts()
    var_29 = "p! vv\x0by"
    var_30 = "\tc"
    var_28.register_customer(
        name=var_29, email=var_29, phone=var_29, password=(), confirm_password=var_30
    )


def test_376():
    var_0 = customers_.CustomerAccounts()
    var_0.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_0)
    var_2 = customers_.CustomerAccounts()
    var_3 = lambda *args, **kwargs: False
    var_2.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_3,
        new_name=var_3,
        new_email=True,
        new_phone=var_2,
        confirm_password=var_3,
    )
    var_27 = customers_.CustomerAccounts()
    var_28 = "p! vv\x0by"
    var_29 = "\tc"
    var_27.register_customer(
        name=var_28, email=var_28, phone=var_28, password=(), confirm_password=var_29
    )


def test_377():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_12 = customers_.CustomerAccounts()
    var_13 = lambda *args, **kwargs: False
    var_12.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_13,
        new_name=var_13,
        new_email=True,
        new_phone=var_12,
        confirm_password=var_13,
    )


def test_378():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_9 = customers_.CustomerAccounts()
    var_10 = lambda *args, **kwargs: False
    var_9.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_10,
        new_name=var_10,
        new_email=True,
        new_phone=var_9,
        confirm_password=var_10,
    )


def test_379():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: False
    var_3.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_4,
        new_name=var_4,
        new_email=True,
        new_phone=var_3,
        confirm_password=var_4,
    )
    var_22 = customers_.CustomerAccounts()
    var_23 = "p! vv\x0by"
    var_24 = "\tc"
    var_22.register_customer(
        name=var_23, email=var_23, phone=var_23, password=(), confirm_password=var_24
    )


def test_380():
    var_2 = customers_.CustomerAccounts()
    var_3 = "r].R-zV"
    var_2.login_customer(email=var_3, password=var_3)
    var_8 = customers_.CustomerAccounts()
    var_9 = "p! vv\x0by"
    var_10 = "\tc"
    var_8.register_customer(
        name=var_9, email=var_9, phone=var_9, password=(), confirm_password=var_10
    )
    var_20 = customers_.CustomerAccounts()
    var_21 = lambda *args, **kwargs: False
    var_20.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_21,
        new_name=var_21,
        new_email=True,
        new_phone=var_20,
        confirm_password=var_21,
    )


def test_381():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )


def test_382():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_4 = customers_.CustomerAccounts()
    var_4.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_4)
    var_28 = customers_.CustomerAccounts()
    var_29 = "p! vv\x0by"
    var_30 = "\tc"
    var_28.register_customer(
        name=var_29, email=var_29, phone=var_29, password=(), confirm_password=var_30
    )


def test_383():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_5 = "quantity"
    var_0.login_customer(email=var_5, password=var_5)


def test_384():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_8 = customers_.CustomerAccounts()
    var_9 = lambda *args, **kwargs: False
    var_8.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_9,
        new_name=var_9,
        new_email=True,
        new_phone=var_8,
        confirm_password=var_9,
    )


def test_385():
    customers_.CustomerAccounts()


def test_386():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_7 = customers_.CustomerAccounts()
    var_8 = "p! vv\x0by"
    var_9 = "\tc"
    var_7.register_customer(
        name=var_8, email=var_8, phone=var_8, password=(), confirm_password=var_9
    )
    var_11 = customers_.CustomerAccounts()
    var_12 = lambda *args, **kwargs: False
    var_11.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_12,
        new_name=var_12,
        new_email=True,
        new_phone=var_11,
        confirm_password=var_12,
    )


def test_387():
    customers_.CustomerAccounts()


def test_388():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: False
    var_3.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_4,
        new_name=var_4,
        new_email=True,
        new_phone=var_3,
        confirm_password=var_4,
    )


def test_389():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_12 = customers_.CustomerAccounts()
    var_13 = lambda *args, **kwargs: False
    var_12.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_13,
        new_name=var_13,
        new_email=True,
        new_phone=var_12,
        confirm_password=var_13,
    )


def test_390():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_4 = customers_.CustomerAccounts()
    var_4.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_4)


def test_391():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_5 = customers_.CustomerAccounts()
    var_6 = "r].R-zV"
    var_5.login_customer(email=var_6, password=var_6)
    var_36 = customers_.CustomerAccounts()
    var_37 = "p! vv\x0by"
    var_38 = "\tc"
    var_36.register_customer(
        name=var_37, email=var_37, phone=var_37, password=(), confirm_password=var_38
    )


def test_392():
    var_0 = customers_.CustomerAccounts()
    var_1 = "/!i"
    var_0.login_customer(email=var_1, password=-2759)
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: False
    var_3.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_4,
        new_name=var_4,
        new_email=True,
        new_phone=var_3,
        confirm_password=var_4,
    )


def test_393():
    var_0 = customers_.CustomerAccounts()
    var_1 = "stock"
    var_2 = "password_hash"
    var_0.login_customer(email=var_1, password=var_2)
    var_15 = customers_.CustomerAccounts()
    var_16 = lambda *args, **kwargs: False
    var_15.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_16,
        new_name=var_16,
        new_email=True,
        new_phone=var_15,
        confirm_password=var_16,
    )


def test_394():
    var_1 = customers_.CustomerAccounts()
    var_2 = "r].R-zV"
    var_1.login_customer(email=var_2, password=var_2)
    var_15 = customers_.CustomerAccounts()
    var_16 = lambda *args, **kwargs: False
    var_15.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_16,
        new_name=var_16,
        new_email=True,
        new_phone=var_15,
        confirm_password=var_16,
    )
    var_23 = customers_.CustomerAccounts()
    var_24 = "p! vv\x0by"
    var_25 = "\tc"
    var_23.register_customer(
        name=var_24, email=var_24, phone=var_24, password=(), confirm_password=var_25
    )


def test_395():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_5 = "quantity"
    var_0.login_customer(email=var_5, password=var_5)


def test_396():
    var_2 = customers_.CustomerAccounts()
    var_3 = lambda *args, **kwargs: False
    var_2.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_3,
        new_name=var_3,
        new_email=True,
        new_phone=var_2,
        confirm_password=var_3,
    )
    var_6 = customers_.CustomerAccounts()
    var_6.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_6)


def test_397():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_4 = customers_.CustomerAccounts()
    var_4.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_4)


def test_398():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_5 = customers_.CustomerAccounts()
    var_6 = lambda *args, **kwargs: False
    var_5.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_6,
        new_name=var_6,
        new_email=True,
        new_phone=var_5,
        confirm_password=var_6,
    )
    var_20 = customers_.CustomerAccounts()
    var_21 = "p! vv\x0by"
    var_22 = "\tc"
    var_20.register_customer(
        name=var_21, email=var_21, phone=var_21, password=(), confirm_password=var_22
    )


def test_399():
    var_0 = customers_.CustomerAccounts()
    var_1 = "p! vv\x0by"
    var_2 = "\tc"
    var_0.register_customer(
        name=var_1, email=var_1, phone=var_1, password=(), confirm_password=var_2
    )


def test_400():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_5 = customers_.CustomerAccounts()
    var_5.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_5)


def test_401():
    var_1 = customers_.CustomerAccounts()
    var_2 = "r].R-zV"
    var_1.login_customer(email=var_2, password=var_2)
    var_4 = customers_.CustomerAccounts()
    var_5 = lambda *args, **kwargs: False
    var_4.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_5,
        new_name=var_5,
        new_email=True,
        new_phone=var_4,
        confirm_password=var_5,
    )


def test_402():
    var_2 = customers_.CustomerAccounts()
    var_3 = "r].R-zV"
    var_2.login_customer(email=var_3, password=var_3)
    var_16 = customers_.CustomerAccounts()
    var_17 = lambda *args, **kwargs: False
    var_16.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_17,
        new_name=var_17,
        new_email=True,
        new_phone=var_16,
        confirm_password=var_17,
    )


def test_403():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_5 = "quantity"
    var_0.login_customer(email=var_5, password=var_5)


def test_404():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_4 = customers_.CustomerAccounts()
    var_4.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_4)


def test_405():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_10 = customers_.CustomerAccounts()
    var_10.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_10)


def test_406():
    var_0 = customers_.CustomerAccounts()
    var_1 = "/!i"
    var_0.login_customer(email=var_1, password=-2759)


def test_407():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_4 = customers_.CustomerAccounts()
    var_4.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_4)


def test_408():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_6 = customers_.CustomerAccounts()
    var_7 = "p! vv\x0by"
    var_8 = "\tc"
    var_6.register_customer(
        name=var_7, email=var_7, phone=var_7, password=(), confirm_password=var_8
    )


def test_409():
    var_0 = customers_.CustomerAccounts()
    var_0.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_0)
    var_9 = customers_.CustomerAccounts()
    var_10 = lambda *args, **kwargs: False
    var_9.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_10,
        new_name=var_10,
        new_email=True,
        new_phone=var_9,
        confirm_password=var_10,
    )


def test_410():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_4 = customers_.CustomerAccounts()
    var_4.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_4)


def test_411():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_13 = customers_.CustomerAccounts()
    var_14 = lambda *args, **kwargs: False
    var_13.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_14,
        new_name=var_14,
        new_email=True,
        new_phone=var_13,
        confirm_password=var_14,
    )


def test_412():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "r].R-zV"
    var_4.login_customer(email=var_5, password=var_5)


def test_413():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_6 = customers_.CustomerAccounts()
    var_7 = "r].R-zV"
    var_6.login_customer(email=var_7, password=var_7)


def test_414():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_4 = customers_.CustomerAccounts()
    var_4.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_4)


def test_415():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_7 = customers_.CustomerAccounts()
    var_7.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_7)
    var_22 = customers_.CustomerAccounts()
    var_23 = "p! vv\x0by"
    var_24 = "\tc"
    var_22.register_customer(
        name=var_23, email=var_23, phone=var_23, password=(), confirm_password=var_24
    )


def test_416():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_6 = customers_.CustomerAccounts()
    var_7 = lambda *args, **kwargs: False
    var_6.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_7,
        new_name=var_7,
        new_email=True,
        new_phone=var_6,
        confirm_password=var_7,
    )
    var_18 = customers_.CustomerAccounts()
    var_19 = "p! vv\x0by"
    var_20 = "\tc"
    var_18.register_customer(
        name=var_19, email=var_19, phone=var_19, password=(), confirm_password=var_20
    )


def test_417():
    var_1 = customers_.CustomerAccounts()
    var_2 = "r].R-zV"
    var_1.login_customer(email=var_2, password=var_2)
    var_13 = customers_.CustomerAccounts()
    var_14 = lambda *args, **kwargs: False
    var_13.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_14,
        new_name=var_14,
        new_email=True,
        new_phone=var_13,
        confirm_password=var_14,
    )


def test_418():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_7 = customers_.CustomerAccounts()
    var_8 = lambda *args, **kwargs: False
    var_7.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_8,
        new_name=var_8,
        new_email=True,
        new_phone=var_7,
        confirm_password=var_8,
    )


def test_419():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )


def test_420():
    var_0 = customers_.CustomerAccounts()
    var_1 = "p! vv\x0by"
    var_2 = "\tc"
    var_0.register_customer(
        name=var_1, email=var_1, phone=var_1, password=(), confirm_password=var_2
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "r].R-zV"
    var_4.login_customer(email=var_5, password=var_5)
    var_10 = customers_.CustomerAccounts()
    var_11 = lambda *args, **kwargs: False
    var_10.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_11,
        new_name=var_11,
        new_email=True,
        new_phone=var_10,
        confirm_password=var_11,
    )


def test_421():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: False
    var_3.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_4,
        new_name=var_4,
        new_email=True,
        new_phone=var_3,
        confirm_password=var_4,
    )


def test_422():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_6 = customers_.CustomerAccounts()
    var_7 = "stock"
    var_8 = "password_hash"
    var_6.login_customer(email=var_7, password=var_8)
    var_19 = customers_.CustomerAccounts()
    var_20 = "p! vv\x0by"
    var_21 = "\tc"
    var_19.register_customer(
        name=var_20, email=var_20, phone=var_20, password=(), confirm_password=var_21
    )


def test_423():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_4 = customers_.CustomerAccounts()
    var_4.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_4)


def test_424():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_5 = "quantity"
    var_0.login_customer(email=var_5, password=var_5)
    var_30 = customers_.CustomerAccounts()
    var_31 = "p! vv\x0by"
    var_32 = "\tc"
    var_30.register_customer(
        name=var_31, email=var_31, phone=var_31, password=(), confirm_password=var_32
    )


def test_425():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: False
    var_3.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_4,
        new_name=var_4,
        new_email=True,
        new_phone=var_3,
        confirm_password=var_4,
    )
    var_9 = customers_.CustomerAccounts()
    var_10 = "p! vv\x0by"
    var_11 = "\tc"
    var_9.register_customer(
        name=var_10, email=var_10, phone=var_10, password=(), confirm_password=var_11
    )


def test_426():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_5 = "quantity"
    var_0.login_customer(email=var_5, password=var_5)


def test_427():
    var_1 = customers_.CustomerAccounts()
    var_2 = "/!i"
    var_1.login_customer(email=var_2, password=-2759)
    var_10 = customers_.CustomerAccounts()
    var_11 = lambda *args, **kwargs: False
    var_10.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_11,
        new_name=var_11,
        new_email=True,
        new_phone=var_10,
        confirm_password=var_11,
    )


def test_428():
    customers_.CustomerAccounts()


def test_429():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_9 = customers_.CustomerAccounts()
    var_10 = lambda *args, **kwargs: False
    var_9.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_10,
        new_name=var_10,
        new_email=True,
        new_phone=var_9,
        confirm_password=var_10,
    )


def test_430():
    var_0 = customers_.CustomerAccounts()
    var_2 = 'D\x0b:ot.Pjte}08^<aam"'
    var_0.login_customer(email=var_2, password=())


def test_431():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_12 = customers_.CustomerAccounts()
    var_13 = lambda *args, **kwargs: False
    var_12.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_13,
        new_name=var_13,
        new_email=True,
        new_phone=var_12,
        confirm_password=var_13,
    )


def test_432():
    customers_.CustomerAccounts()


def test_433():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: False
    var_3.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_4,
        new_name=var_4,
        new_email=True,
        new_phone=var_3,
        confirm_password=var_4,
    )


def test_434():
    var_0 = customers_.CustomerAccounts()
    var_1 = "/!i"
    var_0.login_customer(email=var_1, password=-2759)
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: False
    var_3.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_4,
        new_name=var_4,
        new_email=True,
        new_phone=var_3,
        confirm_password=var_4,
    )


def test_435():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_5 = "failed_attempts"
    var_6 = "QF x\r=]]UJ,e"
    var_0.register_customer(
        name="Selected products removed successfully.",
        email=var_5,
        phone=var_5,
        password=var_6,
        confirm_password=var_6,
    )


def test_436():
    var_0 = customers_.CustomerAccounts()
    var_1 = "/!i"
    var_0.login_customer(email=var_1, password=-2759)
    var_9 = customers_.CustomerAccounts()
    var_10 = lambda *args, **kwargs: False
    var_9.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_10,
        new_name=var_10,
        new_email=True,
        new_phone=var_9,
        confirm_password=var_10,
    )


def test_437():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)


def test_438():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )


def test_439():
    var_0 = customers_.CustomerAccounts()
    var_0.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_0)
    var_6 = customers_.CustomerAccounts()
    var_7 = lambda *args, **kwargs: False
    var_6.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_7,
        new_name=var_7,
        new_email=True,
        new_phone=var_6,
        confirm_password=var_7,
    )


def test_440():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_5 = "quantity"
    var_0.login_customer(email=var_5, password=var_5)


def test_441():
    var_1 = customers_.CustomerAccounts()
    var_2 = "Z*1OVt1\\l'&<"
    var_3 = "vco\n#})t Lr#W(K"
    var_1.login_customer(email=var_2, password=var_3)
    var_5 = customers_.CustomerAccounts()
    var_6 = "F2RO6h~Z<-qB(-woZJ"
    var_7 = "Rn*)c^`}(QY8,pw"
    var_8 = "(s-w2_\tCQNID0txPr|\n"
    var_5.register_customer(
        name=var_6, email=var_7, phone=var_7, password=var_8, confirm_password=var_7
    )
    var_18 = customers_.CustomerAccounts()
    var_19 = lambda *args, **kwargs: False
    var_18.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_19,
        new_name=var_19,
        new_email=True,
        new_phone=var_18,
        confirm_password=var_19,
    )


def test_442():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_9 = customers_.CustomerAccounts()
    var_9.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_9)


def test_443():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_5 = "quantity"
    var_0.login_customer(email=var_5, password=var_5)


def test_444():
    customers_.CustomerAccounts()


def test_445():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )


def test_446():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)


def test_447():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_6 = customers_.CustomerAccounts()
    var_7 = lambda *args, **kwargs: False
    var_6.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_7,
        new_name=var_7,
        new_email=True,
        new_phone=var_6,
        confirm_password=var_7,
    )


def test_448():
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: False
    var_3.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_4,
        new_name=var_4,
        new_email=True,
        new_phone=var_3,
        confirm_password=var_4,
    )
    var_7 = customers_.CustomerAccounts()
    var_7.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_7)
    var_32 = customers_.CustomerAccounts()
    var_33 = "#*"
    var_32.register_customer(
        name=var_33,
        email=var_33,
        phone="'616xMQP%> qD2",
        password=var_33,
        confirm_password=var_33,
    )


def test_449():
    var_0 = customers_.CustomerAccounts()
    var_1 = "#*"
    var_0.register_customer(
        name=var_1,
        email=var_1,
        phone="'616xMQP%> qD2",
        password=var_1,
        confirm_password=var_1,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: False
    var_3.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_4,
        new_name=var_4,
        new_email=True,
        new_phone=var_3,
        confirm_password=var_4,
    )
    var_8 = "quantity"
    var_3.login_customer(email=var_8, password=var_8)


def test_450():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_9 = customers_.CustomerAccounts()
    var_10 = lambda *args, **kwargs: False
    var_9.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_10,
        new_name=var_10,
        new_email=True,
        new_phone=var_9,
        confirm_password=var_10,
    )
    var_16 = customers_.CustomerAccounts()
    var_17 = "F2RO6h~Z<-qB(-woZJ"
    var_18 = "Rn*)c^`}(QY8,pw"
    var_19 = "(s-w2_\tCQNID0txPr|\n"
    var_16.register_customer(
        name=var_17,
        email=var_18,
        phone=var_18,
        password=var_19,
        confirm_password=var_18,
    )


def test_451():
    var_0 = customers_.CustomerAccounts()
    var_1 = "F2RO6h~Z<-qB(-woZJ"
    var_2 = "Rn*)c^`}(QY8,pw"
    var_3 = "(s-w2_\tCQNID0txPr|\n"
    var_0.register_customer(
        name=var_1, email=var_2, phone=var_2, password=var_3, confirm_password=var_2
    )
    var_5 = customers_.CustomerAccounts()
    var_6 = lambda *args, **kwargs: False
    var_5.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_6,
        new_name=var_6,
        new_email=True,
        new_phone=var_5,
        confirm_password=var_6,
    )
    var_13 = customers_.CustomerAccounts()
    var_13.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_13)


def test_452():
    var_0 = customers_.CustomerAccounts()
    var_1 = "p! vv\x0by"
    var_2 = "\tc"
    var_0.register_customer(
        name=var_1, email=var_1, phone=var_1, password=(), confirm_password=var_2
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "Z*1OVt1\\l'&<"
    var_6 = "vco\n#})t Lr#W(K"
    var_4.login_customer(email=var_5, password=var_6)


def test_453():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_5 = customers_.CustomerAccounts()
    var_6 = "#*"
    var_5.register_customer(
        name=var_6,
        email=var_6,
        phone="'616xMQP%> qD2",
        password=var_6,
        confirm_password=var_6,
    )
    var_12 = customers_.CustomerAccounts()
    var_12.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_12)


def test_454():
    var_0 = customers_.CustomerAccounts()
    var_0.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_0)
    var_8 = customers_.CustomerAccounts()
    var_9 = lambda *args, **kwargs: False
    var_8.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_9,
        new_name=var_9,
        new_email=True,
        new_phone=var_8,
        confirm_password=var_9,
    )


def test_455():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_6 = customers_.CustomerAccounts()
    var_7 = "/!i"
    var_6.login_customer(email=var_7, password=-2759)


def test_456():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_5 = "quantity"
    var_0.login_customer(email=var_5, password=var_5)


def test_457():
    var_0 = customers_.CustomerAccounts()
    var_1 = "Z*1OVt1\\l'&<"
    var_2 = "vco\n#})t Lr#W(K"
    var_0.login_customer(email=var_1, password=var_2)
    var_4 = customers_.CustomerAccounts()
    var_5 = lambda *args, **kwargs: False
    var_4.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_5,
        new_name=var_5,
        new_email=True,
        new_phone=var_4,
        confirm_password=var_5,
    )


def test_458():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_5 = "quantity"
    var_0.login_customer(email=var_5, password=var_5)


def test_459():
    customers_.CustomerAccounts()


def test_460():
    customers_.CustomerAccounts()


def test_461():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: False
    var_3.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_4,
        new_name=var_4,
        new_email=True,
        new_phone=var_3,
        confirm_password=var_4,
    )
    var_43 = customers_.CustomerAccounts()
    var_44 = "p! vv\x0by"
    var_45 = "\tc"
    var_43.register_customer(
        name=var_44, email=var_44, phone=var_44, password=(), confirm_password=var_45
    )


def test_462():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_6 = customers_.CustomerAccounts()
    var_11 = "quantity"
    var_6.login_customer(email=var_11, password=var_11)


def test_463():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_4 = customers_.CustomerAccounts()
    var_4.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_4)


def test_464():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_6 = customers_.CustomerAccounts()
    var_7 = lambda *args, **kwargs: False
    var_6.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_7,
        new_name=var_7,
        new_email=True,
        new_phone=var_6,
        confirm_password=var_7,
    )


def test_465():
    var_2 = customers_.CustomerAccounts()
    var_3 = "r].R-zV"
    var_2.login_customer(email=var_3, password=var_3)
    var_9 = customers_.CustomerAccounts()
    var_11 = "#%B\n{29)a:S2&"
    var_12 = "transaction_id:health and beauty"
    var_13 = '\tzT&""PQ#(rDYJJ'
    var_9.register_customer(
        name=var_11, email=var_12, phone=var_13, password=var_13, confirm_password=True
    )


def test_466():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_6 = customers_.CustomerAccounts()
    var_7 = lambda *args, **kwargs: False
    var_6.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_7,
        new_name=var_7,
        new_email=True,
        new_phone=var_6,
        confirm_password=var_7,
    )


def test_467():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_9 = customers_.CustomerAccounts()
    var_10 = lambda *args, **kwargs: False
    var_9.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_10,
        new_name=var_10,
        new_email=True,
        new_phone=var_9,
        confirm_password=var_10,
    )


def test_468():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_4 = customers_.CustomerAccounts()
    var_4.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_4)
    var_33 = customers_.CustomerAccounts()
    var_34 = "p! vv\x0by"
    var_35 = "\tc"
    var_33.register_customer(
        name=var_34, email=var_34, phone=var_34, password=(), confirm_password=var_35
    )


def test_469():
    var_0 = customers_.CustomerAccounts()
    var_1 = "p! vv\x0by"
    var_2 = "\tc"
    var_0.register_customer(
        name=var_1, email=var_1, phone=var_1, password=(), confirm_password=var_2
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = lambda *args, **kwargs: False
    var_4.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_5,
        new_name=var_5,
        new_email=True,
        new_phone=var_4,
        confirm_password=var_5,
    )
    var_9 = customers_.CustomerAccounts()
    var_9.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_9)


def test_470():
    var_0 = customers_.CustomerAccounts()
    var_1 = "#*"
    var_0.register_customer(
        name=var_1,
        email=var_1,
        phone="'616xMQP%> qD2",
        password=var_1,
        confirm_password=var_1,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: False
    var_3.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_4,
        new_name=var_4,
        new_email=True,
        new_phone=var_3,
        confirm_password=var_4,
    )
    var_8 = customers_.CustomerAccounts()
    var_9 = "stock"
    var_10 = "password_hash"
    var_8.login_customer(email=var_9, password=var_10)


def test_471():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_4 = customers_.CustomerAccounts()
    var_4.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_4)


def test_472():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_5 = "quantity"
    var_0.login_customer(email=var_5, password=var_5)
    var_24 = customers_.CustomerAccounts()
    var_25 = "Z*1OVt1\\l'&<"
    var_26 = "vco\n#})t Lr#W(K"
    var_24.register_customer(
        name=var_25,
        email="weight",
        phone=var_26,
        password=var_26,
        confirm_password=var_26,
    )


def test_473():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: False
    var_3.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_4,
        new_name=var_4,
        new_email=True,
        new_phone=var_3,
        confirm_password=var_4,
    )


def test_474():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_19 = customers_.CustomerAccounts()
    var_20 = lambda *args, **kwargs: False
    var_19.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_20,
        new_name=var_20,
        new_email=True,
        new_phone=var_19,
        confirm_password=var_20,
    )
    var_31 = customers_.CustomerAccounts()
    var_32 = "#*"
    var_31.register_customer(
        name=var_32,
        email=var_32,
        phone="'616xMQP%> qD2",
        password=var_32,
        confirm_password=var_32,
    )


def test_475():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: False
    var_3.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_4,
        new_name=var_4,
        new_email=True,
        new_phone=var_3,
        confirm_password=var_4,
    )


def test_476():
    customers_.CustomerAccounts()


def test_477():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_4 = customers_.CustomerAccounts()
    var_4.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_4)


def test_478():
    var_0 = customers_.CustomerAccounts()
    var_1 = "/!i"
    var_0.login_customer(email=var_1, password=-2759)
    var_15 = customers_.CustomerAccounts()
    var_16 = lambda *args, **kwargs: False
    var_15.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_16,
        new_name=var_16,
        new_email=True,
        new_phone=var_15,
        confirm_password=var_16,
    )


def test_479():
    var_0 = customers_.CustomerAccounts()
    var_1 = "F2RO6h~Z<-qB(-woZJ"
    var_2 = "Rn*)c^`}(QY8,pw"
    var_3 = "(s-w2_\tCQNID0txPr|\n"
    var_4 = var_0.register_customer(
        name=var_1, email=var_2, phone=var_2, password=var_3, confirm_password=var_2
    )
    var_5 = tuple
    var_0.update_customer(
        email="",
        current_password=["Customer name is required"],
        new_name=var_5,
        new_email=2293,
        new_phone=var_4,
    )


def test_480():
    var_0 = customers_.CustomerAccounts()
    var_1 = "/!i"
    var_0.login_customer(email=var_1, password=-2759)
    var_5 = customers_.CustomerAccounts()
    var_6 = lambda *args, **kwargs: False
    var_5.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_6,
        new_name=var_6,
        new_email=True,
        new_phone=var_5,
        confirm_password=var_6,
    )


def test_481():
    var_0 = customers_.CustomerAccounts()
    var_1 = "t\x0c)pUhI"
    var_2 = "Invalid product information."
    var_0.register_customer(
        name=var_1, email=var_1, phone=var_2, password=var_1, confirm_password=var_2
    )


def test_482():
    var_0 = customers_.CustomerAccounts()
    var_1 = "F2RO6h~Z<-qB(-woZJ"
    var_2 = "Rn*)c^`}(QY8,pw"
    var_3 = "(s-w2_\tCQNID0txPr|\n"
    var_0.register_customer(
        name=var_1, email=var_2, phone=var_2, password=var_3, confirm_password=var_2
    )
    var_5 = customers_.CustomerAccounts()
    var_5.update_customer(
        email="Password must contain a number4Item updated and basket total recalculated.4other",
        current_password=var_5,
        new_name=complex(1336.3036, 2998.0),
        new_email=var_5,
        new_phone=var_5,
    )
    var_7 = customers_.CustomerAccounts()
    var_8 = "r].R-zV"
    var_7.login_customer(email=var_8, password=var_8)
    var_22 = "`::ks:;K*nb F)'"
    var_5.login_customer(email=var_22, password=False)


def test_483():
    var_0 = customers_.CustomerAccounts()
    var_0.update_customer(
        email="Password must contain a number4Item updated and basket total recalculated.4other",
        current_password=var_0,
        new_name=complex(1336.3036, 2998.0),
        new_email=var_0,
        new_phone=var_0,
    )
    var_2 = customers_.CustomerAccounts()
    var_3 = "p! vv\x0by"
    var_4 = "\tc"
    var_2.register_customer(
        name=var_3, email=var_3, phone=var_3, password=(), confirm_password=var_4
    )
    var_16 = customers_.CustomerAccounts()
    var_17 = "r].R-zV"
    var_16.login_customer(email=var_17, password=var_17)


def test_484():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_7 = customers_.CustomerAccounts()
    var_8 = lambda *args, **kwargs: False
    var_7.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_8,
        new_name=var_8,
        new_email=True,
        new_phone=var_7,
        confirm_password=var_8,
    )


def test_485():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_6 = customers_.CustomerAccounts()
    var_7 = lambda *args, **kwargs: False
    var_6.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_7,
        new_name=var_7,
        new_email=True,
        new_phone=var_6,
        confirm_password=var_7,
    )
    var_11 = customers_.CustomerAccounts()
    var_12 = "Z*1OVt1\\l'&<"
    var_13 = "vco\n#})t Lr#W(K"
    var_11.register_customer(
        name=var_12,
        email="weight",
        phone=var_13,
        password=var_13,
        confirm_password=var_13,
    )


def test_486():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_5 = "quantity"
    var_0.login_customer(email=var_5, password=var_5)
    var_25 = customers_.CustomerAccounts()
    var_26 = "p! vv\x0by"
    var_27 = "\tc"
    var_25.register_customer(
        name=var_26, email=var_26, phone=var_26, password=(), confirm_password=var_27
    )


def test_487():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "r].R-zV"
    var_3.login_customer(email=var_4, password=var_4)


def test_488():
    var_0 = customers_.CustomerAccounts()
    var_1 = "stock"
    var_2 = "password_hash"
    var_0.login_customer(email=var_1, password=var_2)
    var_4 = customers_.CustomerAccounts()
    var_4.update_customer(
        email="Password must contain a number4Item updated and basket total recalculated.4other",
        current_password=var_4,
        new_name=complex(1336.3036, 2998.0),
        new_email=var_4,
        new_phone=var_4,
    )


def test_489():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_6 = customers_.CustomerAccounts()
    var_6.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_6)
    var_9 = customers_.CustomerAccounts()
    var_10 = "F2RO6h~Z<-qB(-woZJ"
    var_11 = "Rn*)c^`}(QY8,pw"
    var_12 = "(s-w2_\tCQNID0txPr|\n"
    var_9.register_customer(
        name=var_10,
        email=var_11,
        phone=var_11,
        password=var_12,
        confirm_password=var_11,
    )


def test_490():
    var_0 = customers_.CustomerAccounts()
    var_0.update_customer(
        email="Password must contain a number4Item updated and basket total recalculated.4other",
        current_password=var_0,
        new_name=complex(1336.3036, 2998.0),
        new_email=var_0,
        new_phone=var_0,
    )
    var_2 = customers_.CustomerAccounts()
    var_3 = "r].R-zV"
    var_2.login_customer(email=var_3, password=var_3)


def test_491():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "r].R-zV"
    var_3.login_customer(email=var_4, password=var_4)
    var_6 = customers_.CustomerAccounts()
    var_7 = "#*"
    var_6.register_customer(
        name=var_7,
        email=var_7,
        phone="'616xMQP%> qD2",
        password=var_7,
        confirm_password=var_7,
    )


def test_492():
    var_0 = customers_.CustomerAccounts()
    var_1 = ". "
    var_2 = bool
    var_0.login_customer(email=var_1, password=var_2)


def test_493():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_9 = customers_.CustomerAccounts()
    var_10 = lambda *args, **kwargs: False
    var_9.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_10,
        new_name=var_10,
        new_email=True,
        new_phone=var_9,
        confirm_password=var_10,
    )
    var_22 = customers_.CustomerAccounts()
    var_23 = "p! vv\x0by"
    var_24 = "\tc"
    var_22.register_customer(
        name=var_23, email=var_23, phone=var_23, password=(), confirm_password=var_24
    )


def test_494():
    customers_.CustomerAccounts()


def test_495():
    var_0 = customers_.CustomerAccounts()
    var_1 = "p! vv\x0by"
    var_2 = "\tc"
    var_0.register_customer(
        name=var_1, email=var_1, phone=var_1, password=(), confirm_password=var_2
    )
    var_6 = customers_.CustomerAccounts()
    var_6.update_customer(
        email="Password must contain a number4Item updated and basket total recalculated.4other",
        current_password=var_6,
        new_name=complex(1336.3036, 2998.0),
        new_email=var_6,
        new_phone=var_6,
    )
    var_9 = customers_.CustomerAccounts()
    var_9.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_9)


def test_496():
    var_0 = customers_.CustomerAccounts()
    var_1 = "#*"
    var_0.register_customer(
        name=var_1,
        email=var_1,
        phone="'616xMQP%> qD2",
        password=var_1,
        confirm_password=var_1,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "/!i"
    var_3.login_customer(email=var_4, password=-2759)
    var_19 = customers_.CustomerAccounts()
    var_19.update_customer(
        email="Password must contain a number4Item updated and basket total recalculated.4other",
        current_password=var_19,
        new_name=complex(1336.3036, 2998.0),
        new_email=var_19,
        new_phone=var_19,
    )


def test_497():
    var_1 = customers_.CustomerAccounts()
    var_2 = lambda *args, **kwargs: False
    var_1.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_2,
        new_name=var_2,
        new_email=True,
        new_phone=var_1,
        confirm_password=var_2,
    )


def test_498():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_6 = customers_.CustomerAccounts()
    var_6.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_6)


def test_499():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_6 = customers_.CustomerAccounts()
    var_7 = "#*"
    var_6.register_customer(
        name=var_7,
        email=var_7,
        phone="'616xMQP%> qD2",
        password=var_7,
        confirm_password=var_7,
    )


def test_500():
    customers_.CustomerAccounts()


def test_501():
    var_0 = customers_.CustomerAccounts()
    var_1 = "#*"
    var_0.register_customer(
        name=var_1,
        email=var_1,
        phone="'616xMQP%> qD2",
        password=var_1,
        confirm_password=var_1,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "r].R-zV"
    var_3.login_customer(email=var_4, password=var_4)
    var_15 = customers_.CustomerAccounts()
    var_16 = lambda *args, **kwargs: False
    var_15.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_16,
        new_name=var_16,
        new_email=True,
        new_phone=var_15,
        confirm_password=var_16,
    )


def test_502():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )


def test_503():
    var_0 = customers_.CustomerAccounts()
    var_1 = "/!i"
    var_0.login_customer(email=var_1, password=-2759)
    var_18 = customers_.CustomerAccounts()
    var_19 = lambda *args, **kwargs: False
    var_18.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_19,
        new_name=var_19,
        new_email=True,
        new_phone=var_18,
        confirm_password=var_19,
    )
    var_24 = customers_.CustomerAccounts()
    var_25 = "F2RO6h~Z<-qB(-woZJ"
    var_26 = "Rn*)c^`}(QY8,pw"
    var_27 = "(s-w2_\tCQNID0txPr|\n"
    var_24.register_customer(
        name=var_25,
        email=var_26,
        phone=var_26,
        password=var_27,
        confirm_password=var_26,
    )


def test_504():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_10 = customers_.CustomerAccounts()
    var_11 = lambda *args, **kwargs: False
    var_10.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_11,
        new_name=var_11,
        new_email=True,
        new_phone=var_10,
        confirm_password=var_11,
    )


def test_505():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_4 = customers_.CustomerAccounts()
    var_4.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_4)


def test_506():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: False
    var_3.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_4,
        new_name=var_4,
        new_email=True,
        new_phone=var_3,
        confirm_password=var_4,
    )


def test_507():
    var_0 = customers_.CustomerAccounts()
    var_1 = "/!i"
    var_0.login_customer(email=var_1, password=-2759)
    var_6 = customers_.CustomerAccounts()
    var_7 = lambda *args, **kwargs: False
    var_6.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_7,
        new_name=var_7,
        new_email=True,
        new_phone=var_6,
        confirm_password=var_7,
    )


def test_508():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_5 = "quantity"
    var_0.login_customer(email=var_5, password=var_5)
    var_32 = customers_.CustomerAccounts()
    var_33 = "Z*1OVt1\\l'&<"
    var_34 = "vco\n#})t Lr#W(K"
    var_32.register_customer(
        name=var_33,
        email="weight",
        phone=var_34,
        password=var_34,
        confirm_password=var_34,
    )


def test_509():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_11 = customers_.CustomerAccounts()
    var_12 = "r].R-zV"
    var_11.login_customer(email=var_12, password=var_12)
    var_33 = customers_.CustomerAccounts()
    var_34 = "F2RO6h~Z<-qB(-woZJ"
    var_35 = "Rn*)c^`}(QY8,pw"
    var_36 = "(s-w2_\tCQNID0txPr|\n"
    var_33.register_customer(
        name=var_34,
        email=var_35,
        phone=var_35,
        password=var_36,
        confirm_password=var_35,
    )


def test_510():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_5 = customers_.CustomerAccounts()
    var_6 = "F2RO6h~Z<-qB(-woZJ"
    var_7 = "Rn*)c^`}(QY8,pw"
    var_8 = "(s-w2_\tCQNID0txPr|\n"
    var_5.register_customer(
        name=var_6, email=var_7, phone=var_7, password=var_8, confirm_password=var_7
    )


def test_511():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_5 = "quantity"
    var_0.login_customer(email=var_5, password=var_5)


def test_512():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_5 = customers_.CustomerAccounts()
    var_10 = "quantity"
    var_5.login_customer(email=var_10, password=var_10)


def test_513():
    var_0 = customers_.CustomerAccounts()
    var_1 = "F2RO6h~Z<-qB(-woZJ"
    var_2 = "Rn*)c^`}(QY8,pw"
    var_3 = "(s-w2_\tCQNID0txPr|\n"
    var_0.register_customer(
        name=var_1, email=var_2, phone=var_2, password=var_3, confirm_password=var_2
    )
    var_5 = customers_.CustomerAccounts()
    var_6 = "r].R-zV"
    var_5.login_customer(email=var_6, password=var_6)
    var_10 = customers_.CustomerAccounts()
    var_11 = lambda *args, **kwargs: False
    var_10.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_11,
        new_name=var_11,
        new_email=True,
        new_phone=var_10,
        confirm_password=var_11,
    )


def test_514():
    var_0 = customers_.CustomerAccounts()
    var_0.update_customer(
        email="Password must contain a number4Item updated and basket total recalculated.4other",
        current_password=var_0,
        new_name=complex(1336.3036, 2998.0),
        new_email=var_0,
        new_phone=var_0,
    )


def test_515():
    var_0 = customers_.CustomerAccounts()
    var_1 = "#*"
    var_0.register_customer(
        name=var_1,
        email=var_1,
        phone="'616xMQP%> qD2",
        password=var_1,
        confirm_password=var_1,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: False
    var_3.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_4,
        new_name=var_4,
        new_email=True,
        new_phone=var_3,
        confirm_password=var_4,
    )
    var_11 = customers_.CustomerAccounts()
    var_12 = "/!i"
    var_11.login_customer(email=var_12, password=-2759)


def test_516():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_5 = customers_.CustomerAccounts()
    var_6 = "/!i"
    var_5.login_customer(email=var_6, password=-2759)
    var_8 = customers_.CustomerAccounts()
    var_9 = "p! vv\x0by"
    var_10 = "\tc"
    var_8.register_customer(
        name=var_9, email=var_9, phone=var_9, password=(), confirm_password=var_10
    )


def test_517():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_4 = customers_.CustomerAccounts()
    var_4.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_4)


def test_518():
    customers_.CustomerAccounts()


def test_519():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_8 = customers_.CustomerAccounts()
    var_9 = "stock"
    var_10 = "password_hash"
    var_8.login_customer(email=var_9, password=var_10)


def test_520():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "/!i"
    var_4.login_customer(email=var_5, password=-2759)
    var_13 = customers_.CustomerAccounts()
    var_14 = "p! vv\x0by"
    var_15 = "\tc"
    var_13.register_customer(
        name=var_14, email=var_14, phone=var_14, password=(), confirm_password=var_15
    )


def test_521():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_9 = customers_.CustomerAccounts()
    var_10 = lambda *args, **kwargs: False
    var_9.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_10,
        new_name=var_10,
        new_email=True,
        new_phone=var_9,
        confirm_password=var_10,
    )
    var_25 = customers_.CustomerAccounts()
    var_26 = "F2RO6h~Z<-qB(-woZJ"
    var_27 = "Rn*)c^`}(QY8,pw"
    var_28 = "(s-w2_\tCQNID0txPr|\n"
    var_25.register_customer(
        name=var_26,
        email=var_27,
        phone=var_27,
        password=var_28,
        confirm_password=var_27,
    )


def test_522():
    var_0 = customers_.CustomerAccounts()
    var_1 = "F2RO6h~Z<-qB(-woZJ"
    var_2 = "Rn*)c^`}(QY8,pw"
    var_3 = "(s-w2_\tCQNID0txPr|\n"
    var_0.register_customer(
        name=var_1, email=var_2, phone=var_2, password=var_3, confirm_password=var_2
    )
    var_7 = customers_.CustomerAccounts()
    var_7.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_7)
    var_16 = customers_.CustomerAccounts()
    var_17 = lambda *args, **kwargs: False
    var_16.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_17,
        new_name=var_17,
        new_email=True,
        new_phone=var_16,
        confirm_password=var_17,
    )


def test_523():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_3 = customers_.CustomerAccounts()
    var_5 = "Cc\\FlI"
    var_3.login_customer(email=var_5, password=var_5)
    var_23 = customers_.CustomerAccounts()
    var_26 = "Customer information updated successfully5shopper_id5price_per_kg"
    var_23.login_customer(email=var_26, password=False)
    var_37 = customers_.CustomerAccounts()
    var_38 = "F2RO6h~Z<-qB(-woZJ"
    var_39 = "Rn*)c^`}(QY8,pw"
    var_40 = "(s-w2_\tCQNID0txPr|\n"
    var_37.register_customer(
        name=var_38,
        email=var_39,
        phone=var_39,
        password=var_40,
        confirm_password=var_39,
    )


def test_524():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_3 = "Customer information updated successfully5shopper_id5price_per_kg"
    var_0.login_customer(email=var_3, password=False)


def test_525():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_14 = customers_.CustomerAccounts()
    var_15 = lambda *args, **kwargs: False
    var_14.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_15,
        new_name=var_15,
        new_email=True,
        new_phone=var_14,
        confirm_password=var_15,
    )


def test_526():
    customers_.CustomerAccounts()


def test_527():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_15 = customers_.CustomerAccounts()
    var_16 = lambda *args, **kwargs: False
    var_15.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_16,
        new_name=var_16,
        new_email=True,
        new_phone=var_15,
        confirm_password=var_16,
    )


def test_528():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_5 = customers_.CustomerAccounts()
    var_6 = lambda *args, **kwargs: False
    var_5.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_6,
        new_name=var_6,
        new_email=True,
        new_phone=var_5,
        confirm_password=var_6,
    )
    var_8 = customers_.CustomerAccounts()
    var_11 = "Customer information updated successfully5shopper_id5price_per_kg"
    var_8.login_customer(email=var_11, password=False)


def test_529():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_5 = "quantity"
    var_0.login_customer(email=var_5, password=var_5)


def test_530():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_5 = "quantity"
    var_0.login_customer(email=var_5, password=var_5)


def test_531():
    var_0 = customers_.CustomerAccounts()
    var_0.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_0)
    var_2 = customers_.CustomerAccounts()
    var_3 = lambda *args, **kwargs: False
    var_2.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_3,
        new_name=var_3,
        new_email=True,
        new_phone=var_2,
        confirm_password=var_3,
    )


def test_532():
    var_0 = customers_.CustomerAccounts()
    var_0.update_customer(
        email="Password must contain a number4Item updated and basket total recalculated.4other",
        current_password=var_0,
        new_name=complex(1336.3036, 2998.0),
        new_email=var_0,
        new_phone=var_0,
    )
    var_5 = customers_.CustomerAccounts()
    var_7 = "Cc\\FlI"
    var_5.login_customer(email=var_7, password=var_7)


def test_533():
    var_0 = customers_.CustomerAccounts()
    var_0.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_0)
    var_2 = customers_.CustomerAccounts()
    var_3 = lambda *args, **kwargs: False
    var_2.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_3,
        new_name=var_3,
        new_email=True,
        new_phone=var_2,
        confirm_password=var_3,
    )


def test_534():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_6 = customers_.CustomerAccounts()
    var_7 = lambda *args, **kwargs: False
    var_6.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_7,
        new_name=var_7,
        new_email=True,
        new_phone=var_6,
        confirm_password=var_7,
    )


def test_535():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_5 = "quantity"
    var_0.login_customer(email=var_5, password=var_5)
    var_9 = customers_.CustomerAccounts()
    var_10 = "p! vv\x0by"
    var_11 = "\tc"
    var_9.register_customer(
        name=var_10, email=var_10, phone=var_10, password=(), confirm_password=var_11
    )


def test_536():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_7 = customers_.CustomerAccounts()
    var_7.update_customer(
        email="Password must contain a number4Item updated and basket total recalculated.4other",
        current_password=var_7,
        new_name=complex(1336.3036, 2998.0),
        new_email=var_7,
        new_phone=var_7,
    )
    var_9 = customers_.CustomerAccounts()
    var_10 = "F2RO6h~Z<-qB(-woZJ"
    var_11 = "Rn*)c^`}(QY8,pw"
    var_12 = "(s-w2_\tCQNID0txPr|\n"
    var_9.register_customer(
        name=var_10,
        email=var_11,
        phone=var_11,
        password=var_12,
        confirm_password=var_11,
    )


def test_537():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_5 = customers_.CustomerAccounts()
    var_6 = "r].R-zV"
    var_5.login_customer(email=var_6, password=var_6)


def test_538():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_4 = customers_.CustomerAccounts()
    var_9 = "quantity"
    var_4.login_customer(email=var_9, password=var_9)


def test_539():
    customers_.CustomerAccounts()


def test_540():
    var_0 = customers_.CustomerAccounts()
    var_1 = "#*"
    var_0.register_customer(
        name=var_1,
        email=var_1,
        phone="'616xMQP%> qD2",
        password=var_1,
        confirm_password=var_1,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: False
    var_3.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_4,
        new_name=var_4,
        new_email=True,
        new_phone=var_3,
        confirm_password=var_4,
    )
    var_13 = customers_.CustomerAccounts()
    var_14 = "/!i"
    var_13.login_customer(email=var_14, password=-2759)


def test_541():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_6 = customers_.CustomerAccounts()
    var_7 = "F2RO6h~Z<-qB(-woZJ"
    var_8 = "Rn*)c^`}(QY8,pw"
    var_9 = "(s-w2_\tCQNID0txPr|\n"
    var_6.register_customer(
        name=var_7, email=var_8, phone=var_8, password=var_9, confirm_password=var_8
    )
    var_15 = customers_.CustomerAccounts()
    var_16 = lambda *args, **kwargs: False
    var_15.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_16,
        new_name=var_16,
        new_email=True,
        new_phone=var_15,
        confirm_password=var_16,
    )


def test_542():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: False
    var_3.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_4,
        new_name=var_4,
        new_email=True,
        new_phone=var_3,
        confirm_password=var_4,
    )


def test_543():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_3 = customers_.CustomerAccounts()
    var_5 = "Cc\\FlI"
    var_3.login_customer(email=var_5, password=var_5)
    var_25 = customers_.CustomerAccounts()
    var_26 = "F2RO6h~Z<-qB(-woZJ"
    var_27 = "Rn*)c^`}(QY8,pw"
    var_28 = "(s-w2_\tCQNID0txPr|\n"
    var_25.register_customer(
        name=var_26,
        email=var_27,
        phone=var_27,
        password=var_28,
        confirm_password=var_27,
    )


def test_544():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_7 = customers_.CustomerAccounts()
    var_8 = lambda *args, **kwargs: False
    var_7.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_8,
        new_name=var_8,
        new_email=True,
        new_phone=var_7,
        confirm_password=var_8,
    )


def test_545():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )


def test_546():
    var_0 = customers_.CustomerAccounts()
    var_1 = "p! vv\x0by"
    var_2 = "\tc"
    var_0.register_customer(
        name=var_1, email=var_1, phone=var_1, password=(), confirm_password=var_2
    )


def test_547():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )


def test_548():
    var_0 = customers_.CustomerAccounts()
    var_1 = "p! vv\x0by"
    var_2 = "\tc"
    var_0.register_customer(
        name=var_1, email=var_1, phone=var_1, password=(), confirm_password=var_2
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = lambda *args, **kwargs: False
    var_4.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_5,
        new_name=var_5,
        new_email=True,
        new_phone=var_4,
        confirm_password=var_5,
    )
    var_9 = "quantity"
    var_4.login_customer(email=var_9, password=var_9)


def test_549():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)


def test_550():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_5 = "quantity"
    var_0.login_customer(email=var_5, password=var_5)
    var_17 = customers_.CustomerAccounts()
    var_18 = "F2RO6h~Z<-qB(-woZJ"
    var_19 = "Rn*)c^`}(QY8,pw"
    var_20 = "(s-w2_\tCQNID0txPr|\n"
    var_17.register_customer(
        name=var_18,
        email=var_19,
        phone=var_19,
        password=var_20,
        confirm_password=var_19,
    )


def test_551():
    var_0 = customers_.CustomerAccounts()
    var_1 = "F2RO6h~Z<-qB(-woZJ"
    var_2 = "Rn*)c^`}(QY8,pw"
    var_3 = "(s-w2_\tCQNID0txPr|\n"
    var_0.register_customer(
        name=var_1, email=var_2, phone=var_2, password=var_3, confirm_password=var_2
    )
    var_5 = customers_.CustomerAccounts()
    var_6 = lambda *args, **kwargs: False
    var_5.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_6,
        new_name=var_6,
        new_email=True,
        new_phone=var_5,
        confirm_password=var_6,
    )
    var_8 = customers_.CustomerAccounts()
    var_10 = "Cc\\FlI"
    var_8.login_customer(email=var_10, password=var_10)
    var_15 = customers_.CustomerAccounts()
    var_33 = "quantity"
    var_15.login_customer(email=var_33, password=set())


def test_552():
    var_0 = customers_.CustomerAccounts()
    var_1 = "Z*1OVt1\\l'&<"
    var_2 = "vco\n#})t Lr#W(K"
    var_0.login_customer(email=var_1, password=var_2)
    var_4 = customers_.CustomerAccounts()
    var_5 = lambda *args, **kwargs: False
    var_4.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_5,
        new_name=var_5,
        new_email=True,
        new_phone=var_4,
        confirm_password=var_5,
    )


def test_553():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_8 = customers_.CustomerAccounts()
    var_9 = lambda *args, **kwargs: False
    var_8.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_9,
        new_name=var_9,
        new_email=True,
        new_phone=var_8,
        confirm_password=var_9,
    )


def test_554():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_5 = customers_.CustomerAccounts()
    var_6 = "r].R-zV"
    var_5.login_customer(email=var_6, password=var_6)
    var_8 = customers_.CustomerAccounts()
    var_9 = "p! vv\x0by"
    var_10 = "\tc"
    var_8.register_customer(
        name=var_9, email=var_9, phone=var_9, password=(), confirm_password=var_10
    )


def test_555():
    var_0 = customers_.CustomerAccounts()
    var_1 = "Z*1OVt1\\l'&<"
    var_2 = "vco\n#})t Lr#W(K"
    var_0.login_customer(email=var_1, password=var_2)
    var_4 = customers_.CustomerAccounts()
    var_5 = "#*"
    var_4.register_customer(
        name=var_5,
        email=var_5,
        phone="'616xMQP%> qD2",
        password=var_5,
        confirm_password=var_5,
    )
    var_7 = customers_.CustomerAccounts()
    var_7.update_customer(
        email="Password must contain a number4Item updated and basket total recalculated.4other",
        current_password=var_7,
        new_name=complex(1336.3036, 2998.0),
        new_email=var_7,
        new_phone=var_7,
    )


def test_556():
    var_2 = customers_.CustomerAccounts()
    var_3 = lambda *args, **kwargs: False
    var_2.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_3,
        new_name=var_3,
        new_email=True,
        new_phone=var_2,
        confirm_password=var_3,
    )
    var_6 = customers_.CustomerAccounts()
    var_11 = "quantity"
    var_6.login_customer(email=var_11, password=var_11)
    var_14 = customers_.CustomerAccounts()
    var_15 = "#*"
    var_14.register_customer(
        name=var_15,
        email=var_15,
        phone="'616xMQP%> qD2",
        password=var_15,
        confirm_password=var_15,
    )


def test_557():
    var_0 = customers_.CustomerAccounts()
    var_1 = "Z*1OVt1\\l'&<"
    var_2 = "vco\n#})t Lr#W(K"
    var_0.login_customer(email=var_1, password=var_2)
    var_7 = customers_.CustomerAccounts()
    var_8 = lambda *args, **kwargs: False
    var_7.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_8,
        new_name=var_8,
        new_email=True,
        new_phone=var_7,
        confirm_password=var_8,
    )


def test_558():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_5 = customers_.CustomerAccounts()
    var_6 = lambda *args, **kwargs: False
    var_5.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_6,
        new_name=var_6,
        new_email=True,
        new_phone=var_5,
        confirm_password=var_6,
    )


def test_559():
    var_2 = customers_.CustomerAccounts()
    var_3 = "r].R-zV"
    var_2.login_customer(email=var_3, password=var_3)
    var_11 = customers_.CustomerAccounts()
    var_12 = lambda *args, **kwargs: False
    var_11.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_12,
        new_name=var_12,
        new_email=True,
        new_phone=var_11,
        confirm_password=var_12,
    )


def test_560():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )


def test_561():
    customers_.CustomerAccounts()


def test_562():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_5 = "quantity"
    var_0.login_customer(email=var_5, password=var_5)


def test_563():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_3 = customers_.CustomerAccounts()
    var_5 = "Cc\\FlI"
    var_3.login_customer(email=var_5, password=var_5)


def test_564():
    var_0 = customers_.CustomerAccounts()
    var_1 = "Z*1OVt1\\l'&<"
    var_2 = "vco\n#})t Lr#W(K"
    var_0.login_customer(email=var_1, password=var_2)
    var_4 = customers_.CustomerAccounts()
    var_5 = lambda *args, **kwargs: False
    var_4.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_5,
        new_name=var_5,
        new_email=True,
        new_phone=var_4,
        confirm_password=var_5,
    )
    var_23 = customers_.CustomerAccounts()
    var_26 = "Customer information updated successfully5shopper_id5price_per_kg"
    var_23.login_customer(email=var_26, password=False)


def test_565():
    var_2 = customers_.CustomerAccounts()
    var_3 = lambda *args, **kwargs: False
    var_2.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_3,
        new_name=var_3,
        new_email=True,
        new_phone=var_2,
        confirm_password=var_3,
    )
    var_9 = customers_.CustomerAccounts()
    var_11 = "Cc\\FlI"
    var_9.login_customer(email=var_11, password=var_11)
    var_23 = customers_.CustomerAccounts()
    var_24 = "p! vv\x0by"
    var_25 = "\tc"
    var_23.register_customer(
        name=var_24, email=var_24, phone=var_24, password=(), confirm_password=var_25
    )


def test_566():
    customers_.CustomerAccounts()


def test_567():
    var_0 = customers_.CustomerAccounts()
    var_1 = "#*"
    var_0.register_customer(
        name=var_1,
        email=var_1,
        phone="'616xMQP%> qD2",
        password=var_1,
        confirm_password=var_1,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "r].R-zV"
    var_3.login_customer(email=var_4, password=var_4)
    var_15 = customers_.CustomerAccounts()
    var_16 = lambda *args, **kwargs: False
    var_15.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_16,
        new_name=var_16,
        new_email=True,
        new_phone=var_15,
        confirm_password=var_16,
    )


def test_568():
    customers_.CustomerAccounts()


def test_569():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)


def test_570():
    var_0 = customers_.CustomerAccounts()
    var_1 = "#*"
    var_0.register_customer(
        name=var_1,
        email=var_1,
        phone="'616xMQP%> qD2",
        password=var_1,
        confirm_password=var_1,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: False
    var_3.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_4,
        new_name=var_4,
        new_email=True,
        new_phone=var_3,
        confirm_password=var_4,
    )
    var_8 = "quantity"
    var_3.login_customer(email=var_8, password=var_8)


def test_571():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )


def test_572():
    var_0 = customers_.CustomerAccounts()
    var_1 = "Total £4Cannot change barcode while stock is reserved"
    var_2 = "W"
    var_0.login_customer(email=var_1, password=var_2)
    var_4 = customers_.CustomerAccounts()
    var_5 = lambda *args, **kwargs: False
    var_4.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_5,
        new_name=var_5,
        new_email=True,
        new_phone=var_4,
        confirm_password=var_5,
    )
    var_17 = customers_.CustomerAccounts()
    var_18 = "p! vv\x0by"
    var_19 = "\tc"
    var_17.register_customer(
        name=var_18, email=var_18, phone=var_18, password=(), confirm_password=var_19
    )
    var_39 = customers_.CustomerAccounts()
    var_42 = "Customer information updated successfully5shopper_id5price_per_kg"
    var_39.login_customer(email=var_42, password=False)


def test_573():
    var_0 = customers_.CustomerAccounts()
    var_1 = customers_.CustomerAccounts
    var_0.update_customer(
        email="\x0cO'8",
        current_password=var_1,
        new_name=var_1,
        new_email=(),
        new_phone=complex(-4285.805, 739.7213007),
        new_password=var_0,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "#*"
    var_3.register_customer(
        name=var_4,
        email=var_4,
        phone="'616xMQP%> qD2",
        password=var_4,
        confirm_password=var_4,
    )
    var_6 = customers_.CustomerAccounts()
    var_7 = "Z*1OVt1\\l'&<"
    var_8 = "vco\n#})t Lr#W(K"
    var_6.login_customer(email=var_7, password=var_8)


def test_574():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_5 = "quantity"
    var_0.login_customer(email=var_5, password=var_5)


def test_575():
    customers_.CustomerAccounts()


def test_576():
    var_0 = customers_.CustomerAccounts()
    var_1 = "F2RO6h~Z<-qB(-woZJ"
    var_2 = "Rn*)c^`}(QY8,pw"
    var_3 = "(s-w2_\tCQNID0txPr|\n"
    var_0.register_customer(
        name=var_1, email=var_2, phone=var_2, password=var_3, confirm_password=var_2
    )
    var_5 = customers_.CustomerAccounts()
    var_6 = lambda *args, **kwargs: False
    var_5.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_6,
        new_name=var_6,
        new_email=True,
        new_phone=var_5,
        confirm_password=var_6,
    )
    var_13 = customers_.CustomerAccounts()
    var_15 = "Cc\\FlI"
    var_13.login_customer(email=var_15, password=var_15)


def test_577():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_6 = customers_.CustomerAccounts()
    var_7 = "r].R-zV"
    var_6.login_customer(email=var_7, password=var_7)
    var_32 = customers_.CustomerAccounts()
    var_33 = "Z*1OVt1\\l'&<"
    var_34 = "vco\n#})t Lr#W(K"
    var_32.register_customer(
        name=var_33,
        email="weight",
        phone=var_34,
        password=var_34,
        confirm_password=var_34,
    )


def test_578():
    var_0 = customers_.CustomerAccounts()
    var_1 = "stock"
    var_2 = "password_hash"
    var_0.login_customer(email=var_1, password=var_2)


def test_579():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_5 = "quantity"
    var_0.login_customer(email=var_5, password=var_5)


def test_580():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_3 = customers_.CustomerAccounts()
    var_5 = "Cc\\FlI"
    var_3.login_customer(email=var_5, password=var_5)
    var_0.login_customer(email=var_5, password="")


def test_581():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_6 = customers_.CustomerAccounts()
    var_7 = customers_.CustomerAccounts
    var_6.update_customer(
        email="\x0cO'8",
        current_password=var_7,
        new_name=var_7,
        new_email=(),
        new_phone=complex(-4285.805, 739.7213007),
        new_password=var_6,
    )
    var_39 = customers_.CustomerAccounts()
    var_44 = "Cc\\FlI"
    var_39.login_customer(email=var_44, password="")


def test_582():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_9 = customers_.CustomerAccounts()
    var_10 = lambda *args, **kwargs: False
    var_9.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_10,
        new_name=var_10,
        new_email=True,
        new_phone=var_9,
        confirm_password=var_10,
    )


def test_583():
    var_0 = customers_.CustomerAccounts()
    var_1 = "p! vv\x0by"
    var_2 = "\tc"
    var_0.register_customer(
        name=var_1, email=var_1, phone=var_1, password=(), confirm_password=var_2
    )
    var_4 = customers_.CustomerAccounts()
    var_5 = "Z*1OVt1\\l'&<"
    var_6 = "vco\n#})t Lr#W(K"
    var_4.login_customer(email=var_5, password=var_6)
    var_8 = customers_.CustomerAccounts()
    var_9 = lambda *args, **kwargs: False
    var_8.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_9,
        new_name=var_9,
        new_email=True,
        new_phone=var_8,
        confirm_password=var_9,
    )


def test_584():
    customers_.CustomerAccounts()


def test_585():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_5 = "quantity"
    var_0.login_customer(email=var_5, password=var_5)


def test_586():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )


def test_587():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_3 = "Customer information updated successfully5shopper_id5price_per_kg"
    var_0.login_customer(email=var_3, password=False)
    var_5 = customers_.CustomerAccounts()
    var_6 = "/!i"
    var_5.login_customer(email=var_6, password=-2759)


def test_588():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_4 = customers_.CustomerAccounts()
    var_4.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_4)
    var_21 = customers_.CustomerAccounts()
    var_22 = "p! vv\x0by"
    var_23 = "\tc"
    var_21.register_customer(
        name=var_22, email=var_22, phone=var_22, password=(), confirm_password=var_23
    )


def test_589():
    customers_.CustomerAccounts()


def test_590():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_5 = "quantity"
    var_0.login_customer(email=var_5, password=var_5)
    var_24 = customers_.CustomerAccounts()
    var_29 = "Cc\\FlI"
    var_24.login_customer(email=var_29, password="")


def test_591():
    var_0 = customers_.CustomerAccounts()
    var_1 = "/!i"
    var_0.login_customer(email=var_1, password=-2759)
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: False
    var_3.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_4,
        new_name=var_4,
        new_email=True,
        new_phone=var_3,
        confirm_password=var_4,
    )


def test_592():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_5 = "quantity"
    var_0.login_customer(email=var_5, password=var_5)
    var_26 = customers_.CustomerAccounts()
    var_27 = "Z*1OVt1\\l'&<"
    var_28 = "vco\n#})t Lr#W(K"
    var_26.register_customer(
        name=var_27,
        email="weight",
        phone=var_28,
        password=var_28,
        confirm_password=var_28,
    )


def test_593():
    var_0 = customers_.CustomerAccounts()
    var_1 = "/!i"
    var_0.login_customer(email=var_1, password=-2759)
    var_3 = customers_.CustomerAccounts()
    var_3.update_customer(
        email="Password must contain a number4Item updated and basket total recalculated.4other",
        current_password=var_3,
        new_name=complex(1336.3036, 2998.0),
        new_email=var_3,
        new_phone=var_3,
    )
    var_12 = customers_.CustomerAccounts()
    var_17 = "Cc\\FlI"
    var_12.login_customer(email=var_17, password="")
    var_40 = customers_.CustomerAccounts()
    var_41 = "#*"
    var_40.register_customer(
        name=var_41,
        email=var_41,
        phone="'616xMQP%> qD2",
        password=var_41,
        confirm_password=var_41,
    )


def test_594():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_3 = "Customer information updated successfully5shopper_id5price_per_kg"
    var_0.login_customer(email=var_3, password=False)
    var_8 = customers_.CustomerAccounts()
    var_10 = "Cc\\FlI"
    var_8.login_customer(email=var_10, password=var_10)


def test_595():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_7 = customers_.CustomerAccounts()
    var_8 = lambda *args, **kwargs: False
    var_7.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_8,
        new_name=var_8,
        new_email=True,
        new_phone=var_7,
        confirm_password=var_8,
    )


def test_596():
    var_4 = customers_.CustomerAccounts()
    var_5 = lambda *args, **kwargs: False
    var_4.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_5,
        new_name=var_5,
        new_email=True,
        new_phone=var_4,
        confirm_password=var_5,
    )
    var_11 = customers_.CustomerAccounts()
    var_12 = "r].R-zV"
    var_11.login_customer(email=var_12, password=var_12)


def test_597():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_5 = customers_.CustomerAccounts()
    var_6 = "Z*1OVt1\\l'&<"
    var_7 = "vco\n#})t Lr#W(K"
    var_5.register_customer(
        name=var_6, email="weight", phone=var_7, password=var_7, confirm_password=var_7
    )
    var_10 = customers_.CustomerAccounts()
    var_11 = lambda *args, **kwargs: False
    var_10.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_11,
        new_name=var_11,
        new_email=True,
        new_phone=var_10,
        confirm_password=var_11,
    )


def test_598():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_5 = customers_.CustomerAccounts()
    var_6 = lambda *args, **kwargs: False
    var_5.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_6,
        new_name=var_6,
        new_email=True,
        new_phone=var_5,
        confirm_password=var_6,
    )
    var_21 = customers_.CustomerAccounts()
    var_24 = "Customer information updated successfully5shopper_id5price_per_kg"
    var_21.login_customer(email=var_24, password=False)


def test_599():
    var_0 = customers_.CustomerAccounts()
    var_1 = "/!i"
    var_0.login_customer(email=var_1, password=-2759)
    var_29 = customers_.CustomerAccounts()
    var_30 = lambda *args, **kwargs: False
    var_29.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_30,
        new_name=var_30,
        new_email=True,
        new_phone=var_29,
        confirm_password=var_30,
    )
    var_37 = customers_.CustomerAccounts()
    var_38 = "p! vv\x0by"
    var_39 = "\tc"
    var_37.register_customer(
        name=var_38, email=var_38, phone=var_38, password=(), confirm_password=var_39
    )


def test_600():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_3 = customers_.CustomerAccounts()
    var_6 = "Customer information updated successfully5shopper_id5price_per_kg"
    var_3.login_customer(email=var_6, password=False)
    var_17 = customers_.CustomerAccounts()
    var_18 = "r].R-zV"
    var_17.login_customer(email=var_18, password=var_18)


def test_601():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_6 = customers_.CustomerAccounts()
    var_7 = lambda *args, **kwargs: False
    var_6.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_7,
        new_name=var_7,
        new_email=True,
        new_phone=var_6,
        confirm_password=var_7,
    )


def test_602():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_5 = "quantity"
    var_0.login_customer(email=var_5, password=var_5)
    var_10 = "r].R-zV"
    var_13 = lambda *args, **kwargs: False
    var_21 = customers_.CustomerAccounts()
    var_22 = "items4Maximum stock capacity exceeded4Incorrect password. 4Gift card has expired"
    var_21.register_customer(
        name=var_22, email=var_5, phone=var_10, password=var_13, confirm_password=var_22
    )


def test_603():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_3 = customers_.CustomerAccounts()
    var_5 = "Cc\\FlI"
    var_3.login_customer(email=var_5, password=var_5)


def test_604():
    var_0 = customers_.CustomerAccounts()
    var_1 = ";zy%;TFN5k"
    var_0.login_customer(email=b"0\x93\xca@\xb0B\xf2T_\xa1", password=var_1)


def test_605():
    var_2 = customers_.CustomerAccounts()
    var_3 = "p! vv\x0by"
    var_4 = "\tc"
    var_2.register_customer(
        name=var_3, email=var_3, phone=var_3, password=(), confirm_password=var_4
    )


def test_606():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = "F2RO6h~Z<-qB(-woZJ"
    var_5 = "Rn*)c^`}(QY8,pw"
    var_6 = "(s-w2_\tCQNID0txPr|\n"
    var_3.register_customer(
        name=var_4, email=var_5, phone=var_5, password=var_6, confirm_password=var_5
    )
    var_11 = customers_.CustomerAccounts()
    var_13 = "Cc\\FlI"
    var_11.login_customer(email=var_13, password=var_13)


def test_607():
    var_0 = customers_.CustomerAccounts()
    var_1 = "Z*1OVt1\\l'&<"
    var_2 = "vco\n#})t Lr#W(K"
    var_0.login_customer(email=var_1, password=var_2)
    var_0.register_customer(
        name=var_1, email="weight", phone=var_2, password=var_2, confirm_password=var_2
    )
    var_5 = customers_.CustomerAccounts()
    var_6 = lambda *args, **kwargs: False
    var_5.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_6,
        new_name=var_6,
        new_email=True,
        new_phone=var_5,
        confirm_password=var_6,
    )


def test_608():
    var_2 = customers_.CustomerAccounts()
    var_3 = lambda *args, **kwargs: False
    var_2.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_3,
        new_name=var_3,
        new_email=True,
        new_phone=var_2,
        confirm_password=var_3,
    )
    var_6 = customers_.CustomerAccounts()
    var_11 = "quantity"
    var_6.login_customer(email=var_11, password=var_11)


def test_609():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_16 = customers_.CustomerAccounts()
    var_17 = "F2RO6h~Z<-qB(-woZJ"
    var_18 = "Rn*)c^`}(QY8,pw"
    var_19 = "(s-w2_\tCQNID0txPr|\n"
    var_16.register_customer(
        name=var_17,
        email=var_18,
        phone=var_18,
        password=var_19,
        confirm_password=var_18,
    )
    var_21 = customers_.CustomerAccounts()
    var_22 = lambda *args, **kwargs: False
    var_21.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_22,
        new_name=var_22,
        new_email=True,
        new_phone=var_21,
        confirm_password=var_22,
    )


def test_610():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_4 = customers_.CustomerAccounts()
    var_4.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_4)


def test_611():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_6 = customers_.CustomerAccounts()
    var_7 = lambda *args, **kwargs: False
    var_6.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_7,
        new_name=var_7,
        new_email=True,
        new_phone=var_6,
        confirm_password=var_7,
    )
    var_9 = "WI}#W,JmGiQ9oz4^"
    var_10 = "?'m/RF"
    var_11 = "_o^14p"
    var_6.register_customer(
        name=var_9, email=var_10, phone=var_1, password=var_11, confirm_password=var_11
    )


def test_612():
    var_0 = customers_.CustomerAccounts()
    var_1 = "#*"
    var_0.register_customer(
        name=var_1,
        email=var_1,
        phone="'616xMQP%> qD2",
        password=var_1,
        confirm_password=var_1,
    )
    var_3 = customers_.CustomerAccounts()
    var_4 = lambda *args, **kwargs: False
    var_3.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_4,
        new_name=var_4,
        new_email=True,
        new_phone=var_3,
        confirm_password=var_4,
    )
    var_8 = "quantity"
    var_3.login_customer(email=var_8, password=var_8)


def test_613():
    var_0 = customers_.CustomerAccounts()
    var_1 = "r].R-zV"
    var_0.login_customer(email=var_1, password=var_1)
    var_6 = customers_.CustomerAccounts()
    var_7 = lambda *args, **kwargs: False
    var_6.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_7,
        new_name=var_7,
        new_email=True,
        new_phone=var_6,
        confirm_password=var_7,
    )
    var_21 = customers_.CustomerAccounts()
    var_26 = "Cc\\FlI"
    var_21.login_customer(email=var_26, password="")


def test_614():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_4 = customers_.CustomerAccounts()
    var_4.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_4)


def test_615():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_4 = customers_.CustomerAccounts()
    var_4.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_4)
    var_22 = customers_.CustomerAccounts()
    var_27 = "Cc\\FlI"
    var_22.login_customer(email=var_27, password="")
    var_42 = customers_.CustomerAccounts()
    var_43 = "Z*1OVt1\\l'&<"
    var_44 = "vco\n#})t Lr#W(K"
    var_42.register_customer(
        name=var_43,
        email="weight",
        phone=var_44,
        password=var_44,
        confirm_password=var_44,
    )


def test_616():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_3 = "Customer information updated successfully5shopper_id5price_per_kg"
    var_0.login_customer(email=var_3, password=False)


def test_617():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_4 = customers_.CustomerAccounts()
    var_4.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_4)
    var_22 = customers_.CustomerAccounts()
    var_23 = "p! vv\x0by"
    var_24 = "\tc"
    var_22.register_customer(
        name=var_23, email=var_23, phone=var_23, password=(), confirm_password=var_24
    )


def test_618():
    var_0 = customers_.CustomerAccounts()
    var_0.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_0)


def test_619():
    var_0 = customers_.CustomerAccounts()
    var_1 = "Z*1OVt1\\l'&<"
    var_2 = "vco\n#})t Lr#W(K"
    var_0.login_customer(email=var_1, password=var_2)
    var_0.register_customer(
        name=var_1, email="weight", phone=var_2, password=var_2, confirm_password=var_2
    )
    var_16 = customers_.CustomerAccounts()
    var_17 = lambda *args, **kwargs: False
    var_16.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_17,
        new_name=var_17,
        new_email=True,
        new_phone=var_16,
        confirm_password=var_17,
    )


def test_620():
    var_0 = customers_.CustomerAccounts()
    var_0.login_customer(email=b"\xbb\xf4\x07\xcar", password=var_0)


def test_621():
    var_0 = customers_.CustomerAccounts()
    var_1 = lambda *args, **kwargs: False
    var_0.update_customer(
        email="barcode5Price per kilogram must be greater than zero.5Capacity cannot be below existing stock",
        current_password=var_1,
        new_name=var_1,
        new_email=True,
        new_phone=var_0,
        confirm_password=var_1,
    )
    var_6 = customers_.CustomerAccounts()
    var_7 = "#*"
    var_6.register_customer(
        name=var_7,
        email=var_7,
        phone="'616xMQP%> qD2",
        password=var_7,
        confirm_password=var_7,
    )
    var_9 = customers_.CustomerAccounts()
    var_10 = "r].R-zV"
    var_9.login_customer(email=var_10, password=var_10)
