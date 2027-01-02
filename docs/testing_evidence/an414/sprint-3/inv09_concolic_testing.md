# INV-09 - Concolic Testing

Author: Abhinajan (an414)
Tool: Python unittest

## Initial concrete execution

Available stock = 20
Maximum capacity = 100
Target stock = 20
Incoming stock = 0
Minimum order quantity = 1

Required quantity = max(0, 20 - 20 - 0) = 0

Initial result: NO_RESTOCK_REQUIRED

## Derived alternative paths

| Condition | Alternative input | Expected result |
|---|---|---|
| Target <= available stock | Target = 21 | RESTOCK_REQUIRED |
| Required order fits capacity | Target = 101 | CONSTRAINT_CONFLICT |
| Minimum order fits capacity | Target = 21, minimum = 81 | CONSTRAINT_CONFLICT |
| Incoming stock fits capacity | Incoming = 81 | CONSTRAINT_CONFLICT |
| Required order exceeds capacity | Target = 100 | RESTOCK_REQUIRED |

## Path calculation

For target stock of 100:

Required quantity = 100 - 20 = 80

Remaining capacity = 100 - 20 = 80

The order exactly matches the remaining capacity
and is therefore accepted.

## Results

- Concrete execution scenarios: 6
- Test methods passed: 1/1
- Execution time: 0.001 seconds
- Result: All passed

## Evaluation

The initial concrete execution was used to explore
alternative replenishment paths by modifying target
stock, incoming stock and minimum order quantities.

The results confirmed replenishment decisions and
supplier and storage capacity restrictions.

This is manual concolic exploration of selected paths
rather than exhaustive automated exploration.

Execution evidence: inv09_concolic_results.txt