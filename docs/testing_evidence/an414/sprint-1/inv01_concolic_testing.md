# INV-01 - Concolic Testing

Author: Abhinajan (an414)
Tool: Python unittest

## Initial concrete execution

A product was successfully registered with a 13-digit
barcode, price of £1.50 and maximum capacity of 100.

## Derived alternative paths

| Condition | Alternative input | Expected result |
|---|---|---|
| Valid barcode length | 13 - 2 = 11 | Rejected |
| Non-empty name | Empty name | Rejected |
| Valid category | Modified category | Rejected |
| P > 0 | 1.50 - 1.50 = 0 | Rejected |
| M > 0 | 100 - 100 = 0 | Rejected |
| Perishable requires expiry | Expiry = False | Rejected |
| Unique barcode | Existing barcode | Rejected |
| Minimum capacity | M = 1 | Accepted |
| Non-perishable product | Both flags false | Accepted |

## Evaluation

The initial successful execution provides concrete values
for exploring alternative path conditions.

Rejected registrations are checked to ensure they do not
modify the catalogue.

This is manual concolic exploration of selected paths,
rather than exhaustive automated exploration.

Execution evidence: inv01_concolic_results.txt