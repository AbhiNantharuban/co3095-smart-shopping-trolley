# INV-05 - Concolic Testing

Author: Abhinajan (an414)

Tool: Python unittest

## Initial concrete execution

A perishable batch contains ten units and expires in seven days.

The initial expiry warning threshold is three days.

d = 7
w = 3

The concrete execution satisfies:

d >= 0 AND d > w

The batch is classified as VALID.

## Alternative expiry path exploration

| Execution | Constraint | Concrete input | Expected status |
|---|---|---|---|
| Initial | d >= 0 AND d > w | d = 7 | VALID |
| Alternative 1 | d >= 0 AND d <= w | d = 3 | APPROACHING_EXPIRY |
| Alternative 2 | d < 0 | d = -1 | EXPIRED |

Negating d > w while preserving d >= 0 gives:

0 <= d <= 3

The selected boundary value is d = 3.

Negating d >= 0 gives d < 0, so the nearest integer
boundary is d = -1.

The alternative analysis date is calculated using:

Analysis date = expiry date - timedelta(days=d)

## Availability constraint exploration

Initial concrete inventory:

Q = 10
M = 2
R = 3

Available stock:

A = max(0, 10 - 2 - 3) = 5

The initial path satisfies:

Q - M - R > 0

The batch is therefore eligible for stock rotation.

Negating the availability condition gives:

10 - 2 - R <= 0

R >= 8

The test reserves five additional units, increasing the
reserved total from three to eight.

A = max(0, 10 - 2 - 8) = 0

The fully allocated batch is excluded from rotation.

## Results

| Scenario | Expected | Actual |
|---|---|---|
| Seven days remaining | VALID | VALID |
| Three days remaining | APPROACHING_EXPIRY | APPROACHING_EXPIRY |
| One day expired | EXPIRED | EXPIRED |
| Five available units | Eligible for rotation | Eligible |
| Zero available units | Excluded from rotation | Excluded |

- Concolic test methods passed: 2/2.
- Execution time: 0.001 seconds.
- Evidence: `inv05_concolic_results.txt`.

## Limitations

The tests combine concrete execution with manually derived
alternative path constraints. No automated constraint solver
is used.

Damaged stock is established through a controlled internal
fixture. This suite explores selected expiry and availability
paths rather than every possible function path.