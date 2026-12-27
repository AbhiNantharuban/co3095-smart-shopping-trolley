
# ACC-02 - Condition Testing

Author: Ahmed Gaffar (ag687)

Function: login_customer()

Tool: Python unittest

Sprint allocation: Sprint 1


## Compound condition

The login function checks whether either credential
is missing:

    if not email or not password:

| Email | Password | Not email | Not password | Decision |
|---|---|---|---|---|
| Empty | Empty | True | Not evaluated | True |
| Empty | Provided | True | Not evaluated | True |
| Provided | Empty | False | True | True |
| Provided | Provided | False | False | False |

Python uses short-circuit evaluation. If the email
is empty, the password condition is not evaluated.

## Remaining conditions

| Condition | True outcome | False outcome |
|---|---|---|
| Email not registered | Unknown email | Registered email |
| Account locked | Locked account | Unlocked account |
| Password hash does not match | Incorrect password | Correct password |
| Failed attempts >= 3 | Third failure | First or second failure |

## Results

Tests executed: 10

Tests passed: 10

Tests failed: 0

## Evaluation

Both true and false outcomes of each individual
condition were exercised through the selected tests.

Condition coverage was assessed manually using
the condition combinations and test inputs.

Coverage.py was used to measure statement and
branch coverage, rather than individual condition
coverage.

Execution evidence: acc02_condition_results.txt
