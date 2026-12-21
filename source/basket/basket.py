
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

    def update_quantity(self, barcode, quantity):
        """Update the quantity of an existing basket item."""

        if not isinstance(barcode, str):
            return self._failure("Barcode must be a string.")

        barcode = barcode.strip()

        if not barcode:
            return self._failure("Barcode cannot be empty.")

        if not barcode.isascii() or not barcode.isdigit():
            return self._failure("Barcode must contain only digits.")

        if type(quantity) != int or quantity <= 0:
            return self._failure(
                "Quantity must be a positive integer."
            )

        if barcode not in self._items:
            return self._failure("Product is not in the basket.")

        product = self.catalogue.get(barcode)

        if not isinstance(product, dict):
            return self._failure("Invalid product information.")

        stock = product.get("stock")
        max_quantity = product.get("max_quantity")
        available = product.get("available")

        if type(stock) != int or stock < 0:
            return self._failure("Invalid stock information.")

        if type(max_quantity) != int or max_quantity <= 0:
            return self._failure("Invalid quantity restriction.")

        if type(available) != bool:
            return self._failure("Invalid availability information.")

        if not available or stock == 0:
            return self._failure("Product is unavailable.")

        if quantity > stock:
            return self._failure("Insufficient product stock.")

        if quantity > max_quantity:
            return self._failure("Maximum quantity exceeded.")

        self._items[barcode]["quantity"] = quantity

        return {
            "success": True,
            "message": "Product quantity updated successfully.",
            "product": self._items[barcode].copy(),
            "summary": self.get_summary()
        }

    def remove_product(self, barcode):
        """Remove an individual product from the basket."""

        if not isinstance(barcode, str):
            return self._failure("Barcode must be a string.")

        barcode = barcode.strip()

        if not barcode:
            return self._failure("Barcode cannot be empty.")

        if not barcode.isascii() or not barcode.isdigit():
            return self._failure("Barcode must contain only digits.")

        if barcode not in self._items:
            return self._failure("Product is not in the basket.")

        removed_product = self._items.pop(barcode)

        return {
            "success": True,
            "message": "Product removed successfully.",
            "product": removed_product.copy(),
            "summary": self.get_summary()
        }

    def remove_products(self, barcodes):
        """Remove multiple products after validating every barcode."""

        if not isinstance(barcodes, (list, tuple)):
            return self._failure("Barcodes must be a list or tuple.")

        if not barcodes:
            return self._failure("No products selected for removal.")

        validated_barcodes = []

        for barcode in barcodes:

            if not isinstance(barcode, str):
                return self._failure("Barcode must be a string.")

            barcode = barcode.strip()

            if not barcode:
                return self._failure("Barcode cannot be empty.")

            if not barcode.isascii() or not barcode.isdigit():
                return self._failure(
                    "Barcode must contain only digits."
                )

            if barcode not in self._items:
                return self._failure(
                    "Product is not in the basket."
                )

            if barcode in validated_barcodes:
                return self._failure(
                    "Duplicate barcode in removal request."
                )

            validated_barcodes.append(barcode)

        # Remove products only after all validation has passed.
        removed_products = []

        for barcode in validated_barcodes:
            removed_products.append(
                self._items.pop(barcode).copy()
            )

        return {
            "success": True,
            "message": "Selected products removed successfully.",
            "products": removed_products,
            "summary": self.get_summary()
        }

    def calculate_subtotal(self):
        """Calculate the subtotal of all basket products."""

        subtotal = Decimal("0.00")

        for item in self._items.values():
            subtotal += item["unit_price"] * item["quantity"]

        return subtotal.quantize(Decimal("0.01"))

    def calculate_discount(self):
        """Provide an integration point for future promotions."""

        # Promotion rules will be implemented in later user stories.
        return Decimal("0.00")

    def calculate_total(self):
        """Calculate the final basket total after discounts."""

        subtotal = self.calculate_subtotal()
        discount = self.calculate_discount()

        total = max(Decimal("0.00"), subtotal - discount)

        return total.quantize(Decimal("0.01"))

    def get_summary(self):
        """Return current basket contents and calculated prices."""

        return {
            "items": self.get_items(),
            "total_quantity": sum(
                item["quantity"]
                for item in self._items.values()
            ),
            "subtotal": self.calculate_subtotal(),
            "discount": self.calculate_discount(),
            "total": self.calculate_total()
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