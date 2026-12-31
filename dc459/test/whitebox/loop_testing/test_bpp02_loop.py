"""Loop tests for BPP-02.

User Story: BPP-02 - Basket Modification and Automatic Recalculation
Testing Technique: White-box Loop Testing
Author: Delix Chacko (dc459)
"""

import unittest
from decimal import Decimal
from source.basket.basket import Basket


class TestBPP02LoopTesting(unittest.TestCase):
    """Test zero, single, and multiple loop iterations for BPP-02."""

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
                "stock": 10,
                "max_quantity": 5,
                "available": True
            },
            "1003": {
                "name": "Eggs",
                "unit_price": "2.00",
                "stock": 10,
                "max_quantity": 5,
                "available": True
            }
        }
        self.basket = Basket(self.catalogue)

    def test_lt01_subtotal_zero_iterations(self):
        """LT-01: calculate_subtotal() loop with 0 items."""
        self.assertEqual(self.basket.calculate_subtotal(), Decimal("0.00"))

    def test_lt02_subtotal_single_iteration(self):
        """LT-02: calculate_subtotal() loop with 1 item."""
        self.basket.add_product("1001", 2)
        self.assertEqual(self.basket.calculate_subtotal(), Decimal("3.00"))

    def test_lt03_subtotal_multiple_iterations(self):
        """LT-03: calculate_subtotal() loop with multiple items."""
        self.basket.add_product("1001", 2)
        self.basket.add_product("1002", 1)
        self.basket.add_product("1003", 3)
        self.assertEqual(self.basket.calculate_subtotal(), Decimal("10.20"))

    def test_lt04_summary_zero_iterations(self):
        """LT-04: get_summary() quantity sum with 0 items."""
        summary = self.basket.get_summary()
        self.assertEqual(summary["total_quantity"], 0)
        self.assertEqual(summary["subtotal"], Decimal("0.00"))
        self.assertEqual(summary["total"], Decimal("0.00"))

    def test_lt05_summary_single_iteration(self):
        """LT-05: get_summary() quantity sum with 1 item."""
        self.basket.add_product("1001", 3)
        summary = self.basket.get_summary()
        self.assertEqual(summary["total_quantity"], 3)
        self.assertEqual(summary["subtotal"], Decimal("4.50"))
        self.assertEqual(summary["total"], Decimal("4.50"))

    def test_lt06_summary_multiple_iterations(self):
        """LT-06: get_summary() quantity sum with multiple items."""
        self.basket.add_product("1001", 2)
        self.basket.add_product("1002", 3)
        self.basket.add_product("1003", 1)
        summary = self.basket.get_summary()
        self.assertEqual(summary["total_quantity"], 6)
        self.assertEqual(summary["subtotal"], Decimal("8.60"))
        self.assertEqual(summary["total"], Decimal("8.60"))

    def test_lt07_remove_products_zero_iterations(self):
        """LT-07: remove_products() with empty list (0 iterations)."""
        self.basket.add_product("1001", 1)
        before = self.basket.get_items()
        result = self.basket.remove_products([])
        self.assertFalse(result["success"])
        self.assertEqual(result["message"], "No products selected for removal.")
        self.assertEqual(self.basket.get_items(), before)

    def test_lt08_remove_products_single_iteration(self):
        """LT-08: remove_products() loops with 1 valid barcode."""
        self.basket.add_product("1001", 1)
        self.basket.add_product("1002", 2)
        result = self.basket.remove_products(["1001"])
        self.assertTrue(result["success"])
        self.assertEqual(len(result["products"]), 1)
        self.assertNotIn("1001", self.basket.get_items())
        self.assertIn("1002", self.basket.get_items())

    def test_lt09_remove_products_multiple_iterations(self):
        """LT-09: remove_products() loops with multiple valid barcodes."""
        self.basket.add_product("1001", 1)
        self.basket.add_product("1002", 2)
        self.basket.add_product("1003", 1)
        result = self.basket.remove_products(["1001", "1002", "1003"])
        self.assertTrue(result["success"])
        self.assertEqual(len(result["products"]), 3)
        self.assertEqual(self.basket.get_items(), {})

    def test_lt10_remove_products_early_exit_invalid_middle(self):
        """LT-10: remove_products() exits early on invalid barcode without modifying basket."""
        self.basket.add_product("1001", 1)
        self.basket.add_product("1002", 1)
        before = self.basket.get_items()
        result = self.basket.remove_products(["1001", "9999", "1002"])
        self.assertFalse(result["success"])
        self.assertEqual(result["message"], "Product is not in the basket.")
        self.assertEqual(self.basket.get_items(), before)


if __name__ == "__main__":
    unittest.main()
