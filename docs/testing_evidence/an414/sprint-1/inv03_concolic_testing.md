# INV-03 - Concolic Testing

Author: Abhinajan (an414)
Function: replenish_stock()
Tools: unittest and coverage.py

## Initial concrete execution

- Current stock (S): 20
- Delivery quantity (Q): 20
- Maximum capacity (M): 100
- Resulting stock: 40
- Result: Successful delivery

## Alternative path exploration

| Condition | Alternative input | Expected result |
|---|---|---|
| Q > 0 | Q = 0 | Rejected |
| S + Q <= M | Q = 81 | Rejected |
| S + Q = M | Q = 80 | Accepted |
| Valid supplier | Empty supplier | Rejected |
| Valid delivery reference | Empty reference | Rejected |
| Unique reference | Existing reference | Rejected |
| Valid batch | Invalid characters | Rejected |
| Expiry required | Missing expiry | Rejected |
| Valid expiry type | Invalid string | Rejected |
| Expiry not passed | Yesterday | Rejected |
| Valid barcode type | Integer | Rejected |
| Existing product | Unknown barcode | Rejected |
| Active product | Inactive product | Rejected |
| Optional expiry | None and valid date | Accepted |

## Capacity path calculation

Original constraint: S + Q <= M

20 + Q <= 100
Q <= 80

Negated constraint:

20 + Q > 100
Q > 80

The first invalid integer quantity is therefore 81.

## Results

- Test methods passed: 4/4
- Stock statement coverage: 100%
- Stock branch coverage: 100%
- Combined inventory coverage: 78%

The tests use manual concolic path exploration.
Alternative inputs are derived from concrete executions
and selected path constraints.

Full branch coverage does not establish exhaustive path
coverage or prove the absence of defects.