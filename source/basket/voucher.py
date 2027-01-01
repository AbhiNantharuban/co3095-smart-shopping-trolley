"""Discount voucher management and validation functionality.

User Story: BPP-07
Module: Discount Voucher Management and Validation"""

from datetime import date
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP

VALID_DISCOUNT_TYPES = ("fixed", "percentage")

class VoucherManager:
    """Create, update, deactivate, validate, and apply discount vouchers."""

    def __init__(self):
        """Initialise an empty voucher registry."""
        self._vouchers = {}

    def create_voucher(self,
                       code,
                       discount_type,
                       value,
                       min_spend = "0.00",
                       expiry_date = None,
                       restricted_products = None,
                       max_redemptions = None,
                       active = True,):
        """Create and store a new validated discount voucher."""
        normalised_code = self._normalize_code(code)
        if normalised_code is None:
            return self._failure("Voucher code must be a non-empty string.")

        if normalised_code in self._vouchers:
            return self._failure("Voucher code already exists.")

        validated, error = self._validate_voucher(discount_type = discount_type, value = value, min_spend = min_spend, expiry_date = expiry_date, restricted_products = restricted_products, max_redemptions = max_redemptions, active = active,)

        if error is not None:
            return self._failure(error)

        voucher = {"code": normalised_code, "used_count": 0, **validated,}

        self._vouchers[normalised_code] = voucher

        return{"success": True, "message": f"Voucher '{normalised_code}' created successfully.", "voucher": self._copy_voucher(voucher),}

    def update_voucher(self, code, discount_type = None, value = None, min_spend = None, expiry_date = None, restricted_products = None, max_redemptions = None, active = None):
        """Update an existing voucher atomically; preserve existing data on failure."""
        normalised_code = self._normalize_code(code)
        if normalised_code is None or normalised_code not in self._vouchers:
            return self._failure("Voucher not found.")

        current = self._vouchers[normalised_code]

        new_type = current["discount_type"] if discount_type is None else discount_type
        new_value = current["value"] if value is None else value
        new_min_spend = current["min_spend"] if min_spend is None else min_spend
        new_expiry = current["expiry_date"] if expiry_date is None else expiry_date
        new_products = (current["restricted_products"] if restricted_products is None else restricted_products)
        new_max_redemptions = (current["max_redemptions"] if max_redemptions is None else max_redemptions)
        new_active = current["active"] if active is None else active

        validated, error = self._validate_voucher(discount_type = new_type, value = new_value, min_spend = new_min_spend, expiry_date = new_expiry, restricted_products = new_products, max_redemptions = new_max_redemptions, active = new_active,)

        if error is not None:
            return self._failure(error, voucher = self._copy_voucher(current))

        if (validated["max_redemptions"] is not None and validated["max_redemptions"] < current["used_count"]):
            return self._failure("Maximum redemptions cannot be less than current usage.",
                                 voucher = self._copy_voucher(current),)

        updated = {"code": normalised_code, "used_count": current["used_count"], **validated,}
        self._vouchers[normalised_code] = updated

        return {"success": True, "message": f"Voucher '{normalised_code}' updated successfully.", "voucher": self._copy_voucher(updated),}

    def deactivate_voucher(self, code):
        """Deactivate an existing voucher without removing its record."""
        normalised_code = self._normalize_code(code)
        if normalised_code is None or normalised_code not in self._vouchers:
            return self._failure("Voucher not found.")

        voucher = self._vouchers[normalised_code]
        if not voucher["active"]:
            return self._failure("Voucher is already inactive.", voucher = self._copy_voucher(voucher),)

        voucher["active"] = False
        return {"success": True, "message": f"Voucher '{normalised_code}' deactivated successfully.", "voucher": self._copy_voucher(voucher),}

    def get_voucher(self, code):
        """Return a copy of a voucher to protect internal state, or None."""
        normalised_code = self._normalize_code(code)
        if normalised_code is None or normalised_code not in self._vouchers:
            return None
        return self._copy_voucher(self._vouchers[normalised_code])

    def apply_voucher(self, code, basket_items, current_date = None):
        """Validate and apply a voucher to a basket items without mutating caller data.

        Each item must be a dict: {"name": str, "price": number/str}.
        Only increments voucher used_count after all validations succeed."""

        normalised_code = self._normalize_code(code)
        if normalised_code is None or normalised_code not in self._vouchers:
            return self._failure("Voucher code is invalid.")

        validated_items, basket_total, error = self._validate_basket_items(basket_items)
        if error is not None:
            return self._failure(error)

        check_date = date.today() if current_date is None else self._parse_date(current_date)
        if check_date is None:
            return self._failure("Current date must be valid YYYY-MM-DD string.")

        voucher = self._vouchers[normalised_code]

        if not voucher["active"]:
            return self._failure("Voucher is inactive.")

        if voucher["expiry_date"] is not None:
            expiry = self._parse_date(voucher["expiry_date"])
            if check_date > expiry:
                return self._failure("Voucher has expired.")

        if (voucher["max_redemptions"] is not None and voucher["used_count"] >= voucher["max_redemptions"]):
            return self._failure("Voucher has redemption limit reached.")

        eligible_total = self._calculate_eligible_totals(validated_items, voucher["restricted_products"])

        if eligible_total == Decimal("0.00") and voucher["restricted_products"] is not None:
            return self._failure("Basket contains no eligible products for this voucher.")

        if eligible_total < voucher["min_spend"]:
            return self._failure(f"Minimum spend of £{voucher['min_spend']:.2f} not met.")

        if voucher["discount_type"] == "fixed":
            raw_discounts = voucher["value"]
        else:
            raw_discounts = (eligible_total * voucher["value"]) / Decimal("100")

        # Clamp discount so basket total can never go negative.
        discount = min(eligible_total, raw_discounts).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
        final_total = (basket_total - discount).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

        voucher["used_count"] += 1

        return {"success": True, "message": f"Voucher '{normalised_code}' applied successfully.", "code": normalised_code, "original_total": basket_total, "eligible_total": eligible_total, "discount": discount, "final_total": final_total, "used_count": voucher["used_count"],}

    def _validate_voucher(self, discount_type, value, min_spend, expiry_date, restricted_products, max_redemptions, active):
        """Validate all voucher configuration fields and returns (data, error)."""
        if not isinstance(discount_type, str):
            return None, "Discount type must be 'fixed' or 'percentage'."
        norm_type = discount_type.strip().lower()
        if norm_type not in VALID_DISCOUNT_TYPES:
            return None, "Discount type must be 'fixed' or 'percentage'."

        valid_value = self._validate_amount(value, allow_zero = False)
        if valid_value is None:
            return None, "Discount value must be a finite positive number."
        if norm_type == "percentage" and valid_value > Decimal("100.00"):
            return None, "Percentage discount cannot exceed 100."

        valid_min_spend = self._validate_amount(min_spend, allow_zero = True)
        if valid_min_spend is None:
            return None, "Minimum spend must be a finite non-negative number."

        normalised_expiry = None
        if expiry_date is not None:
            parsed_expiry = self._parse_date(expiry_date)
            if parsed_expiry is None:
                return None, "Expiry date must be YYYY-MM-DD string."
            normalised_expiry = parsed_expiry.isoformat()

        normalised_products, prod_error = self._validate_restricted_products(restricted_products)
        if prod_error is not None:
            return None, prod_error

        if max_redemptions is not None:
            if type(max_redemptions) is not int or max_redemptions <= 0:
                return None, "Maximum redemption must be a positive integer."

        if type(active) is not bool:
            return None, "Active status must be a boolean."

        return({"discount_type": norm_type, "value": valid_value, "min_spend": valid_min_spend, "expiry_date": normalised_expiry, "restricted_products": normalised_products, "max_redemptions": max_redemptions, "active": active}, None,)

    def _validate_basket_items(self, basket_items):
        """Validate basket item dicts and return (normalised_items, total, error)."""
        if not isinstance(basket_items, list):
            return None, None, "Basket items must be provided as a list."

        normalised_items = []
        total = Decimal("0.00")

        for item in basket_items:
            if not isinstance(item, dict):
                return None, None, "Each basket item must be a dictionary."
            name = item.get("name")
            if not isinstance(name, str) or not name.strip():
                return None, None, "Each item must have a non-empty string name."
            price = self._validate_amount(item.get("price"), allow_zero = True)
            if price is None:
                return None, None, "Each item must have a valid non-negative price."

            normalised_items.append({"name": name.strip().lower(), "price": price})
            total += price

        return normalised_items, total.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP), None

    @staticmethod
    def _calculate_eligible_totals(validated_items, restricted_products):
        """Return subtotal of items eligible under product restrictions."""
        if restricted_products is None:
            eligible = sum((item["price"] for item in validated_items), Decimal("0.00"))
        else:
            allowed = set(restricted_products)
            eligible = sum((item["price"] for item in validated_items if item["name"] in allowed), Decimal("0.00"),)
        return eligible.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

    @staticmethod
    def _validate_restricted_products(restricted_products):
        """Validate optional list/tuple/set of eligible products names."""
        if restricted_products is None:
            return None, None
        if not isinstance(restricted_products, (list, tuple, set)) or len(restricted_products) == 0:
            return None, "Restricted products must be a non-empty collection of strings."

        cleaned = []
        for product in restricted_products:
            if not isinstance(product, str) or not product.strip():
                return None, "Each restricted products must be a non-empty string."
            norm = product.strip().lower()
            if norm not in cleaned:
                cleaned.append(norm)
        return cleaned, None

    @staticmethod
    def _normalize_code(code):
        """Return stripped uppercase voucher code, or None if invalid."""
        if not isinstance(code, str) or not code.strip():
            return None
        return code.strip().upper()

    @staticmethod
    def _parse_date(value):
        """Parse a YYYY-MM-DD string into date object, or return None."""
        if not isinstance(value, str) or not value.strip():
            return None
        try:
            return date.fromisoformat(value.strip())
        except ValueError:
            return None

    @staticmethod
    def _validate_amount(value, allow_zero = True):
        """Return a quantized Decimal if value is valid, otherwise None."""
        if isinstance(value, bool) or value is None:
            return None
        try:
            amount = Decimal(str(value))
        except (InvalidOperation, ValueError, TypeError):
            return None
        if not amount.is_finite():
            return None
        if allow_zero and amount < Decimal("0.00"):
            return None
        if not allow_zero and amount <= Decimal("0.00"):
            return None
        return amount.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

    @staticmethod
    def _copy_voucher(voucher):
        """Return a shallow copy of the voucher with copied product list."""
        copied = voucher.copy()
        if copied["restricted_products"] is not None:
            copied["restricted_products"] = list(copied["restricted_products"])
        return copied

    @staticmethod
    def _failure(message, voucher = None):
        """Return a consistent validation failure response."""
        response = {"success": False, "message": message}
        if voucher is not None:
            response["voucher"] = voucher
        return response




