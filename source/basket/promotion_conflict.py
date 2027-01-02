"""Promotion Conflict Resolution and Optimal Discount Selection functionality.

User Story: BPP-08
Module: Promotion Conflict Resolution and Optimal Discount Selection"""

from decimal import Decimal, InvalidOperation, ROUND_HALF_UP


class PromotionConflictResolver:
    """Evaluates overlapping promotions and selects the optimal valid combination."""

    def __init__(self):
        self._promotions = {}

    @staticmethod
    def _failure(message, **extra):
        result = {"success": False, "message": message}
        result.update(extra)
        return result

    @staticmethod
    def _validate_amount(value, field_name="amount", allow_zero=False):
        if isinstance(value, bool) or value is None:
            return None, f"{field_name} must be a valid number"
        try:
            amount = Decimal(str(value))
        except (InvalidOperation, ValueError):
            return None, f"{field_name} must be a valid number"
        if not amount.is_finite():
            return None, f"{field_name} must be finite"
        if allow_zero:
            if amount < Decimal("0.00"):
                return None, f"{field_name} cannot be negative"
        else:
            if amount <= Decimal("0.00"):
                return None, f"{field_name} must be greater than zero"
        return amount.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP), None

    @staticmethod
    def _validate_code(code, field_name="promo_id"):
        if not isinstance(code, str) or not code.strip():
            return None, f"{field_name} must be a non-empty string"
        return code.strip().upper(), None

    @staticmethod
    def _validate_products(products, field_name="eligible_products"):
        if products is None:
            return None, None
        if not isinstance(products, (list, tuple, set)) or len(products) == 0:
            return None, f"{field_name} must be a non-empty collection"
        normalised = set()
        for item in products:
            if not isinstance(item, str) or not item.strip():
                return None, f"Each item in {field_name} must be a non-empty string"
            normalised.add(item.strip().lower())
        return sorted(normalised), None

    @staticmethod
    def _validate_incompatible_with(conflicts, own_id):
        if conflicts is None:
            return [], None
        if not isinstance(conflicts, (list, tuple, set)):
            return None, "incompatible_with must be a collection of promotion IDs"
        normalised = set()
        for cid in conflicts:
            if not isinstance(cid, str) or not cid.strip():
                return None, "Each conflict ID must be a non-empty string"
            upper = cid.strip().upper()
            if upper != own_id:
                normalised.add(upper)
        return sorted(normalised), None

    @staticmethod
    def _validate_basket(items):
        if not isinstance(items, list):
            return None, "Basket items must be a list"
        validated = []
        for item in items:
            if not isinstance(item, dict):
                return None, "Each basket item must be a dictionary"
            name = item.get("name")
            if not isinstance(name, str) or not name.strip():
                return None, "Each basket item must have a non-empty name"
            price, err = PromotionConflictResolver._validate_amount(
                item.get("price"), field_name="item price", allow_zero=True
            )
            if err:
                return None, err
            validated.append({"name": name.strip().lower(), "price": price})
        return validated, None

    def register_promotion(
        self,
        promo_id,
        discount_type,
        value,
        eligible_products=None,
        min_spend="0.00",
        stackable=True,
        incompatible_with=None,
        active=True,
    ):
        """Register a promotion rule with eligibility and conflict constraints."""
        norm_id, err = self._validate_code(promo_id, "promo_id")
        if err:
            return self._failure(err)
        if norm_id in self._promotions:
            return self._failure(f"Promotion '{norm_id}' already exists")

        if discount_type not in ("fixed", "percentage"):
            return self._failure("discount_type must be 'fixed' or 'percentage'")

        amount, err = self._validate_amount(value, "value", allow_zero=False)
        if err:
            return self._failure(err)
        if discount_type == "percentage" and amount > Decimal("100.00"):
            return self._failure("Percentage discount cannot exceed 100")

        min_req, err = self._validate_amount(min_spend, "min_spend", allow_zero=True)
        if err:
            return self._failure(err)

        products, err = self._validate_products(eligible_products)
        if err:
            return self._failure(err)

        if not isinstance(stackable, bool):
            return self._failure("stackable must be a boolean")

        conflicts, err = self._validate_incompatible_with(incompatible_with, norm_id)
        if err:
            return self._failure(err)

        if not isinstance(active, bool):
            return self._failure("active must be a boolean")

        record = {
            "promo_id": norm_id,
            "discount_type": discount_type,
            "value": amount,
            "eligible_products": products,
            "min_spend": min_req,
            "stackable": stackable,
            "incompatible_with": conflicts,
            "active": active,
        }
        self._promotions[norm_id] = record
        return {"success": True, "message": "Promotion registered", "promotion": dict(record)}

    def get_promotion(self, promo_id):
        norm_id, err = self._validate_code(promo_id, "promo_id")
        if err or norm_id not in self._promotions:
            return None
        return dict(self._promotions[norm_id])

    def _calculate_single_saving(self, promo, basket_items):
        if not promo["active"]:
            return Decimal("0.00"), False

        eligible_products = promo["eligible_products"]
        eligible_total = Decimal("0.00")
        for item in basket_items:
            if eligible_products is None or item["name"] in eligible_products:
                eligible_total += item["price"]

        if eligible_total <= Decimal("0.00"):
            return Decimal("0.00"), False
        if eligible_total < promo["min_spend"]:
            return Decimal("0.00"), False

        if promo["discount_type"] == "fixed":
            saving = min(promo["value"], eligible_total)
        else:
            saving = (eligible_total * promo["value"] / Decimal("100")).quantize(
                Decimal("0.01"), rounding=ROUND_HALF_UP
            )
            saving = min(saving, eligible_total)

        return saving, True

    def _are_compatible(self, combo):
        if len(combo) <= 1:
            return True
        ids = {p["promo_id"] for p in combo}
        for promo in combo:
            if not promo["stackable"]:
                return False
            if ids.intersection(promo["incompatible_with"]):
                return False
        return True

    def select_optimal_promotions(self, basket_items):
        """Evaluate all eligible promotions and return the optimal valid combination."""
        validated_items, err = self._validate_basket(basket_items)
        if err:
            return self._failure(err)

        original_total = sum((item["price"] for item in validated_items), Decimal("0.00")).quantize(
            Decimal("0.01"), rounding=ROUND_HALF_UP
        )

        if not validated_items:
            return {
                "success": True,
                "message": "Basket is empty; no promotions applied",
                "original_total": Decimal("0.00"),
                "discount": Decimal("0.00"),
                "final_total": Decimal("0.00"),
                "applied_promotions": [],
                "eligible_promotions": [],
            }

        eligible = []
        for promo_id in sorted(self._promotions.keys()):
            promo = self._promotions[promo_id]
            saving, ok = self._calculate_single_saving(promo, validated_items)
            if ok:
                eligible.append((promo, saving))

        if not eligible:
            return {
                "success": True,
                "message": "No eligible promotions for this basket",
                "original_total": original_total,
                "discount": Decimal("0.00"),
                "final_total": original_total,
                "applied_promotions": [],
                "eligible_promotions": [],
            }

        best_discount = Decimal("0.00")
        best_ids = []

        # Backtracking search over valid, mutually compatible combinations.
        # Deterministic tie-breaking: prefer higher discount, then fewer promotions,
        # then lexicographically smaller promotion ID tuple.
        def search(idx, chosen):
            nonlocal best_discount, best_ids
            if idx == len(eligible):
                if not chosen:
                    return
                promos = [p for p, _ in chosen]
                if not self._are_compatible(promos):
                    return
                raw_sum = sum((s for _, s in chosen), Decimal("0.00"))
                capped = min(raw_sum, original_total).quantize(
                    Decimal("0.01"), rounding=ROUND_HALF_UP
                )
                chosen_ids = [p["promo_id"] for p in promos]
                is_better = False
                if capped > best_discount:
                    is_better = True
                elif capped == best_discount:
                    if not best_ids or (len(chosen_ids), chosen_ids) < (len(best_ids), best_ids):
                        is_better = True
                if is_better:
                    best_discount = capped
                    best_ids = chosen_ids
                return

            search(idx + 1, chosen)
            chosen.append(eligible[idx])
            search(idx + 1, chosen)
            chosen.pop()

        search(0, [])

        final_total = (original_total - best_discount).quantize(
            Decimal("0.01"), rounding=ROUND_HALF_UP
        )
        return {
            "success": True,
            "message": "Optimal promotions selected",
            "original_total": original_total,
            "discount": best_discount,
            "final_total": final_total,
            "applied_promotions": best_ids,
            "eligible_promotions": [p["promo_id"] for p, _ in eligible],
        }