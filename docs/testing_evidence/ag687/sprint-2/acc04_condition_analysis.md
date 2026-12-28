
# ACC-04 - Condition Testing

Author: Ahmed Gaffar (ag687)

Function: award_points()

Sprint allocation: Sprint 2

## Objective

To exercise the true and false outcomes of the
individual conditions within the loyalty points function.

## Compound Condition 1

not isinstance(transaction_id, str)
or not transaction_id.strip()

| Transaction ID | Invalid type | Empty string | Decision |
|---|---|---|---|
| 123 | True | Not evaluated | True |
| "" | False | True | True |
| "   " | False | True | True |
| "TXN-001" | False | False | False |

Python uses short-circuit evaluation. The second
condition is not evaluated when the first is true.

## Compound Condition 2

not isfinite(amount) or amount <= 0

| Amount | Not finite | Non-positive | Decision |
|---|---|---|---|
| Infinity | True | Not evaluated | True |
| NaN | True | Not evaluated | True |
| 0 | False | True | True |
| -1 | False | True | True |
| 25 | False | False | False |

## Additional Conditions

The wider targeted test suites also exercise:

- Customer account exists or does not exist
- Valid or invalid transaction dictionary
- Completed or incomplete transaction
- Matching or incorrect transaction owner
- New or previously awarded transaction ID
- Valid or invalid numeric amount type
- Valid or invalid membership tier
- Existing or missing points batch list
- Positive or zero calculated points

## Combined White-box Results

Statement, branch and condition tests executed: 32

Tests passed: 32

Tests failed: 0

Statements covered: 45 out of 45

Branches covered: 22 out of 22

Statement coverage: 100%

Branch coverage: 100%

## Evaluation

The compound conditions were analysed manually,
including the effects of short-circuit evaluation.

Coverage.py measured statement and branch coverage.
Individual condition coverage was assessed manually
rather than measured directly by Coverage.py.

The coverage results relate to the ACC-04 implementation
at the time of testing.
