# INV-04 - Concolic Testing

Author: Abhinajan (an414)

Tool: Python unittest

## Initial concrete execution

The inventory contains two eligible batches of five units.
Total available stock is therefore ten units.

A trolley successfully reserves three units.

The observed quantity constraints are:

Q > 0 AND Q <= A

With A = 10, the initial input Q = 3 satisfies both conditions.

## Alternative path exploration

| Operation | Original input | Modified input | Expected result |
|---|---|---|---|---|
| Reservation | 3 | 0 | Reject non-positive quantity |
| Reservation | 3 | 11 | Reject insufficient stock |
| Reservation | 3 | 10 | Accept exact availability |
| Release | 2 from 5 | 0 | Reject non-positive quantity |
| Release | 2 from 5 | 6 | Reject excessive release |
| Batch allocation | 5 | 6 | Allocate across two batches |
| Expiry eligibility | Expiry date | Expiry date + 1 day | Exclude expired batch |

## Constraint calculations

### Reservation

Original constraint:

0 < Q <= 10

Negating the positive quantity condition gives Q <= 0.
The selected boundary input is Q = 0.

Negating the availability condition gives Q > 10.
The smallest invalid integer input is Q = 11.

### Release

The trolley initially reserves five units and releases two.

Remaining reservation = 5 - 2 = 3.

The valid release condition is:

0 < Q <= 5

Negating the upper limit gives Q > 5.
The selected alternative input is Q = 6.

### Allocation loop

The first batch contains five units.

Initial input Q = 5 requires a single batch allocation.

Negating the single-batch constraint gives Q > 5.
Selecting Q = 6 produces:

First allocation = 5
Second allocation = 6 - 5 = 1

This requires an additional allocation-loop iteration.

### Expiry condition

The eligibility constraint is E >= T.

Initially, T = E, so the first batch is eligible.

Advancing the current date by one day gives T > E.
The first batch is excluded and the reservation is allocated
from the second batch.

The date is controlled using unittest.mock.patch.

## Results and limitations

- Concolic test methods passed: 4/4.
- Execution time: 0.005 seconds.
- All tested alternative paths produced the expected outcomes.
- Evidence: `inv04_concolic_results.txt`.

Fresh inventory fixtures are used between independent scenarios
to avoid interference from previous reservations.

This is manual concolic path exploration. Concrete executions
are combined with manually derived constraint negations, rather
than an automated constraint solver.