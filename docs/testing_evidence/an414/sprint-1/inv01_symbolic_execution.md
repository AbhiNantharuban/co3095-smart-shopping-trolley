# INV-01 - Symbolic Execution

Author: Abhinajan (an414)
Functions: register_product(), _validate_product()

## Symbolic variables

- B = barcode
- N = product name
- C = category
- P = price
- M = maximum stock
- F = perishable status
- E = expiry required

## Symbolic tree

```mermaid
flowchart TD
    A[Start] --> B{Valid barcode?}
    B -- No --> X[Reject product]
    B -- Yes --> C{Valid name and category?}
    C -- No --> X
    C -- Yes --> D{Finite positive price?}
    D -- No --> X
    D -- Yes --> E{Positive integer capacity?}
    E -- No --> X
    E -- Yes --> F{Valid perishable and expiry flags?}
    F -- No --> X
    F -- Yes --> G{Barcode unique?}
    G -- No --> X
    G -- Yes --> H[Register product with zero stock]
```

## Derived path conditions

| Path | Constraint violated | Concrete input |
|---|---|---|
| SE01 | Barcode is not a string | 123 |
| SE02 | Barcode is not ASCII | Unicode digits |
| SE03 | Barcode is not numeric | ABCDEFGH |
| SE04 | Invalid barcode length | 123 |
| SE05 | Name is empty | Empty string |
| SE06 | Category is invalid | unknown |
| SE07 | Price cannot be converted | abc |
| SE08 | Price is not finite | NaN |
| SE09 | P <= 0 | 0 |
| SE10 | M <= 0 | 0 |
| SE11 | M is not an integer | 1.5 |
| SE12 | F is not Boolean | yes |
| SE13 | E is not Boolean | yes |
| SE14 | F = True and E = False | False |

Every rejected path should preserve the existing catalogue.

Additional paths test successful registration, duplicate
barcodes and non-perishable products.

## Path calculation

A valid barcode length belongs to {8, 12, 13, 14}.

Maximum stock must satisfy M > 0, meaning the smallest
valid integer capacity is 1.

For perishable products, F implies E. Therefore,
F = True and E = False must be rejected.

## Results

- Test methods passed: 4/4
- Test scenarios: 17
- Result: All passed

The symbolic tree groups related validation conditions.
The tests use manual path derivation rather than
exhaustive automated symbolic execution.

Stock and active-state constraints controlled by other
operations are addressed through the relevant user stories.