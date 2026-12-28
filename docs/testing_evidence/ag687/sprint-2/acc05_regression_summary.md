
# ACC-05 - Final Regression Summary

Student ID: ag687

Sprint: 2

User Story: ACC-05 - Loyalty Points Redemption

GitHub Issue: #34

## ACC-05 Individual Regression

- Tests executed: 145
- Tests passed: 145
- Failures: 0
- Errors: 0
- Pass rate: 100%
- Execution time: 17.951 seconds
- Combined module coverage: 61%

## Combined ACC-04 and ACC-05 Regression

- Tests executed: 261
- Tests passed: 261
- Failures: 0
- Errors: 0
- Pass rate: 100%
- Execution time: 27.998 seconds
- Total statements: 97
- Missing statements: 0
- Total branch outcomes: 56
- Partial branches: 0
- Combined statement and branch coverage: 100%

## Evaluation

The combined regression testing demonstrated that the
existing ACC-04 tests continued to pass following the
implementation of ACC-05.

The combined tests achieved full measured statement
and branch coverage of the loyalty.py module.

The individual ACC-05 coverage was lower because
loyalty.py also contains the ACC-04 implementation.

The regression results relate to the manually designed
test suites. Automated testing results and expected
failures are documented separately.

Full structural coverage does not guarantee the absence
of defects or exhaustive coverage of all possible inputs.

## Integration Limitations

The redemption function currently receives checkout
confirmation as a Boolean parameter.

Direct integration with the checkout transaction system
has not been verified through end-to-end testing.

The function does not currently maintain transaction-level
redemption identifiers to prevent repeated redemption
against the same transaction.

Expired points remain in the stored gross balance but
are excluded when calculating redeemable points.

## Supporting Evidence

- acc05_regression_results.txt
- acc05_regression_coverage.txt
- acc04_acc05_regression_results.txt
- acc04_acc05_regression_coverage.txt
