# INV-02 - Concolic Testing

Author: Abhinajan (an414)
Tool: Python unittest

## Initial concrete execution

An existing product with stock 10 was successfully
updated from Milk to Fresh Milk.

## Alternative path exploration

| Condition | Alternative input | Expected result |
|---|---|---|
| Changes provided | Empty changes | Rejected |
| Field is editable | Stock field | Rejected |
| Information changed | Original name | Rejected |
| Valid name | Empty name | Rejected |
| Positive price | Original price minus itself | Rejected |
| Valid capacity | 10 - 1 = 9 | Rejected |
| Valid category | Modified invalid category | Rejected |
| Capacity equals stock | M = 10 | Accepted |
| No reserved stock | R = 1 | Barcode change rejected |
| No reserved stock | R = 1 | Deactivation rejected |
| Unique barcode | Existing barcode | Rejected |

## Path calculations

Successful capacity constraint: M >= S.

With S = 10, the minimum accepted capacity is 10.
Negating the constraint gives M < 10, so 9 is rejected.

For barcode changes and deactivation, the initial
successful execution has R = 0. Changing R to 1
explores the restricted update path.

## Results

- Test methods passed: 4/4
- Execution evidence: inv02_concolic_results.txt

The tests use manually derived alternative path inputs.
Reservation states are established through controlled
white-box fixtures rather than completed reservation logic.