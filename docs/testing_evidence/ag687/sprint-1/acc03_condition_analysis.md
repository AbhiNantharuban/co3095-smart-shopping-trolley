
# ACC-03 - Condition Testing

Author: Ahmed Gaffar (ag687)

Function: update_customer()

## Compound condition 1

new_email != email and new_email in self.customers

A = new email differs from current email
B = new email exists in customer dictionary

| Input | A | B | Decision |
|---|---|---|---|
| Same email | False | Not evaluated | False |
| New unique email | True | False | False |
| Existing alternative email | True | True | True |

Python short-circuits the second condition when
the email has not changed.

## Compound condition 2

new_password is not None or confirm_password is not None

A = new password provided
B = confirmation provided

| Input | A | B | Decision |
|---|---|---|---|
| Neither provided | False | False | False |
| Password only | True | Not evaluated | True |
| Confirmation only | False | True | True |
| Both provided | True | Not evaluated | True |

## Compound condition 3

new_password is None or confirm_password is None

| Input | Password missing | Confirmation missing | Decision |
|---|---|---|---|
| Password only | False | True | True |
| Confirmation only | True | Not evaluated | True |
| Both provided | False | False | False |

When neither field is provided, this condition
is bypassed by the outer condition.

## Results

Tests executed: 8
Tests passed: 8
Tests failed: 0

## Evaluation

The compound conditions were tested using
different email and password field combinations.

Both true and false outcomes of the evaluated
individual conditions were exercised.

The remaining simple conditions were addressed
through statement and branch testing.

Condition coverage was assessed manually.
Coverage.py measures statement and branch coverage
rather than individual Boolean condition coverage.

Execution evidence: acc03_condition_results.txt
