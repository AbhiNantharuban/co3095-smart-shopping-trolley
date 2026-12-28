"""Meal Deal Eligibility and Discount Application functionality.
User Story: BPP-06
Module: Meal Deal Eligibility and Discount Application"""
from calendar import error
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from typing import final
from urllib import response

ELIGIBLE_CATEGORIES = ("main", "snack", "drink")

class MealDealManager:
    """Identify eligible meal deal combination and apply optimal discounts."""

    def __init__(self, deal_price = "3.50"):
        """Initialise the meal deal manager with a validated positive deal price."""
        valid_price = self._validate_amount(deal_price, allow_zero=False)
        if valid_price is None:
            raise ValueError("Meal deal price must be a finite positive number.")
        self.deal_price = valid_price

    def set_deal_price(self, deal_price):
        """Update the configured meal deal price without changing it on failure."""
        valid_price = self._validate_amount(deal_price, allow_zero=False)
        if valid_price is None:
            return self._failure("Invalid meal deal price. Must be a finite positive number.",
                                 deal_price = self.deal_price,)

        self.deal_price = valid_price
        return {"success": True,
                "message": f"Meal deal price updated to £{self.deal_price:.2f}.",
                "deal_price": self.deal_price,}

    def evaluate_basket(self, items):
        """Evaluate basket items and apply optimal meal deal discounts.

        Each item must be a dict containing at least:
        {"name": str, "category": str, "price": number/str}

        Does not mutate the input list or its dictionaries."""

        if not isinstance(items, list):
            return self._failure("Basket items must be provided as a list.")
        mains, snacks, drinks, ineligible = [], [], [], []
        original_total = Decimal("0.00")

        for item in items:
            validated_item, error = self._validate_item(item)
            if error is not None:
                return self._failure(error)

            original_total += validated_item["price"]
            category = validated_item["category"]

            if category == "main":
                mains.append(validated_item)
            elif category == "snack":
                snacks.append(validated_item)
            elif category == "drink":
                drinks.append(validated_item)
            else:
                ineligible.append(validated_item)

        # Sort highest price first so multiple deals maximise shopper savings.
        mains.sort(key=lambda entry: entry["price"], reverse=True)
        snacks.sort(key=lambda entry: entry["price"], reverse=True)
        drinks.sort(key=lambda entry: entry["price"], reverse=True)

        possible_deals = min(len(mains), len(snacks), len(drinks))
        deals_applied = 0
        total_discount = Decimal("0.00")
        applied_combos = []

        for idx in range(possible_deals):
            main_item = mains[idx]
            snack_item = snacks[idx]
            drink_item = drinks[idx]

            combo_price = ( main_item["price"] + snack_item["price"] + drink_item["price"])

            if combo_price > self.deal_price:
                savings = (combo_price - self.deal_price).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

                deals_applied += 1
                total_discount += savings
                applied_combos.append({"main": main_item["name"], "snack": snack_item["name"], "drink": drink_item["name"], "original_price": combo_price.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP),
                                       "deal_price": self.deal_price,
                                       "savings": savings,})

        original_total = original_total.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
        total_discount = total_discount.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
        final_total = max(Decimal("0.00"), original_total - total_discount).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

        return {"success": True,
                "deal_price": self.deal_price,
                "deals_applied": deals_applied,
                "original_total": original_total,
                "discount": total_discount,
                "final_total": final_total,
                "combos": applied_combos,
                "ineligible_count": len(ineligible),}

    def _validate_item(self, item):
        """Validate a single basket item dict and return (normalised_item, error)."""
        if not isinstance(item, dict):
            return None, "Each basket item must be a dictionary."

        name = item.get("name")
        if not isinstance(name, str) or not name.strip():
            return None, "Each item must have a non-empty string name."

        category = item.get("category")
        if not isinstance(category, str) or not category.strip():
            return None, "Each item must have a non-empty string category."

        price = self._validate_amount(item.get("price"), allow_zero = True)
        if price is None:
            return None, "Each item must have a valid non-negative price."

        return ({"name": name.strip(),
                "category": category.strip().lower(),
                "price": price,}, None,)

    @staticmethod
    def _validate_amount(value, allow_zero = True):
        """Return a quantized Decimal if value is valid, otherwise None."""

        if isinstance(value, bool) or value is None:
            return None
        try:
            amount =  Decimal(str(value))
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
    def _failure(message, deal_price = None):
        """Return a consistent validation failure response."""

        response = {"success": False,
                    "message": message,}

        if deal_price is not None:
            response["deal_price"] = deal_price
        return response
