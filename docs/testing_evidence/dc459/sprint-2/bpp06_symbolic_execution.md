# BPP-06 - Symbolic Execution Testing

- **Author:** Delix (dc459)
- **Module Under Test:** `source/basket/meal_deal.py` (`MealDealManager`)
- **Functions:** `MealDealManager.set_deal_price()`, `MealDealManager.evaluate_basket()`, `MealDealManager._validate_item()`, `MealDealManager._validate_amount()`
- **Branch:** `feature/bpp-06-meal-deal`
- **Tools:** Python `unittest`, `coverage.py`, `z3-solver`

---

## 1. Symbolic Execution Trees

### 1.1 `set_deal_price(deal_price)`

```text
               [start: deal_price]
                        |
          is_valid_type & finite?
            /                 \
          False               True
           |                    |
     return failure      [deal_price > 0?]
                          /             \
                       False            True
                        |                 |
                  return failure   update self.deal_price
                  (preserve old)   return success
```

### 1.2 `evaluate_basket(items)`

```text
                    [start: items]
                          |
                isinstance(items, list)?
                 /                    \
               False                  True
                |                       |
          return failure       [for each item in items]
                                        |
                              _validate_item(item)
                               /                 \
                            error                valid
                             |                     |
                       return failure      group by category:
                       (no mutation)   main | snack | drink | other
                                                   |
                                      sort desc by price per group
                                                   |
                                   possible = min(mains, snacks, drinks)
                                                   |
                                    [combo_price > self.deal_price?]
                                     /                            \
                                  False                          True
                                   |                               |
                              no deal applied              saving = combo - deal
                                                           deals_applied += 1
                                                           total_discount += saving
```

---

## 2. Symbolic Execution Path Conditions (Z3 Solver)

From `dc459/test/whitebox/symbolic_execution/test_bpp06_symbolic.py` with `B = £3.50`, `snack = £1.00`, `drink = £1.00`:

| Test ID | Symbolic Path Condition (PC) | Z3 Status | Derived Concrete Model (`m`) | Expected Outcome | Actual Outcome |
|---|---|---|---|---|---|
| `test_se01_no_saving_region` | `m >= 0 AND m + 2 <= 3.5` | `sat` | Value in `[0, 1.50]` | `deals_applied == 0` | Pass |
| `test_se02_saving_region` | `m + 2 > 3.5` | `sat` | Value in `(1.50, +inf)` | `deals_applied == 1` | Pass |

---

## 3. Results

- **Test file:** `dc459/test/whitebox/symbolic_execution/test_bpp06_symbolic.py`
- **Meal deal statement & branch coverage (`source/basket/meal_deal.py`):** `100%` (`90 stmts, 0 miss, 38 branches, 0 partial`)