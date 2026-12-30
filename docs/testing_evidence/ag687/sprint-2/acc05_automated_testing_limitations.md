
# ACC-05 - Automated Testing Evaluation

Student ID: ag687

Sprint: 2

Function: redeem_points()

## 1. Testing Tools

Pynguin was used for automated random test generation
and mutation-based assertion generation.

The generated tests were executed using pytest,
and coverage.py was used to measure statement
and branch coverage.

## 2. Pynguin Configuration

| Setting | Random testing | Mutation testing |
|---|---|---|
| Algorithm | RANDOM | RANDOM |
| Seed | 0 | 0 |
| Maximum search time | 10 seconds | 10 seconds |
| Maximum test executions | 100 | 30 |
| Assertion generation | SIMPLE | MUTATION_ANALYSIS |
| Coverage metric | Branch | Branch |

The search budget was restricted following the excessive
memory usage experienced during ACC-04 testing.

## 3. Random Testing Results

| Metric | Result |
|---|---|
| Generated tests | 100 |
| Passed | 63 |
| Expected failures | 37 |
| Unexpected failures | 0 |
| Execution time | 8.89 seconds |
| Pynguin branch coverage | 11.27% |
| Coverage.py combined coverage | 20% |

Pynguin generated calls to redeem_points(), but the
low coverage indicates that many of the generated
inputs did not reach the deeper redemption logic.

The expected failures have been retained in the
generated test suite and execution evidence.

## 4. Mutation Testing Results

| Metric | Result |
|---|---|
| Mutants examined | 284 |
| Surviving mutants | 246 |
| Non-surviving mutants | 38 |
| Generated tests | 30 |
| Passed | 28 |
| Expected failures | 2 |
| Unexpected failures | 0 |
| Execution time | 0.16 seconds |
| Pynguin branch coverage | 11.27% |
| Coverage.py combined coverage | 20% |

Raw non-surviving mutant percentage:

(284 - 246) / 284 * 100 = 13.38%

This percentage is provisional as the individual
killed-mutant count has not been separately verified
against other possible mutant outcomes.

The result has not been adjusted for equivalent mutants.

## 5. Expected Failures

The random testing suite recorded 37 expected failures,
while the mutation-generated suite recorded two.

These are reported separately from passing tests.

Automated generation may produce invalid input types
and account states that do not satisfy the function's
preconditions.

However, the individual causes of all expected failures
were not independently investigated.

Therefore, they cannot all be attributed to invalid
input generation without further examination.

## 6. Comparison with Manually Designed Tests

The manually designed tests provided more targeted
inputs than the automatically generated tests.

Successful redemption requires several conditions
to be satisfied, including:

- An existing customer account.
- A sufficient loyalty points balance.
- Sufficient unexpired points.
- A valid basket value.
- Compliance with the redemption limits.
- Successful checkout confirmation.

These dependencies make it more difficult for random
test generation to reach successful redemption paths.

The manually designed tests explicitly established
these account states and exercised the relevant
validation conditions.

## 7. Limitations

Pynguin analysed the entire loyalty.py module,
including both ACC-04 and ACC-05.

The automated coverage and mutation results are
therefore module-level measurements rather than
isolated measurements of redeem_points().

The restricted search budget also limited the
opportunity for automated path exploration.

The mutation results relate to Pynguin's generated
suite rather than the complete manual regression suite.

## 8. Evaluation

Automated testing provided additional test inputs
and highlighted limitations in automatic test
generation for state-dependent functions.

The manually designed tests were more effective
at reaching the intended redemption behaviours.

Combining both approaches provided a broader
testing process than relying on either approach alone.

## 9. Supporting Evidence

- acc05_random_results.txt
- acc05_random_coverage.txt
- acc05_mutation_results.txt
- acc05_mutation_test_results.txt
- acc05_mutation_coverage.txt
