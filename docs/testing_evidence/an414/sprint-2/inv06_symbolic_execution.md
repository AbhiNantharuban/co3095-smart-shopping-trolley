# INV-06 - Symbolic Execution

Author: Abhinajan (an414)

Functions: _validate_stock_information(), _validate_thresholds(),
_classify_availability(), get_stock_availability()

## Symbolic variables

- q = available stock
- c = critical threshold
- r = reorder threshold
- m = maximum capacity
- a = active status
- i = incoming stock
- d = expected demand
- f = forecast stock

## Symbolic tree

```mermaid
flowchart TD
    A[Start] --> B{Valid inventory information?}
    B -- No --> X[Reject]
    B -- Yes --> C{Valid thresholds?}
    C -- No --> X
    C -- Yes --> D{Valid forecast inputs?}
    D -- No --> X
    D -- Yes --> E[Calculate available and projected stock]
    E --> F{Product active?}
    F -- No --> G[INACTIVE]
    F -- Yes --> H{q = 0?}
    H -- Yes --> I[OUT_OF_STOCK]
    H -- No --> J{q <= c?}
    J -- Yes --> K[CRITICALLY_LOW]
    J -- No --> L{q < r?}
    L -- Yes --> M[BELOW_REORDER_THRESHOLD]
    L -- No --> N[SUFFICIENT]
```

## Derived path conditions

| Path | Constraint | Concrete input | Expected result |
|---|---|---|---|
| SE01 | a = False | q = 10 | INACTIVE |
| SE02 | q = 0 | 0 | OUT_OF_STOCK |
| SE03 | 0 < q <= c | 5 | CRITICALLY_LOW |
| SE04 | c < q < r | 15 | BELOW_REORDER_THRESHOLD |
| SE05 | q >= r | 25 | SUFFICIENT |

Additional paths examine invalid thresholds, inconsistent
inventory records and invalid forecast quantities.

Valid thresholds must satisfy:

- 1 <= r <= m
- 0 <= c < r

## Path calculation

f = q + i - d

Projected stock = max(0, f)

Projected shortfall = max(0, -f)

Using q = 10:

- 10 + 20 - 5 = 25
- 10 + 0 - 10 = 0
- 10 + 0 - 11 = -1, shortfall = 1
- 10 + 91 - 0 = 101, exceeding maximum capacity

## Results

- Test methods passed: 4/4
- Execution time: 0.002 seconds
- Result: All passed

The tests use manual symbolic path derivation rather
than exhaustive automated symbolic execution.

Execution evidence: inv06_symbolic_results.txt