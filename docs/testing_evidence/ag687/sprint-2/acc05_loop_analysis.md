
# ACC-05 - Loop Analysis

## Loyalty Points Redemption

Student ID: ag687

Sprint: 2

Function: redeem_points()

## 1. Objective

The objective of loop testing is to examine the behaviour of
iterative structures within the loyalty points redemption function.

I designed tests to examine zero, single and multiple iterations,
early loop termination, expiry filtering and the correct deduction
of loyalty points across multiple batches.

## 2. Identified Iterative Structures

| ID | Structure | Purpose |
|---|---|---|
| L1 | Expiry filtering loop | Identify unexpired points batches |
| L2 | Generator expression | Calculate available unexpired points |
| L3 | Points deduction loop | Deduct requested points from valid batches |
| L4 | List comprehension | Remove empty points batches |

The function also sorts valid batches by expiry date before
deducting points.

## 3. Loop 1 - Expiry Filtering

```python
valid_batches = []

for batch in batches:
    if batch["expiry_date"] > date.today():
        valid_batches.append(batch)
```

This loop examines each stored points batch and determines
whether its points remain eligible for redemption.

### Loop Testing Requirements

| Scenario | Iterations | Expected behaviour |
|---|---|---|
| Empty batch list | 0 | No available points |
| One expired batch | 1 | Exclude batch |
| One valid batch | 1 | Include batch |
| Two valid batches | 2 | Include both batches |
| Multiple batches | Multiple | Examine every batch |
| Mixed expiry batches | Multiple | Include only unexpired batches |

A batch expiring on the current date is considered expired
because the implementation requires its expiry date to be
strictly greater than the current date.

## 4. Loop 2 - Available Points Calculation

```python
available_points = sum(
    batch["points"] for batch in valid_batches
)
```

Although this structure does not use an explicit for statement
outside the expression, it performs iteration through a
generator expression.

The available points are calculated by summing the points
contained in all valid batches.

| Valid batch balances | Expected available points |
|---|---|
| Empty list | 0 |
| 500 | 500 |
| 200, 300 | 500 |
| 100, 200, 300 | 600 |

The result determines whether the customer has sufficient
unexpired points to complete the requested redemption.

## 5. Loop 3 - Points Deduction

```python
remaining_points = requested_points

for batch in valid_batches:

    if remaining_points == 0:
        break

    deducted = min(
        batch["points"], remaining_points
    )

    batch["points"] -= deducted
    remaining_points -= deducted
```

The deduction loop processes valid batches in ascending
expiry date order.

During each deduction, the number of points removed is
the smaller of the current batch balance and the remaining
requested points.

### Loop Execution Diagram

```mermaid
flowchart TD
    A[Initialise remaining points] --> B{Another valid batch?}
    B -->|No| G[Update customer balance]
    B -->|Yes| C{Remaining points equal zero?}
    C -->|Yes| G
    C -->|No| D[Calculate minimum of batch and remaining points]
    D --> E[Deduct points from batch]
    E --> F[Reduce remaining points]
    F --> B
    G --> H[Remove empty batches]
    H --> I[Return successful redemption]
```

### Plain-Text Execution Tree

```text
Start deduction
 |
 Initialise remaining points
 |
 Another valid batch available?
 |
 |-- No
 |     Exit loop
 |
 |-- Yes
       |
       Remaining points equal zero?
       |
       |-- Yes
       |     Break loop
       |
       |-- No
             Calculate deductible points
             Update batch balance
             Reduce remaining points
             Return to loop condition

After loop:
 Update customer points balance
 Remove empty batches
 Return successful redemption
```

### Loop Testing Scenarios

| Scenario | Expected behaviour |
|---|---|
| One sufficient batch | Deduct requested points from one batch |
| Two required batches | Deduct points across both batches |
| Multiple required batches | Continue until redemption is satisfied |
| Early termination | Stop before deducting unnecessary points |
| All batches consumed | Remove all exhausted batches |
| Reverse expiry order | Consume earliest expiry batch first |

Under normal valid account conditions, zero iterations of
the deduction loop cannot occur after successful validation.

This is because the requested points must be positive and
sufficient unexpired points must exist before the deduction
loop is reached.

## 6. Loop 4 - Batch Cleanup

```python
customer["point_batches"] = [
    batch for batch in batches
    if batch["points"] > 0
]
```

The list comprehension iterates through the stored batches
and retains those containing a positive points balance.

| Batch balances after deduction | Expected retained balances |
|---|---|
| 300 | 300 |
| 0, 300 | 300 |
| 0, 0 | Empty list |
| 100, 0, 200 | 100, 200 |

Expired batches containing positive points remain stored
under the current implementation. However, the expiry
filter prevents these points from being redeemed.

## 7. Executed Loop Tests

| Test method | Purpose |
|---|---|
| test_zero_batches | Examine empty batch filtering |
| test_one_expired_batch | Examine exclusion of expired points |
| test_one_valid_batch | Examine single-batch deduction |
| test_two_valid_batches | Examine two-batch processing |
| test_multiple_batches | Examine multiple iterations |
| test_mixed_expiry_batches | Examine expired and valid batches |
| test_loop_early_break | Examine early termination |
| test_all_batches_consumed | Examine exhausted batch removal |
| test_batches_in_reverse_expiry_order | Verify earliest expiry priority |

## 8. Loop Invariants

For valid stored points batches, the following properties
should remain true during successful redemption:

- Remaining requested points must not become negative.
- Individual batch balances must not become negative.
- Expired points must not be deducted.
- Total points deducted must equal the requested points.
- The earliest expiring valid points must be consumed first.
- Unnecessary deductions must not occur after the requested
  points have been fully redeemed.

The tests examine these properties through representative
inputs and assertions on the resulting customer records.

## 9. Execution Results

Test file:

ag687/test/whitebox/loop_testing/test_acc05.py


| Metric | Result |
|---|---|
| Tests executed | 9 |
| Tests passed | 9 |
| Failures | 0 |
| Errors | 0 |
| Pass rate | 100% |
| Initial execution time | 1.271 seconds |
| Combined module coverage | 48% |

The coverage measurement relates to the entire loyalty.py
module, including the ACC-04 implementation.

It is not an isolated measurement of loop coverage.

## 10. Evaluation

All nine dedicated loop tests passed successfully.

The results provide evidence that the redemption function
correctly processes representative combinations of points
batches, excludes expired points, prioritises the earliest
expiry date and terminates deductions appropriately.

The function does not define a fixed maximum number of
stored points batches. Therefore, maximum-minus-one,
maximum and maximum-plus-one iteration tests were not
applicable to a specified upper boundary.

Instead, zero, one, two and multiple iterations were
examined where feasible.

A limitation is that the tests do not exhaust every possible
batch combination or establish performance under extremely
large batch collections.

The results demonstrate correct behaviour for the selected
loop scenarios rather than exhaustive loop verification.

