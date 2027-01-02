# BPP-08 - Concolic Testing

- **Author:** Delix (dc459)
- **Module Under Test:** `source/basket/promotion_conflict.py` (`PromotionConflictResolver`)
- **Functions:** `PromotionConflictResolver.register_promotion()`, `PromotionConflictResolver._calculate_single_saving()`, `PromotionConflictResolver._are_compatible()`, `PromotionConflictResolver.select_optimal_promotions()`
- **Branch:** `feature/bpp-08-promotion-conflicts`
- **Tools:** Python `unittest`, `coverage.py`

---

## 1. Initial Concrete Execution

- **Seed promotion:** `promo_id = "C1"`, `discount_type = "fixed"`, `value = £4.00`, `min_spend = £10.00`, `stackable = True`, `active = True`
- **Seed basket:** `[{"name": "Item", "price": "15.00"}]` → Eligible & applied (`discount = £4.00`, `final_total = £11.00`)

---

## 2. Alternative Path Exploration (Concolic Testing)

From `dc459/test/whitebox/concolic_testing/test_bpp08_concolic.py`:

| Condition | Alternative input | Expected result | Actual result |
|---|---|---|---|
| `eligible_total >= min_spend` | `price = 15.00`, `min_spend = 10.00` | `discount == £4.00` | Pass |
| `eligible_total < min_spend` | `price = 9.00`, `min_spend = 10.00` | `discount == £0.00` | Pass |
| `active == False` | `active = False`, `price = 15.00` | `discount == £0.00` | Pass |
| `stackable == False` | `C1 = £4.00 (non-stackable)`, `C2 = £6.00 (stackable)`, `price = 15.00` | `applied_promotions == ["C2"]` | Pass |

---

## 3. Constraint Negation Calculation

- **Original constraint (minimum spend):** `E >= M`
- **Negated constraint:** `E < M`
- **Boundary pair for `M = £10.00`:** `E = £9.99` (ineligible, `discount = £0.00`) vs `E = £10.00` (eligible, `discount = £4.00`)

- **Original constraint (compatibility):** `stackable == True AND incompatible == False`
- **Negated constraint:** `stackable == False OR incompatible == True`
- **Concrete flip:** Setting `C1.stackable = False` rejects the `{C1, C2}` combination and forces selection of the highest-saving single promotion (`C2 = £6.00`).

---

## 4. Results & Limitations

- **Test methods passed:** `26/26`
- **Statement coverage (`source/basket/promotion_conflict.py`):** `100%` (`177 stmts, 0 miss`)

The tests use manual concolic path exploration. Alternative inputs are derived from concrete executions and selected path constraints.

Full statement coverage does not establish exhaustive path coverage across arbitrarily large promotion sets or prove the absence of defects.