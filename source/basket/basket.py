
"""Basket management and product scanning functionality.

User Story: BPP-01
Module: Basket Management and Product Scanning
"""

from decimal import Decimal, InvalidOperation

class Basket:
    """Manage scanned products and enforce basket restrictions."""
    def __init__(self, catalogue):
        self.catalogue = catalogue
        self._items = {}

    def add_product(self, barcode, quantity =1):
        """Validate and add product without changing data on failure."""

        if not isinstance(barcode, str):
            return self._failure("Barcode must be a string.")

        barcode = barcode.strip()

        if not barcode:
            return self._failure("Barcode cannot be empty.")

        if not barcode.isascii() or not barcode.isdigit():
            return self._failure("Barcode must contain only digits.")

        if type(quantity) != int or quantity <= 0:
            return self._failure("Quantity must be a positive integer.")

        product = self.catalogue.get(barcode)

        if product is None:
            return self._failure("Product barcode not recognised.")

        if not isinstance(product, dict):
            return self._failure("Invalid product information.")

        required_fields = {
            "name", "unit_price", "stock",
            "max_quantity", "available"
        }

        if not required_fields.issubset(product):
            return self._failure("Incomplete product information.")

        name = product["name"]
        stock = product["stock"]
        max_quantity = product["max_quantity"]
        available = product["available"]

        if not isinstance(name, str) or not name.strip():
            return self._failure("Invalid product name.")

        try:
            unit_price = Decimal(str(product["unit_price"]))
        except (InvalidOperation, ValueError, TypeError):
            return self._failure("Invalid product price.")

        if not unit_price.is_finite() or unit_price < 0:
            return self._failure("Invalid product price.")

        if type(stock) != int or stock < 0:
            return self._failure("Invalid stock information.")

        if type(max_quantity) != int or max_quantity <= 0:
            return self._failure("Invalid quantity restriction.")

        if type(available) != bool:
            return self._failure("Invalid availability information.")

        if not available or stock == 0:
            return self._failure("Product is unavailable.")

        existing_quantity = self._items.get(
            barcode, {}
        ).get("quantity", 0)

        new_quantity = existing_quantity + quantity

        if new_quantity > stock:
            return self._failure("Insufficient product stock.")

        if new_quantity > max_quantity:
            return self._failure("Maximum quantity exceeded.")

        # Update basket only after all validation has passed.
        self._items[barcode] = {
            "barcode": barcode,
            "name": name,
            "unit_price": unit_price,
            "quantity": new_quantity
        }

        return {
            "success": True,
            "message": (
                f"{name} added successfully. "
                f"Unit price: £{unit_price:.2f}. "
                f"Basket quantity: {new_quantity}. "
            ),
            "product": self._items[barcode].copy()
        }

    def get_items(self):
        """Return a copy to protect internal basket data."""

        return {
            barcode: item.copy() for barcode, item in self._items.items()
        }

    @staticmethod
    def _failure(message):
        """Return a consistent validation failure response."""

        return {
            "success": False,
            "message": message,
            "product": None
        }