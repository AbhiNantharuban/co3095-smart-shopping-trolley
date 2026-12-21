# INV-02 - Symbolic Execution

Author: Abhinajan (an414)
Function: update_product()
Tool: Python unittest

## Symbolic variables

- B = existing barcode
- B2 = updated barcode
- S = existing stock
- M = updated maximum capacity
- R = reserved stock
- A = updated active status

## Symbolic tree

```mermaid
flowchart TD
    A[Start] --> B{Product exists?}
    B -- No --> X[Reject update]
    B -- Yes --> C{Non-empty update with permitted fields?}
    C -- No --> X
    C -- Yes --> D{Valid updated product details?}
    D -- No --> X
    D -- Yes --> E{Barcode change permitted?}
    E -- No --> X
    E -- Yes --> F{Deactivation permitted?}
    F -- No --> X
    F -- Yes --> G{Information changed?}
    G -- No --> X
    G -- Yes --> H[Save product and record update]
```

## Derived path conditions

| Path | Condition | Expected result |
|---|---|---|
| SE01-SE02 | Product does not exist | Rejected |
| SE03 | Empty changes | Rejected |
| SE04 | Stock field modified directly | Rejected |
| SE05-SE07 | Invalid product information | Rejected |
| SE08 | M < S | Rejected |
| SE09 | Invalid active status | Rejected |
| SE10 | Duplicate barcode | Rejected |
| SE11 | No information changed | Rejected |
| SE12 | B2 != B and R > 0 | Rejected |
| SE13 | Active product deactivated with R > 0 | Rejected |
| SE14 | Name updated with R > 0 | Accepted |
| SE15 | Unique barcode change with R = 0 | Accepted |
| SE16 | M = S | Accepted |
| SE17 | Deactivation with R = 0 | Accepted |

## Path calculations

Given S = 10:

M >= S
M >= 10

Capacity 9 must be rejected, while capacity 10 is accepted.

Given R = 3:

A barcode change or deactivation of an active product
must be rejected. An ordinary name update remains valid.

## Results

- Test methods passed: 5/5
- Derived test scenarios: 17

Stock and reservation values are established using
controlled white-box fixtures.

The symbolic tree groups related conditions and represents
selected manually derived paths, not exhaustive path exploration.

Execution evidence: inv02_symbolic_results.txt