# BPP-05 - Symbolic Execution Testing

- **Author:** Delix (dc459)
- **Module Under Test:** `source/basket/promotions.py` (`PromotionManager`)
- **Functions:** `PromotionManager.create_promotion()`, `PromotionManager.update_promotion()`, `PromotionManager.deactivate_promotion()`, `PromotionManager.apply_promotion()`
- **Branch:** `feature/bpp-05-promotions`
- **Tools:** Python `unittest`, `coverage.py`, `z3-solver`

---

## 1. Symbolic Execution Trees

### 1.1 `create_promotion(promo_id, promo_type, eligible_products, min_quantity, start_date, expiry_date, ...)`

```text
                [start: promo parameters]
                            |
                 [expiry_date >= start_date?]
                  /                        \
               False                       True
                |                            |
          return failure          [promo_type == "BOGOF"?]
                                   /                    \
                                 True                  False
                                  |                      |
                         [min_quantity >= 2?]     validate bundle/other
                           /              \
                        False             True
                         |                  |
                   return failure     create promotion
                                      return success
```

### 1.2 `apply_promotion(promo_id, product_code, quantity, unit_price, current_date)`

```text
                [start: promo_id, product, qty, price, date]
                                     |
                             [active == True?]
                              /              \
                           False             True
                            |                  |
                      return failure   [product_code in eligible_products?]
                                        /                                  \
                                     False                                 True
                                      |                                      |
                                return failure          [start_date <= current_date <= expiry_date?]
                                                         /                                          \
                                                      False                                         True
                                                       |                                              |
                                                 return failure                      [redemptions_used < redemption_limit?]
                                                                                      /                                  \
                                                                                   False                                 True
                                                                                    |                                      |
                                                                              return failure                         apply discount
                                                                                                                  redemptions_used += 1
                                                                                                                     return success
```

---

## 2. Symbolic Execution Path Conditions (Z3 Solver)

From `dc459/test/whitebox/symbolic_execution/test_bpp05_symbolic.py`:

| Condition / Path | Symbolic Path Condition (PC) | Z3 Status | Representative Input | Expected Outcome | Actual Outcome |
|---|---|---|---|---|---|
| BOGOF valid quantity | `promo_type == "BOGOF" AND Q >= 2` | `sat` | `Q = 2` | Accepted | Pass |
| BOGOF invalid quantity | `promo_type == "BOGOF" AND Q >= 1 AND Q < 2` | `sat` | `Q = 1` | Rejected | Pass |
| Valid date window | `start_date <= current_date AND current_date <= expiry_date` | `sat` | `2026-12-15` | Applied | Pass |
| Outside date window | `current_date < start_date OR current_date > expiry_date` | `sat` | `2026-12-09` / `2026-12-21` | Rejected | Pass |
| Redemption available | `U < L` | `sat` | `U = 0, L = 1` | Applied | Pass |
| Redemption exhausted | `U >= L` | `sat` | `U = 1, L = 1` | Rejected | Pass |

---

## 3. Results & Limitations

- **Test file:** `dc459/test/whitebox/symbolic_execution/test_bpp05_symbolic.py`
- **Test methods passed:** `24/24`
- **Promotions statement & branch coverage:** `100%` (`132 stmts, 0 miss, 74 branches, 0 partial`)

Full branch coverage does not establish exhaustive path coverage or prove the absence of defects.