"""Mutation testing for BPP-02 basket modification and recalculation.

User Story: BPP-02
Module: source.basket.basket
Author: Delix Chacko (dc459)
"""

import unittest
from decimal import Decimal
from source.basket.basket import Basket


class TestBPP02MutationTesting(unittest.TestCase):
    """Verify BPP-02 assertions kill deliberately introduced mutants."""

    def setUp(self):
        self.catalogue = {
            "1001": {
                "name": "Milk",
                "unit_price": "1.50",
                "stock": 10,
                "max_quantity": 5,
                "available": True
            },
            "1002": {
                "name": "Bread",
                "unit_price": "1.20",
                "stock": 4,
                "max_quantity": 10,
                "available": True
            }
        }

    def _make_basket(self, cls=Basket):
        basket = cls(self.catalogue)
        basket.add_product("1001", 2)
        basket.add_product("1002", 2)
        return basket

    def _assert_killed(self, mutant_cls, check_fn, mutant_id):
        """Pass only if the assertion fails (mutant killed) on mutant_cls."""
        # Original must pass the check.
        check_fn(self._make_basket(Basket))
        # Mutant must fail the check (killed).
        with self.assertRaises(AssertionError, msg=f"{mutant_id} survived!"):
            check_fn(self._make_basket(mutant_cls))

    def test_mt01_update_quantity_zero_allowed(self):
        """MT-01: Mutant changes quantity <= 0 to quantity < 0."""
        class Mutant(Basket):
            def update_quantity(self, barcode, quantity):
                if type(quantity) == int and quantity == 0:
                    self._items[barcode]["quantity"] = 0
                    return {"success": True, "message": "Product quantity updated successfully."}
                return super().update_quantity(barcode, quantity)

        def check(basket):
            result = basket.update_quantity("1001", 0)
            self.assertFalse(result["success"])
            self.assertEqual(result["message"], "Quantity must be a positive integer.")

        self._assert_killed(Mutant, check, "MT-01")

    def test_mt02_update_quantity_stock_boundary_off_by_one(self):
        """MT-02: Mutant changes quantity > stock to quantity >= stock."""
        class Mutant(Basket):
            def update_quantity(self, barcode, quantity):
                product = self.catalogue.get(barcode)
                if isinstance(product, dict) and quantity == product.get("stock"):
                    return self._failure("Insufficient product stock.")
                return super().update_quantity(barcode, quantity)

        def check(basket):
            result = basket.update_quantity("1002", 4)
            self.assertTrue(result["success"])

        self._assert_killed(Mutant, check, "MT-02")

    def test_mt03_update_quantity_max_boundary_off_by_one(self):
        """MT-03: Mutant changes quantity > max_quantity to quantity >= max_quantity."""
        class Mutant(Basket):
            def update_quantity(self, barcode, quantity):
                product = self.catalogue.get(barcode)
                if isinstance(product, dict) and quantity == product.get("max_quantity"):
                    return self._failure("Maximum quantity exceeded.")
                return super().update_quantity(barcode, quantity)

        def check(basket):
            result = basket.update_quantity("1001", 5)
            self.assertTrue(result["success"])

        self._assert_killed(Mutant, check, "MT-03")

    def test_mt04_remove_product_skips_missing_check(self):
        """MT-04: Mutant returns success when barcode is not in basket."""
        class Mutant(Basket):
            def remove_product(self, barcode):
                if barcode == "9999":
                    return {"success": True, "message": "Product removed successfully."}
                return super().remove_product(barcode)

        def check(basket):
            result = basket.remove_product("9999")
            self.assertFalse(result["success"])
            self.assertEqual(result["message"], "Product is not in the basket.")

        self._assert_killed(Mutant, check, "MT-04")

    def test_mt05_remove_products_allows_duplicates(self):
        """MT-05: Mutant ignores duplicate barcodes in removal list."""
        class Mutant(Basket):
            def remove_products(self, barcodes):
                if isinstance(barcodes, (list, tuple)) and len(barcodes) != len(set(barcodes)):
                    return {"success": True, "message": "Selected products removed successfully."}
                return super().remove_products(barcodes)

        def check(basket):
            result = basket.remove_products(["1001", "1001"])
            self.assertFalse(result["success"])
            self.assertEqual(result["message"], "Duplicate barcode in removal request.")

        self._assert_killed(Mutant, check, "MT-05")

    def test_mt06_remove_products_partial_removal_on_failure(self):
        """MT-06: Mutant pops valid item before rejecting invalid barcode."""
        class Mutant(Basket):
            def remove_products(self, barcodes):
                if "1001" in self._items and "9999" in barcodes:
                    self._items.pop("1001")
                return super().remove_products(barcodes)

        def check(basket):
            before = basket.get_items()
            result = basket.remove_products(["1001", "9999"])
            self.assertFalse(result["success"])
            self.assertEqual(basket.get_items(), before)

        self._assert_killed(Mutant, check, "MT-06")

    def test_mt07_calculate_subtotal_adds_instead_of_multiplies(self):
        """MT-07: Mutant changes unit_price * quantity to unit_price + quantity."""
        class Mutant(Basket):
            def calculate_subtotal(self):
                subtotal = Decimal("0.00")
                for item in self._items.values():
                    subtotal += item["unit_price"] + item["quantity"]
                return subtotal.quantize(Decimal("0.01"))

        def check(basket):
            self.assertEqual(basket.calculate_subtotal(), Decimal("5.40"))

        self._assert_killed(Mutant, check, "MT-07")

    def test_mt08_calculate_total_adds_discount_instead_of_subtracts(self):
        """MT-08: Mutant changes subtotal - discount to subtotal + discount."""
        class Mutant(Basket):
            def calculate_discount(self):
                return Decimal("1.00")

            def calculate_total(self):
                subtotal = self.calculate_subtotal()
                discount = self.calculate_discount()
                return max(Decimal("0.00"), subtotal + discount).quantize(Decimal("0.01"))

        def check(basket):
            self.assertEqual(basket.calculate_total(), Decimal("5.40"))

        self._assert_killed(Mutant, check, "MT-08")


if __name__ == "__main__":
    unittest.main()
