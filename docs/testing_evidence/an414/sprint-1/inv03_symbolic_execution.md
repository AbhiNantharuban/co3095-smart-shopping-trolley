# INV-03 - Symbolic Execution

Author: Abhinajan (an414)
Function: replenish_stock()
Technique: Manual symbolic execution

## Symbolic variables

| Symbol | Meaning |
|---|---|
| Q | Delivery quantity |
| S | Current stock |
| M | Maximum stock capacity |
| P | Perishable status |
| R | Expiry required |
| E | Expiry date |
| T | Current date |

## Symbolic tree

```mermaid
flowchart TD
    A[Start] --> B{Valid barcode and existing active product?}
    B -- No --> X[Reject delivery]
    B -- Yes --> C{Valid quantity and Q > 0?}
    C -- No --> X
    C -- Yes --> D{S + Q <= M?}
    D -- No --> X
    D -- Yes --> F{Valid supplier reference and batch?}
    F -- No --> X
    F -- Yes --> G{Expiry required but missing?}
    G -- Yes --> X
    G -- No --> H{Expiry supplied?}
    H -- No --> J[Update stock and record delivery]
    H -- Yes --> I{Valid date and E >= T?}
    I -- No --> X
    I -- Yes --> J
```

## Path calculations

Given S = 20 and M = 100:

- Valid capacity: 20 + Q <= 100
- Therefore Q <= 80
- Maximum accepted quantity: Q = 80
- First rejected quantity: Q = 81

All preceding validation conditions must pass to reach
the capacity check.

## Derived test scenarios

| ID | Path condition | Input | Expected result |
|---|---|---|---|
| SE01 | Invalid barcode type | Integer | Rejected |
| SE02 | Product does not exist | Unknown barcode | Rejected |
| SE03 | Product inactive | Active = False | Rejected |
| SE04 | Q <= 0 | Q = 0 | Rejected |
| SE05 | S + Q > M | Q = 81 | Rejected |
| SE06 | Invalid supplier | Empty string | Rejected |
| SE07 | Invalid delivery reference | Empty string | Rejected |
| SE08 | Duplicate reference | DEL-001 | Rejected |
| SE09 | Invalid batch identifier | BATCH@1 | Rejected |
| SE10 | P = True and E is missing | None | Rejected |
| SE11 | Invalid expiry type | String | Rejected |
| SE12 | E < T | Yesterday | Rejected |
| SE13 | S + Q = M | Q = 80 | Accepted |
| SE14 | P = False, R = False, E absent | None | Accepted |
| SE15 | Optional valid expiry | Future date | Accepted |
| SE16 | P = False, R = True, E absent | None | Rejected |
| SE17 | All validation checks pass | Valid delivery | Stock and history updated |

## Evaluation

The symbolic conditions were manually derived from the
replenishment function and converted into concrete test
inputs.

Rejected deliveries are tested for preservation of existing
catalogue information and delivery history.

The tree groups related validation conditions for readability.
It does not represent exhaustive automated path exploration.

Execution results: inv03_symbolic_results.txt