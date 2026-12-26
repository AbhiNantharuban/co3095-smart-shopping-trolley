"""Multibuy promotion configuration and management module.

User Story: BPP-05 (#25)
Module: Multibuy Promotion Configuration and Management
"""

from datetime import date
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP


TWO_DP = Decimal("0.01")
VALID_TYPES = ("BOGOF", "FIXED_BUNDLE")


def _failure(message, data=None):
    result = {"success": False, "message": message}
    if data is not None:
        result["promotion"] = data
    return result


def _round_currency(amount):
    """Round a Decimal monetary value to 2 decimal places using ROUND_HALF_UP."""
    return amount.quantize(TWO_DP, rounding=ROUND_HALF_UP)


def _validate_positive_decimal(value, label):
    """Validate and convert a monetary value to a positive rounded Decimal."""
    if isinstance(value, bool):
        return None, f"Invalid {label}."
    try:
        dec = Decimal(str(value))
    except (InvalidOperation, ValueError, TypeError):
        return None, f"Invalid {label}."

    if not dec.is_finite() or dec <= 0:
        return None, f"{label.capitalize()} must be greater than zero."

    return _round_currency(dec), None


def _validate_positive_int(value, label):
    """Validate that a value is a positive integer (excluding booleans)."""
    if isinstance(value, bool) or not isinstance(value, int) or value <= 0:
        return None, f"{label.capitalize()} must be a positive integer."
    return value, None


def _validate_dates(start_date, expiry_date):
    """Validate that start_date and expiry_date are date objects with expiry >= start."""
    if not isinstance(start_date, date) or not isinstance(expiry_date, date):
        return "Start date and expiry date must be valid date objects."
    if expiry_date < start_date:
        return "Expiry date cannot be earlier than start date."
    return None


def _validate_products(eligible_products):
    """Validate eligible product list/set and return normalised unique list."""
    if not isinstance(eligible_products, (list, set, tuple)) or len(eligible_products) == 0:
        return None, "At least one eligible product must be specified."
    cleaned = []
    for item in eligible_products:
        if not isinstance(item, str) or not item.strip():
            return None, "Product identifiers must be non-empty strings."
        code = item.strip()
        if code not in cleaned:
            cleaned.append(code)
    return cleaned, None


class PromotionManager:
    """Configures, validates, updates, deactivates, and applies multibuy promotions."""

    def __init__(self):
        self.promotions = {}

    def _build_promotion(
        self,
        promo_id,
        promo_type,
        eligible_products,
        min_quantity,
        start_date,
        expiry_date,
        fixed_price=None,
        redemption_limit=None,
        active=True,
        redemptions_used=0,
    ):
        if not isinstance(promo_id, str) or not promo_id.strip():
            return None, "Promotion ID must be a non-empty string."

        if promo_type not in VALID_TYPES:
            return None, f"Unsupported promotion type: {promo_type}."

        products, err = _validate_products(eligible_products)
        if err:
            return None, err

        qty, err = _validate_positive_int(min_quantity, "minimum quantity")
        if err:
            return None, err

        if promo_type == "BOGOF" and qty < 2:
            return None, "BOGOF promotion requires a minimum quantity of at least 2."

        bundle_price = None
        if promo_type == "FIXED_BUNDLE":
            if fixed_price is None:
                return None, "Fixed price is required for FIXED_BUNDLE promotions."
            bundle_price, err = _validate_positive_decimal(fixed_price, "fixed price")
            if err:
                return None, err

        date_err = _validate_dates(start_date, expiry_date)
        if date_err:
            return None, date_err

        limit = None
        if redemption_limit is not None:
            limit, err = _validate_positive_int(redemption_limit, "redemption limit")
            if err:
                return None, err

        return {
            "promo_id": promo_id.strip(),
            "promo_type": promo_type,
            "eligible_products": products,
            "min_quantity": qty,
            "fixed_price": bundle_price,
            "start_date": start_date,
            "expiry_date": expiry_date,
            "redemption_limit": limit,
            "redemptions_used": redemptions_used,
            "active": active,
        }, None

    def create_promotion(
        self,
        promo_id,
        promo_type,
        eligible_products,
        min_quantity,
        start_date,
        expiry_date,
        fixed_price=None,
        redemption_limit=None,
    ):
        """Create a new multibuy promotion."""
        if isinstance(promo_id, str) and promo_id.strip() in self.promotions:
            return _failure(
                f"Promotion '{promo_id.strip()}' already exists.",
                self.promotions[promo_id.strip()],
            )

        promo, err = self._build_promotion(
            promo_id=promo_id,
            promo_type=promo_type,
            eligible_products=eligible_products,
            min_quantity=min_quantity,
            start_date=start_date,
            expiry_date=expiry_date,
            fixed_price=fixed_price,
            redemption_limit=redemption_limit,
        )
        if err:
            return _failure(err)

        self.promotions[promo["promo_id"]] = promo
        return {
            "success": True,
            "message": f"Promotion '{promo['promo_id']}' created.",
            "promotion": promo,
        }

    def update_promotion(
        self,
        promo_id,
        promo_type=None,
        eligible_products=None,
        min_quantity=None,
        start_date=None,
        expiry_date=None,
        fixed_price=None,
        redemption_limit=None,
    ):
        """Update an existing promotion. Preserves existing data if validation fails."""
        if promo_id not in self.promotions:
            return _failure(f"Promotion '{promo_id}' not found.")

        existing = self.promotions[promo_id]
        updated, err = self._build_promotion(
            promo_id=promo_id,
            promo_type=existing["promo_type"] if promo_type is None else promo_type,
            eligible_products=(
                existing["eligible_products"]
                if eligible_products is None
                else eligible_products
            ),
            min_quantity=existing["min_quantity"] if min_quantity is None else min_quantity,
            start_date=existing["start_date"] if start_date is None else start_date,
            expiry_date=existing["expiry_date"] if expiry_date is None else expiry_date,
            fixed_price=existing["fixed_price"] if fixed_price is None else fixed_price,
            redemption_limit=(
                existing["redemption_limit"]
                if redemption_limit is None
                else redemption_limit
            ),
            active=existing["active"],
            redemptions_used=existing["redemptions_used"],
        )
        if err:
            return _failure(err, existing)

        self.promotions[promo_id] = updated
        return {
            "success": True,
            "message": f"Promotion '{promo_id}' updated.",
            "promotion": updated,
        }

    def deactivate_promotion(self, promo_id):
        """Deactivate an existing promotion."""
        if promo_id not in self.promotions:
            return _failure(f"Promotion '{promo_id}' not found.")

        promo = self.promotions[promo_id]
        if not promo["active"]:
            return _failure(f"Promotion '{promo_id}' is already inactive.", promo)

        promo["active"] = False
        return {
            "success": True,
            "message": f"Promotion '{promo_id}' deactivated.",
            "promotion": promo,
        }

    def apply_promotion(self, promo_id, product_code, quantity, unit_price, current_date):
        """Apply an eligible multibuy promotion and return discount + final total."""
        if promo_id not in self.promotions:
            return _failure(f"Promotion '{promo_id}' not found.")

        promo = self.promotions[promo_id]
        if not promo["active"]:
            return _failure(f"Promotion '{promo_id}' is inactive.")

        if not isinstance(current_date, date):
            return _failure("Current date must be a valid date object.")

        if current_date < promo["start_date"] or current_date > promo["expiry_date"]:
            return _failure(f"Promotion '{promo_id}' is not active on {current_date}.")

        if (
            promo["redemption_limit"] is not None
            and promo["redemptions_used"] >= promo["redemption_limit"]
        ):
            return _failure(f"Promotion '{promo_id}' has reached its redemption limit.")

        if product_code not in promo["eligible_products"]:
            return _failure(f"Product '{product_code}' is not eligible for '{promo_id}'.")

        qty, err = _validate_positive_int(quantity, "quantity")
        if err:
            return _failure(err)

        price, err = _validate_positive_decimal(unit_price, "unit price")
        if err:
            return _failure(err)

        if qty < promo["min_quantity"]:
            return _failure(
                f"Minimum quantity of {promo['min_quantity']} not met for '{promo_id}'."
            )

        original_total = _round_currency(price * qty)
        bundles = qty // promo["min_quantity"]

        if promo["promo_type"] == "BOGOF":
            free_items = bundles
            discount = _round_currency(price * free_items)
        else:
            normal_bundle_cost = price * promo["min_quantity"]
            raw_discount = (normal_bundle_cost - promo["fixed_price"]) * bundles
            discount = _round_currency(max(Decimal("0.00"), raw_discount))

        final_total = _round_currency(original_total - discount)
        promo["redemptions_used"] += 1

        return {
            "success": True,
            "message": f"Promotion '{promo_id}' applied.",
            "promo_id": promo_id,
            "original_total": original_total,
            "discount": discount,
            "final_total": final_total,
            "redemptions_used": promo["redemptions_used"],
        }