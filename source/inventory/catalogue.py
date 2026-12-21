# catalogue.py
# INV-01 - Product Registration and Validation
# Abhinajan (an414)

from dataclasses import dataclass
from decimal import Decimal, InvalidOperation


@dataclass(frozen = True)
class Product:
    # stores all the information for a product
    barcode: str
    name: str
    category: str
    price: Decimal
    max_stock: int
    is_perishable: bool
    expiry_required: bool
    stock: int = 0


class ProductCatalogue:

    # categories that are accepted by the system
    VALID_CATEGORIES = {
        "fruit and vegetables",
        "dairy",
        "meat and fish",
        "bakery",
        "frozen",
        "drinks",
        "snacks",
        "pantry",
        "household",
        "health and beauty",
        "other"
    }

    def __init__(self):
        # start with an empty catalogue
        self._products = {}

    def register_product(
        self,
        barcode,
        name,
        category,
        price,
        max_stock,
        is_perishable,
        expiry_required
    ):
        # invalid products are rejected without changing the catalogue

        # barcode must contain numbers and have a valid length
        if (
            not isinstance(barcode, str)
            or not barcode.isascii()
            or not barcode.isdigit()
            or len(barcode) not in (8, 12, 13, 14)
        ):
            raise ValueError("Invalid barcode format")

        # barcode must not already exist in the catalogue
        if barcode in self._products:
            raise ValueError("Barcode already registered")

        # product name cannot be empty
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Product name cannot be empty")

        # product must belong to a valid category
        if (
            not isinstance(category, str)
            or category.strip().lower() not in self.VALID_CATEGORIES
        ):
            raise ValueError("Invalid product category")

        # convert the price and make sure it is valid
        try:
            validated_price = Decimal(str(price))
        except (InvalidOperation, ValueError):
            raise ValueError("Invalid product price")

        if not validated_price.is_finite() or validated_price <= 0:
            raise ValueError("Price must be positive and finite")

        # maximum stock must be a positive whole number
        if type(max_stock) is not int or max_stock <= 0:
            raise ValueError("Maximum stock must be a positive integer")

        # check whether the product is perishable
        if type(is_perishable) is not bool:
            raise ValueError("Invalid perishable status")

        # validate the expiry requirements
        if type(expiry_required) is not bool:
            raise ValueError("Invalid expiry requirement")

        if is_perishable and not expiry_required:
            raise ValueError(
                "Perishable products require expiry tracking"
            )

        # all checks passed - create the product with zero stock
        product = Product(
            barcode = barcode,
            name = name.strip(),
            category = category.strip().lower(),
            price = validated_price,
            max_stock = max_stock,
            is_perishable = is_perishable,
            expiry_required = expiry_required,
            stock = 0
        )

        # add the valid product to the catalogue
        self._products[barcode] = product

        return product

    def get_product(self, barcode):
        # find and return a product using its barcode
        return self._products[barcode]

    def __len__(self):
        # return the number of products in the catalogue
        return len(self._products)