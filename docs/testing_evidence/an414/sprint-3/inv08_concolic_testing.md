# INV-08 - Concolic Testing

Author: Abhinajan (an414)
Tool: Python unittest

## Initial concrete execution

Recorded stock = 20
Physical count = 20
Reserved stock = 6
Maximum capacity = 100
Approval threshold = 5
Approved = False

Discrepancy = 20 - 20 = 0

Initial result: MATCHED

## Derived alternative paths

| Condition | Alternative input | Expected result |
|---|---|---|
| q = s | q = 19 | SHORTAGE |
| q <= s | q = 21 | SURPLUS |
| q >= 0 | q = -1 | Rejected |
| q >= reserved stock | q = 5 | Rejected |
| q <= maximum capacity | q = 101 | Rejected |
| Discrepancy within threshold | q = 14, approved=False | Rejected |
| Approval not granted | q = 14, approved=True | SHORTAGE |

## Results

- Concrete execution scenarios: 8
- Test methods passed: 1/1
- Execution time: 0.002 seconds
- Result: All passed

## Evaluation

The initial matching stock scenario was used to explore
alternative reconciliation paths.

Changes to physical counts and approval status verified
shortage detection, surplus detection, reservation
protection, capacity restrictions and approval handling.

This is manual concolic exploration of selected paths
rather than exhaustive automated exploration.

Execution evidence: inv08_concolic_results.txt