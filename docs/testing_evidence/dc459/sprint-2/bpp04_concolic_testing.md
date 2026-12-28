# BPP-04 - Concolic & Symbolic Execution Testing

- **Author:** Delix (dc459)
- **Module Under Test:** `source/basket/budget.py` (`BudgetManager`)
- **Functions:** `BudgetManager.set_budget()`, `BudgetManager.remove_budget()`, `BudgetManager.calculate_status()`
- **Branch:** `feature/bpp-04-budget-management`
- **Tools:** Python `unittest`, `coverage.py`, `z3-solver`

---

## 1. Symbolic Execution Trees

### 1.1 `set_budget(amount)`

```text
                [start: amount]
                       |
            is_valid_type & finite?
             /                  \
           False                True
            |                     |
      return failure        [amount > 0?]
                             /          \
                          False         True
                           |              |
                     return failure  [self.budget is None?]
                                      /                \
                                   True                False
                                    |                    |
                              msg="...set..."      msg="...updated..."
                              return success       return success
```

### 1.2 `calculate_status(basket_total, discount="0.00")`

```text
           [start: budget, basket_total, discount]
                            |
                 budget is None?
                 /              \
               True             False
                |                 |
         return NO_BUDGET   [effective_total = max(0, total - discount)]
                                  |
                        [ratio = effective_total / budget]
                         /         |           |          \
                    < 0.80    0.80..0.99    == 1.00      > 1.00
                      |            |           |           |
                   OK (no       WARNING     REACHED    EXCEEDED
                    alert)      (alert)     (rem=0)    (rem<0)
```

---

## 2. Initial Concrete Execution

- **Set budget:** `amount = £100.00` → Accepted (`budget = £100.00`)
- **Basket total:** `£50.00`, `discount = £0.00` → Status: `OK` (`£50.00` remaining)
- **Discount recalculation:** `£90.00` (`WARNING`) with `£15.00` discount → `£75.00` (`OK`)

---

## 3. Alternative Path Exploration (Concolic Testing)

| Condition | Alternative input | Expected result | Actual result |
|---|---|---|---|
| `budget > 0` | `budget = 0.00` | Rejected (existing preserved) | Pass |
| `budget > 0` | `budget = -1.00` | Rejected (existing preserved) | Pass |
| `total < 80% budget` | `total = 79.99` | `OK` | Pass |
| `total >= 80% budget` | `total = 80.00` | `WARNING` | Pass |
| `total < 100% budget` | `total = 99.99` | `WARNING` | Pass |
| `total == 100% budget` | `total = 100.00` | `REACHED` | Pass |
| `total > 100% budget` | `total = 100.01` | `EXCEEDED` | Pass |

---

## 4. Constraint Negation Calculation

- **Original constraint (budget):** `B > 0`
- **Negated constraint:** `B <= 0`
- **First invalid budget boundary:** `0.00`

- **Original constraint (warning threshold):** `T >= 0.80 * B`
- **Negated constraint:** `T < 0.80 * B`
- **Boundary pair for `B = £100.00`:** `£79.99` (`OK`) vs `£80.00` (`WARNING`)

---

## 5. Symbolic Execution Path Conditions (Z3 Solver)

From `dc459/test/whitebox/symbolic_execution/test_bpp04_symbolic.py` with fixed budget `B = £100.00`:

| Test ID | Symbolic Path Condition (PC) | Z3 Status | Derived Concrete Model (`t`) | Expected Outcome | Actual Outcome |
|---|---|---|---|---|---|
| `test_se01_ok_region` | `t >= 0 AND t < 80` | `sat` | Value in `[0, 80)` | `status == "OK"` | Pass |
| `test_se02_warning_region` | `t >= 80 AND t < 100` | `sat` | Value in `[80, 100)` | `status == "WARNING"` | Pass |
| `test_se03_exceeded_region` | `t > 100` | `sat` | Value in `(100, +inf)` | `status == "EXCEEDED"` | Pass |

---

## 6. Results & Limitations

- **Test methods passed:** `30/30`
- **Budget statement & branch coverage:** `100%` (`65 stmts, 0 miss, 28 branches, 0 partial`)

The tests use manual concolic path exploration. Alternative inputs are derived from concrete executions and selected path constraints.

Full branch coverage does not establish exhaustive path coverage or prove the absence of defects.
