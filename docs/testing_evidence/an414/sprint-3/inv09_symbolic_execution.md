# INV-09 - Symbolic Execution

Author: Abhinajan (an414)
Function: recommend_restock()

## Symbolic variables

- s = physical stock
- a = available stock
- d = average daily sales
- l = supplier lead time
- b = safety stock
- i = incoming stock
- m = maximum capacity
- n = minimum order quantity
- t = target stock
- q = required quantity
- c = remaining storage capacity

## Symbolic tree

```mermaid
flowchart TD
    A[Start] --> B{Valid product and replenishment inputs?}
    B -- No --> X[Reject]
    B -- Yes --> C[Calculate target stock and required quantity]
    C --> D[Calculate remaining storage capacity]
    D --> E{Product active?}
    E -- No --> F[INACTIVE]
    E -- Yes --> G{Capacity negative?}
    G -- Yes --> H[CONSTRAINT_CONFLICT]
    G -- No --> I{Required quantity = 0?}
    I -- Yes --> J[NO_RESTOCK_REQUIRED]
    I -- No --> K{Order exceeds remaining capacity?}
    K -- Yes --> H
    K -- No --> L[RESTOCK_REQUIRED]
```

## Derived path conditions

Using physical and available stock of 20 units
and maximum capacity of 100:

| Path | Constraint | Concrete input | Expected result |
|---|---|---|---|
| SE01 | q = 0 | t=20, i=0 | NO_RESTOCK_REQUIRED |
| SE02 | 0 < q <= c | t=21, n=1 | RESTOCK_REQUIRED |
| SE03 | n > q and n <= c | t=30, n=15 | Recommend 15 |
| SE04 | q > c | t=101, n=1 | CONSTRAINT_CONFLICT |
| SE05 | n > c | t=30, n=81 | CONSTRAINT_CONFLICT |
| SE06 | c < 0 | i=81 | CONSTRAINT_CONFLICT |
| SE07 | Product inactive | active=False | INACTIVE |

## Path calculation

Lead time demand = ceil(d * l)

Target stock = lead time demand + b

Required quantity = max(0, t - a - i)

Remaining capacity = m - s - i

Recommended quantity = max(q, n), provided the
required order fits within remaining capacity.

Example:

Target stock = 30
Available stock = 20
Minimum order quantity = 15
Incoming stock = 0

Required quantity = 30 - 20 = 10

Remaining capacity = 100 - 20 = 80

Recommended quantity = max(10, 15) = 15

## Results

- Test methods passed: 1/1
- Execution time: 0.002 seconds
- Result: All passed

The tests use manual symbolic path derivation rather
than exhaustive automated symbolic execution.

Execution evidence: inv09_symbolic_results.txt