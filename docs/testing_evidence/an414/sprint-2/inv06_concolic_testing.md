# INV-06 - Concolic Testing

Author: Abhinajan (an414)
Tool: Python unittest

## Initial concrete execution

Available stock = 10
Critical threshold = 10
Reorder threshold = 25
Incoming stock = 20
Expected demand = 0

Initial forecast = 10 + 20 - 0 = 30

Initial classification: SUFFICIENT

## Derived alternative paths

| Condition | Alternative input | Expected result |
|---|---|---|
| Forecast >= 25 | 10 + 14 - 0 = 24 | BELOW_REORDER_THRESHOLD |
| Forecast > 10 | 10 + 0 - 0 = 10 | CRITICALLY_LOW |
| Forecast > 0 | 10 + 0 - 10 = 0 | OUT_OF_STOCK |
| Forecast >= 0 | 10 + 0 - 11 = -1 | OUT_OF_STOCK |
| Reorder threshold >= 1 | Reorder = 0 | Rejected |
| Critical < reorder | Critical = 20, reorder = 20 | Rejected |
| Valid batch allocation | Damaged = 11, quantity = 10 | Rejected |
| Consistent inventory | Recorded stock = 9, batch = 10 | Rejected |
| Active product | Active = False | INACTIVE |

## Results

- Test methods passed: 4/4
- Execution time: 0.003 seconds
- Result: All passed

## Evaluation

The initial concrete execution was used to derive
alternative inputs by manually negating path conditions.

The tests confirmed the expected classification and
inventory validation behaviour.

This is manual concolic exploration of selected paths
rather than exhaustive automated exploration.

Execution evidence: inv06_concolic_results.txt