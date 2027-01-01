# BPP-07 - Concolic & Symbolic Execution Testing

- **Author:** Delix (dc459)
- **Module Under Test:** `source/basket/voucher.py` (`VoucherManager`)
- **Functions:** `VoucherManager.create_voucher()`, `VoucherManager.update_voucher()`, `VoucherManager.deactivate_voucher()`, `VoucherManager.apply_voucher()`, `VoucherManager._validate_voucher()`, `VoucherManager._validate_amount()`
- **Branch:** `feature/bpp-07-discount-vouchers`
- **Tools:** Python `unittest`, `coverage.py`, `z3-solver`

---

## 1. Symbolic Execution Trees

### 1.1 Percentage Discount Validation (`_validate_voucher`)

```text
               [start: discount_type = "percentage", value = p]
                                     |
                           is_valid_amount(p) & p > 0?
                            /                       \
                          False                     True
                           |                          |
                     return failure              [p <= 100?]
                                                /           \
                                             False          True
                                              |               |
                                        return failure  voucher valid /
                                                        create_voucher succeeds
```

### 1.2 Minimum Spend Threshold (`apply_voucher`)

```text
                 [start: code, basket_items, current_date]
                                     |
                 valid code, basket, date, active, not expired,
                           and under redemption limit?
                            /                       \
                          False                     True
                           |                          |
                     return failure     calculate eligible_total (t)
                                                      |
                                         [t >= voucher["min_spend"]?]
                                          /                        \
                                       False                       True
                                        |                            |
                                  return failure      apply discount (clamped),
                                  (no mutation)       used_count += 1, return success
```

---

## 2. Initial Concrete Execution

- **Create percentage voucher:** `code = "SEP1"`, `discount_type = "percentage"`, `value` in `(0, 100]` → Accepted (`success = True`)
- **Apply voucher with min spend:** `min_spend = £20.00`, `basket_items = [{"name": "A", "price": "25.00"}]` → Deal applied (`success = True`, `used_count = 1`)

---

## 3. Alternative Path Exploration (Concolic Testing)

From `dc459/test/whitebox/concolic_testing/test_bpp07_concolic.py`:

| Condition | Alternative input | Expected result | Actual result |
|---|---|---|---|
| `eligible_total >= min_spend` | `price = 25.00` (`min_spend = 20.00`) | `success == True` | Pass |
| `eligible_total < min_spend` | Z3-solved `failing_total` in `[0, 20.00)` | `success == False` | Pass |

---

## 4. Constraint Negation Calculation

- **Original constraint (percentage bound):** `0 < p <= 100`
- **Negated constraint:** `p > 100`
- **First invalid percentage boundary:** `100.01`

- **Original constraint (minimum spend):** `t >= 20.00`
- **Negated constraint:** `0 <= t < 20.00`
- **Boundary pair for `min_spend = £20.00`:** `t = £20.00` (succeeds) vs `t = £19.99` (fails)

---

## 5. Symbolic Execution Path Conditions (Z3 Solver)

From `dc459/test/whitebox/symbolic_execution/test_bpp07_symbolic.py`:

| Test ID | Symbolic Path Condition (PC) | Z3 Status | Derived Concrete Model | Expected Outcome | Actual Outcome |
|---|---|---|---|---|---|
| `test_se01_valid_percentage_range` | `x > 0 AND x <= 100` | `sat` | Value in `(0, 100]` | `success == True` | Pass |
| `test_se02_invalid_percentage_above_100` | `x > 100` | `sat` | Value in `(100, +inf)` | `success == False` | Pass |

---

## 6. Results & Limitations

- **Test methods passed:** `44/44` (`0.025s`)
- **Voucher statement coverage (`source/basket/voucher.py`):** `100%` (`190 stmts, 0 miss`)

The tests use manual concolic path exploration combined with Z3 constraint solving for symbolic threshold regions. Z3 models are rounded to 2 decimal places (`as_decimal(2)`) to match currency precision, so symbolic constraints do not capture sub-penny rounding edge cases. Full statement coverage does not establish exhaustive path coverage or prove the absence of defects.