# BPP-02 - Concolic Testing

Author: Delix (dc459)
Function: update_quantity(), remove_product(), remove_products()
Tools: unittest and coverage.py

## Initial concrete execution

- Product: Milk (`1001`)
- Current basket quantity: 2
- Updated quantity (Q): 3
- Stock (S): 10
- Maximum quantity (M): 5
- Resulting subtotal: £6.90
- Result: Successful quantity update

## Alternative path exploration

| Condition | Alternative input | Expected result |
|---|---|---|
| Valid barcode type | Integer `1001` | Rejected |
| Non-empty barcode | `""` | Rejected |
| Digit-only barcode | `"ABC"` | Rejected |
| Q > 0 | Q = 0 | Rejected |
| Product in basket | `"9999"` | Rejected |
| Q <= stock (Bread, S = 4) | Q = 5 | Rejected |
| Q = stock (Bread, S = 4) | Q = 4 | Accepted |
| Q <= max_quantity (Milk, M = 5) | Q = 6 | Rejected |
| Q = max_quantity (Milk, M = 5) | Q = 5 | Accepted |
| Valid stock | stock = -1 | Rejected |
| Product available | available = False | Rejected |
| Single removal exists | `"9999"` | Rejected |
| Non-empty removal list | `[]` | Rejected |
| Unique removal barcodes | `["1001", "1001"]` | Rejected |
| Valid multi-removal | `["1001", "1002"]` | Accepted |

## Quantity path calculation

Original constraint (Milk): Q <= M
Q <= 5

Negated constraint:
Q > 5

The first invalid integer quantity for Milk is therefore 6.

Original constraint (Bread): Q <= S
Q <= 4

Negated constraint:
Q > 4

The first invalid integer quantity for Bread is therefore 5.

## Results

- Test methods passed: 4/4
- Combined basket coverage: 74%

The tests use manual concolic path exploration.
Alternative inputs are derived from concrete executions
and selected path constraints.

Full branch coverage does not establish exhaustive path
coverage or prove the absence of defects.
