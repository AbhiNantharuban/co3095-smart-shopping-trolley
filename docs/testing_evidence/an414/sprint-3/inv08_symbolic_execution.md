# INV-08 - Symbolic Execution

Author: Abhinajan (an414)
Function: reconcile_stock()

## Symbolic variables

- s = recorded batch stock
- q = physical stock count
- r = reserved stock
- d = damaged stock
- m = maximum capacity
- t = approval threshold
- a = approval status
- p = unit price

## Symbolic tree

```mermaid
flowchart TD
    A[Start] --> B{Valid product and batch identifiers?}
    B -- No --> X[Reject]
    B -- Yes --> C{Valid count and approval inputs?}
    C -- No --> X
    C -- Yes --> D{Reserved and damaged stock protected?}
    D -- No --> X
    D -- Yes --> E{Within maximum capacity?}
    E -- No --> X
    E -- Yes --> F{Discrepancy exceeds threshold?}
    F -- Yes --> G{Approved?}
    G -- No --> X
    G -- Yes --> H{Physical count equals recorded stock?}
    F -- No --> H
    H -- Yes --> I[MATCHED]
    H -- No --> J{Physical count below recorded stock?}
    J -- Yes --> K[SHORTAGE]
    J -- No --> L[SURPLUS]
    I --> M[Record reconciliation]
    K --> M
    L --> M
```

## Derived path conditions

Using recorded stock of 20, reserved stock of 6,
zero damaged stock, maximum capacity of 100 and
an approval threshold of 5:

| Path | Constraint | Concrete input | Expected result |
|---|---|---|---|
| SE01 | q < 0 | q = -1 | Rejected |
| SE02 | q < r | q = 5 | Rejected |
| SE03 | q > m | q = 101 | Rejected |
| SE04 | Discrepancy > t and not approved | q = 14, a=False | Rejected |
| SE05 | Discrepancy > t and approved | q = 14, a=True | SHORTAGE |
| SE06 | q = s | q = 20 | MATCHED |
| SE07 | q > s | q = 25 | SURPLUS |

## Path calculation

Discrepancy = q - s

Financial value = discrepancy * p

For a physical count of 14:

14 - 20 = -6 units

Absolute discrepancy = 6

Since 6 > 5, approval is required before the
inventory adjustment can be applied.

## Results

- Test methods passed: 1/1
- Execution time: 0.002 seconds
- Result: All passed

The tests use manual symbolic path derivation rather
than exhaustive automated symbolic execution.

Execution evidence: inv08_symbolic_results.txt