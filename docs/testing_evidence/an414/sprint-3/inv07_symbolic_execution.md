# INV-07 - Symbolic Execution

Author: Abhinajan (an414)
Function: write_off_stock()

## Symbolic variables

- q = write-off quantity
- s = physical batch stock
- r = reserved stock
- d = damaged stock
- p = unit price
- v = financial value

## Symbolic tree

```mermaid
flowchart TD
    A[Start] --> B{Valid product and batch identifiers?}
    B -- No --> X[Reject]
    B -- Yes --> C{Positive integer quantity?}
    C -- No --> X
    C -- Yes --> D{Valid reason and transaction reference?}
    D -- No --> X
    D -- Yes --> E{Unique transaction reference?}
    E -- No --> X
    E -- Yes --> F{Quantity within physical stock?}
    F -- No --> X
    F -- Yes --> G{Quantity within unreserved stock?}
    G -- No --> X
    G -- Yes --> H[Calculate financial value]
    H --> I[Update inventory and record write-off]
```

## Derived path conditions

Using physical stock of 20 and reserved stock of 6:

| Path | Constraint | Concrete input | Expected result |
|---|---|---|---|
| SE01 | q <= 0 | q = 0 | Rejected |
| SE02 | q > s | q = 21 | Rejected |
| SE03 | q > s - r | q = 15 | Rejected |
| SE04 | 0 < q <= s - r | q = 14 | Accepted |

## Path calculation

Maximum permitted write-off:

s - r = 20 - 6 = 14

Physical stock after write-off:

20 - 14 = 6

Financial value:

v = q * p

The remaining physical stock must be sufficient to
preserve existing reservations.

## Results

- Test methods passed: 1/1
- Result: All passed

The symbolic tree includes the main validation decisions.
The symbolic test exercises selected quantity paths
rather than exhaustive automated symbolic execution.

Execution evidence: inv07_symbolic_results.txt