# INV-07 - Concolic Testing

Author: Abhinajan (an414)
Tool: Python unittest

## Initial concrete execution

Physical stock = 20
Reserved stock = 6
Write-off quantity = 5

Maximum permitted write-off = 20 - 6 = 14

Initial result: Accepted

## Derived alternative paths

| Condition | Alternative input | Expected result |
|---|---|---|
| q > 0 | q = 0 | Rejected |
| q <= physical stock | q = 21 | Rejected |
| q <= unreserved stock | q = 15 | Rejected |

Each alternative input negates a constraint from the
initial successful execution.

## Results

- Test methods passed: 1/1
- Result: All passed

## Evaluation

Manual concolic testing explored alternative write-off
quantities to verify that invalid requests were rejected.

The results confirmed the positive quantity, physical
stock and reserved stock restrictions.

This is manual concolic exploration of selected paths
rather than exhaustive automated exploration.

Execution evidence: inv07_concolic_results.txt