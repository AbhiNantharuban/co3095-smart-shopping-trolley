"""Dynamic pricing and weight-based calculation module.

User Story: BPP-03
Module: Dynamic Pricing and Weight-Based Calculations
"""

from decimal import Decimal, InvalidOperation, ROUND_HALF_UP


TWO_DP = Decimal("0.01")


def _failure(message):
    return {"success": False, "message": message}


def round_currency(amount):
    """Round a Decimal monetary value to 2 decimal places using ROUND_HALF_UP."""
    try:
        dec = Decimal(str(amount))
    except (InvalidOperation, ValueError, TypeError):
        raise ValueError("Invalid monetary amount.")
    if not dec.is_finite():
        raise ValueError("Invalid monetary amount.")
    return dec.quantize(TWO_DP, rounding=ROUND_HALF_UP)


def calculate_fixed_price(unit_price, quantity):
    """Calculate total price for fixed-price products based on quantity."""
    if isinstance(unit_price, bool):
        return _failure("Invalid unit price.")
    try:
        price = Decimal(str(unit_price))
    except (InvalidOperation, ValueError, TypeError):
        return _failure("Invalid unit price.")
    if not price.is_finite() or price <= 0:
        return _failure("Unit price must be greater than zero.")

    if type(quantity) != int or quantity <= 0:
        return _failure("Quantity must be a positive integer.")

    total = round_currency(price * quantity)
    return {"success": True, "message": "Fixed price calculated.", "total": total}


def calculate_weight_price(price_per_kg, weight_kg):
    """Calculate price for weight-based products using weight and price per kg."""
    if isinstance(price_per_kg, bool):
        return _failure("Invalid price per kilogram.")
    try:
        rate = Decimal(str(price_per_kg))
    except (InvalidOperation, ValueError, TypeError):
        return _failure("Invalid price per kilogram.")
    if not rate.is_finite() or rate <= 0:
        return _failure("Price per kilogram must be greater than zero.")

    if isinstance(weight_kg, bool):
        return _failure("Invalid weight.")
    try:
        weight = Decimal(str(weight_kg))
    except (InvalidOperation, ValueError, TypeError):
        return _failure("Invalid weight.")
    if not weight.is_finite() or weight <= 0:
        return _failure("Weight must be greater than zero.")

    total = round_currency(rate * weight)
    return {"success": True, "message": "Weight price calculated.", "total": total}


def calculate_item_price(item):
    """Calculate the total price for a single fixed or weight-based basket item."""
    if not isinstance(item, dict):
        return _failure("Invalid item data.")

    pricing_type = item.get("pricing_type", "fixed")
    if pricing_type == "fixed":
        return calculate_fixed_price(item.get("unit_price"), item.get("quantity"))
    if pricing_type == "weight":
        return calculate_weight_price(item.get("price_per_kg"), item.get("weight_kg"))
    return _failure("Unsupported pricing type.")


def calculate_basket_pricing(items):
    """Calculate line totals and overall basket total for all items."""
    if not isinstance(items, (list, tuple)):
        return _failure("Items must be a list or tuple.")

    subtotal = Decimal("0.00")
    breakdown = []

    for item in items:
        result = calculate_item_price(item)
        if not result["success"]:
            return result
        subtotal += result["total"]
        breakdown.append({"item": item.copy(), "line_total": result["total"]})

    subtotal = round_currency(subtotal)
    return {
        "success": True,
        "message": "Basket pricing calculated.",
        "items": breakdown,
        "total": subtotal,
    }


def update_item_measurement(items, barcode, quantity=None, weight_kg=None):
    """Update an item's quantity or weight and recalculate total, preserving data on failure."""
    if not isinstance(items, dict):
        return _failure("Invalid basket data.")
    if not isinstance(barcode, str) or not barcode.strip():
        return _failure("Invalid barcode.")
    if barcode not in items:
        return _failure("Product is not in the basket.")

    item = items[barcode]
    pricing_type = item.get("pricing_type", "fixed")

    if pricing_type == "fixed":
        check = calculate_fixed_price(item.get("unit_price"), quantity)
        if not check["success"]:
            return check
        item["quantity"] = quantity
        item["line_total"] = check["total"]
    elif pricing_type == "weight":
        check = calculate_weight_price(item.get("price_per_kg"), weight_kg)
        if not check["success"]:
            return check
        item["weight_kg"] = Decimal(str(weight_kg))
        item["line_total"] = check["total"]
    else:
        return _failure("Unsupported pricing type.")

    total = calculate_basket_pricing(list(items.values()))
    if not total["success"]:
        return total
    return {
        "success": True,
        "message": "Item updated and basket total recalculated.",
        "item": item.copy(),
        "total": total["total"],
    }
