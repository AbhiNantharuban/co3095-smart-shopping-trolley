
# ACC-03 - Loop Testing

Author: Ahmed Gaffar (ag687)

Function: update_customer()

## Loops identified

The password validation uses four generator
expressions inside any():

- Uppercase character check
- Lowercase character check
- Numeric character check
- Special character check

Each expression iterates through the password
until a matching character is found or the
password has been fully examined.

## Test inputs

| Character check | First position | Second position | Last position | No match |
|---|---|---|---|---|
| Uppercase | Abcdef1! | aBcdef1! | abcdef1!A | abcdef1! |
| Lowercase | aBCDEF1! | AbCDEF1! | ABCDEF1!a | ABCDEF1! |
| Number | 1Abcdef! | A1bcdef! | Abcdef!1 | Abcdefg! |
| Special | !Abcdef1 | A!bcdef1 | Abcdef1! | Abcdef12 |

## Iteration analysis

| Scenario | Expected behaviour |
|---|---|
| Empty password | All character loops bypassed |
| Match at first character | One iteration |
| Match at second character | Two iterations |
| Match at last character | Full password examined |
| No matching character | Full password examined and rejected |

An empty password is rejected by the minimum
length check before reaching the generator
expressions.

There is no maximum password length defined in
the implementation, so no artificial maximum
iteration boundary was introduced.

## Results

Tests executed: 17
Tests passed: 17
Tests failed: 0

## Evaluation

The tests exercise early termination and full
traversal of the password character checks.

Iteration behaviour was inferred from the input
positions and the implementation of any().
Iteration counts were not independently instrumented.

Execution evidence: acc03_loop_results.txt
