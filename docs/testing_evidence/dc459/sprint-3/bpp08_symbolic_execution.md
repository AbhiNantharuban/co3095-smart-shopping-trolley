# BPP-08 - Symbolic Execution Testing

- **Author:** Delix (dc459)
- **Module Under Test:** `source/basket/promotion_conflict.py` (`PromotionConflictResolver`)
- **Functions:** `PromotionConflictResolver.register_promotion()`, `PromotionConflictResolver._calculate_single_saving()`, `PromotionConflictResolver._are_compatible()`, `PromotionConflictResolver.select_optimal_promotions()`
- **Branch:** `feature/bpp-08-promotion-conflicts`
- **Tools:** Python `unittest`, `coverage.py`, `z3-solver`

---

## 1. Symbolic Execution Trees

### 1.1 `_calculate_single_saving(promo, basket_items)`

```text
               [start: promo, basket_items]
                            |
                     promo["active"]?
                      /            \
                   False           True
                    |                |
             return (0.00, False)  sum eligible_total
                                     |
                           [eligible_total > 0?]
                             /               \
                          False              True
                           |                   |
                    return (0.00, False)  [eligible_total >= min_spend?]
                                            /                        \
                                         False                       True
                                          |                            |
                                   return (0.00, False)   [discount_type == "fixed"?]
                                                            /                      \
                                                          True                    False
                                                           |                        |
                                              min(value, eligible_total)   min(pct_saving, eligible_total)
                                                           \                      /
                                                           return (saving, True)
```

### 1.2 `_are_compatible(combo)`

```text
                    [start: combo]
                          |
                  [len(combo) <= 1?]
                   /              \
                 True             False
                  |                 |
             return True    [for each promo in combo]
                                    |
                            [promo["stackable"]?]
                             /                 \
                          False                True
                           |                     |
                      return False   [ids intersects incompatible_with?]
                                       /                             \
                                     True                           False
                                      |                               |
                                 return False                   next promo
                                                                      |
                                                                return True
```

---

## 2. Symbolic Execution Path Conditions (Z3 Solver)

From `dc459/test/whitebox/symbolic_execution/test_bpp08_symbolic.py` with `min_spend = £10.00`, `discount_val = £5.00`:

| Test ID | Symbolic Path Condition (PC) | Z3 Status | Derived Concrete Model | Expected Outcome | Actual Outcome |
|---|---|---|---|---|---|
| `test_symbolic_paths` (Path 1) | `eligible_total > 0 AND min_spend == 10 AND eligible_total >= min_spend AND discount_val == 5` | `sat` | `eligible_total = 12.00` | `discount == £5.00` | Pass |
| `test_symbolic_paths` (Path 2) | `eligible_total > 0 AND min_spend == 10 AND eligible_total < min_spend` | `sat` | `eligible_total = 8.00` | `discount == £0.00` | Pass |
| `test_symbolic_paths` (Path 3) | `incompatible == True` | `sat` | `incompatible = True` | Combination rejected | Pass |

---

## 3. Results & Limitations

- **Test file:** `dc459/test/whitebox/symbolic_execution/test_bpp08_symbolic.py`
- **Statement coverage (`source/basket/promotion_conflict.py`):** `100%` (`177 stmts, 0 miss`)

Full statement coverage does not establish exhaustive path coverage across arbitrarily large promotion sets or prove the absence of defects.