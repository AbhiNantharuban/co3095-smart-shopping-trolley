# INV-05 - Symbolic Execution

Author: Abhinajan (an414)

## Functions analysed

- `_classify_batch()`
- `get_expiry_statuses()`
- `get_batch_expiry()`
- `_batch_quantities()`
- `get_rotation_batches()`
- `_affected_reservations()`
- `get_affected_reservations()`
- `get_expiry_report()`

## Symbolic variables

- d = expiry date minus analysis date, in days
- w = expiry warning threshold
- Q = batch quantity
- M = damaged quantity
- R = reserved quantity
- U = usable quantity
- A = available quantity

## Expiry classification tree

```mermaid
flowchart TD
    A[Start classification] --> B{Expiry date exists?}
    B -- No --> C{Expiry required or perishable?}
    C -- Yes --> D[MISSING_EXPIRY]
    C -- No --> E[NON_PERISHABLE]
    B -- Yes --> F{Valid date type?}
    F -- No --> G[Reject]
    F -- Yes --> H{d less than zero?}
    H -- Yes --> I[EXPIRED]
    H -- No --> J{d less than or equal to w?}
    J -- Yes --> K[APPROACHING_EXPIRY]
    J -- No --> L[VALID]
```

## Stock quantity tree

```mermaid
flowchart TD
    A[Start quantity calculation] --> B{Inactive, expired or missing required expiry?}
    B -- Yes --> C[U = 0, A = 0]
    B -- No --> D[U = max of zero and Q minus M]
    D --> E[A = max of zero and U minus R]
    E --> F{Available quantity positive?}
    F -- Yes --> G[Eligible for rotation]
    F -- No --> H[Exclude from rotation]
```

## Expiry path conditions

With warning threshold w = 3:

| Path | Constraint | Input d | Expected status |
|---|---|---|---|
| P1 | d < 0 | -1 | EXPIRED |
| P2 | 0 <= d <= w | 0 | APPROACHING_EXPIRY |
| P3 | d > w | 4 | VALID |

## Usable and available stock calculations

For an active product with an eligible expiry status:

U = max(0, Q - M)
A = max(0, U - R)

The test fixture contains ten units.

| Active | Status | M | R | U | A |
|---|---|---|---|---|---|
| False | VALID | 2 | 3 | 0 | 0 |
| True | EXPIRED | 2 | 3 | 0 | 0 |
| True | VALID | 2 | 3 | 8 | 5 |
| True | VALID | 2 | 8 | 8 | 0 |
| True | VALID | 10 | 0 | 0 | 0 |

Example:

U = max(0, 10 - 2) = 8
A = max(0, 8 - 3) = 5

## Reservation path conditions

A reservation of three units is created.

| Condition | Expected result |
|---|---|
| Allocation reference absent from status map | No affected reservation |
| Expiry date equals analysis date | No affected reservation |
| Expiry date is before analysis date | Three reserved units affected |

The implementation also identifies reservations associated
with batches missing a required expiry date.

## Additional symbolic paths

| Test | Input or condition | Expected result |
|---|---|---|
| SE04 | Warning period = -1 | Reject |
| SE04 | Analysis date = invalid string | Reject |
| SE04 | Invalid or unknown batch identifier | Reject |
| SE04 | Valid identifier, warning period = 0 | Return matching batch information |
| SE05 | Missing required expiry date | MISSING_EXPIRY |
| SE05 | Non-perishable batch without expiry | NON_PERISHABLE |
| SE05 | Invalid expiry data type | Reject |
| SE06 | Active product, ten eligible units | Ten available units, no warnings |
| SE06 | Inactive product | Zero usable units, ten unusable units |

## FEFO rotation

Only batches with available stock greater than zero are
eligible for rotation.

Eligible batches are sorted by earliest expiry date, reception
timestamp and delivery reference. Batches without expiry dates
are positioned after those with expiry dates.

The symbolic test verifies inclusion of an available batch
and exclusion when the product becomes inactive.

## Results and limitations

- Symbolic test methods passed: 6/6.
- Execution time: 0.002 seconds.
- Evidence: `inv05_symbolic_results.txt`.

The analysis uses manual symbolic path derivation.
Controlled fixtures are used for stored expiry values and
batch quantities. The tested paths are not exhaustive, and
the detailed ordering of multiple eligible batches is not
independently verified by this symbolic suite.