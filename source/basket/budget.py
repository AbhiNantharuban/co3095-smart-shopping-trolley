"""Personalised budget management and spending alerts module.

User Story: BPP-04
Module: Personalised budget management and spending alerts module
"""

from decimal import Decimal, InvalidOperation, ROUND_HALF_EVEN, ROUND_HALF_UP

from source.basket.pricing import TWO_DP

TWO_DP = Decimal("0.01")
WARNING_THRESHOLD = Decimal("0.80")

def _failure(message):
    return {"success": False, "message": message}

def _round_currency(amount):
    """Round a Decimal monetary value to 2 decimal places using ROUND_HALF_UP."""
    return amount.quantize(TWO_DP, rounding=ROUND_HALF_UP)

def _validate_amount(value, label, allow_zero=False):
    """Validate and convert a monetary value to a rounded Decimal."""
    if isinstance(value, bool):
        return None, f"Invalid {label}."
    try:
        dec = Decimal(str(value))
    except (InvalidOperation, ValueError, TypeError):
        return None, f"Invalid {label}."

    if not dec.is_finite():
        return None, f"Invalid {label}."
    if allow_zero and dec < 0:
        return None, f"{label.capitalize()} cannot be negative."
    if not allow_zero and dec <= 0:
        return None, f"{label.capitalize()} must be greater than zero."
    return _round_currency(dec), None

class BudgetManager:
    """Manages a shopper's personal budget and spending alert status."""
    def __init__(self, initial_budget=None):
        self.budget = None
        if initial_budget is not None:
            result = self.set_budget(initial_budget)
            if not result["success"]:
                raise ValueError(result["message"])

    def set_budget(self, amount):
        """Set or update the personal shopping budget. Preserves existing budget on failure."""
        validate, error = _validate_amount(amount, "budget", allow_zero=False)
        if error:
            return {"success": False, "message": error, "budget": self.budget,}

        action = "updated" if self.budget is not None else "set"
        self.budget = validate
        return {"success": True, "message": f"Budget {action} to £{self.budget:.2f}.", "budget": self.budget,}

    def remove_budget(self):
        """Remove the currently configured personal shopping budget."""
        if self.budget is None:
            return {"success": False, "message": "No budget set.", "budget": None,}

        self.budget = None
        return {"success": True, "message": "Budget removed.", "budget": None,}

    def calculate_status(self, basket_total, discount=Decimal("0.00")):
        """Recalculate remaining budget and spending alert status after product or discount changes."""
        total_dec, total_err = _validate_amount(basket_total, "basket total", allow_zero=True)
        if total_err:
            return _failure(total_err)

        discount_dec, discount_err = _validate_amount(discount, "discount", allow_zero=True)
        if discount_err:
            return _failure(discount_err)

        effective_total = _round_currency(max(Decimal("0.00"), total_dec - discount_dec))

        if self.budget is None:
            return {"success": True, "message": "No budget configured.", "status": "NO_BUDGET", "alert": None, "budget": None, "basket_total": effective_total, "remaining": None, "percentage_used": None,}

        remaining = _round_currency(self.budget - effective_total)
        percentage_used = ((effective_total / self.budget) * Decimal("100")).quantize(TWO_DP, rounding=ROUND_HALF_UP)

        if effective_total >= self.budget:
            status = "EXCEEDED" if effective_total > self.budget else "REACHED"
            over_by = _round_currency(effective_total - self.budget)
            if over_by > 0:
                alert = f"Budget exceeded by £{over_by:.2f}! Current total: £{effective_total:.2f}."
            else:
                alert = f"Budget reached (£{self.budget:.2f}). Current total: {effective_total:.2f}."
        elif effective_total >= _round_currency(self.budget * WARNING_THRESHOLD):
            status = "WARNING"
            alert = (f"Warning: You have used {percentage_used:.2f}% of your "
                     f"£{self.budget:.2f} budget (£{remaining:.2f} remaining).")

        else:
            status = "OK"
            alert = None

        return {
            "success": True,
            "message": alert if alert else f"Within budget. £{remaining:.2f} remaining.",
            "status": status,
            "alert": alert,
            "budget": self.budget,
            "basket_total": effective_total,
            "remaining": remaining,
            "percentage_used": percentage_used,
        }