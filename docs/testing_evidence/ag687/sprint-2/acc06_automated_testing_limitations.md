
# ACC-06 - Automated Testing Evaluation

## Membership Tier Updates

Student ID: ag687

Sprint: 2

Function: update_membership_tier()

## 1. Objective

The purpose of automated testing was to generate additional
test cases and examine the effectiveness of random testing
and mutation-based testing.

Pynguin was used to generate the tests, pytest was used
to execute them and coverage.py was used to measure
statement and branch coverage.

The automated results were then compared with the
manually designed test suites.

## 2. Pynguin Configuration

| Setting | Random testing | Mutation testing |
|---|---|---|
| Algorithm | RANDOM | RANDOM |
| Seed | 0 | 0 |
| Maximum search time | 10 seconds | 10 seconds |
| Maximum test executions | 100 | 30 |
| Assertion generation | SIMPLE | MUTATION_ANALYSIS |
| Coverage metric | Branch | Branch |

The same restricted search budget used during ACC-05
was retained for ACC-06.

This was due to the excessive memory consumption
experienced during earlier automated test generation.

The search time setting limits the search phase but
does not necessarily limit the complete generation
and mutation analysis process.

## 3. Random Testing Results

| Metric | Result |
|---|---|
| Generated tests | 100 |
| Tests passed | 63 |
| Expected failures | 37 |
| Unexpected failures | 0 |
| Pass rate | 63% |
| Execution time | 15.52 seconds |
| Generated file size | 309 KB |
| Pynguin internal branch coverage | 9.68% |
| Coverage.py combined coverage | 18% |
| Missing statements | 96 |
| Partial branches | 3 |

The generated test file contained 303 lines referencing
update_membership_tier().

This represents the number of matching lines in the
generated source file rather than the number of unique
tests or successful function executions.

Despite generating numerous calls to the membership
update function, the automated tests did not reach
most of its membership eligibility logic.

Timeout warnings were also recorded during the
test generation process.

## 4. Mutation Testing Results

Mutation-based assertion generation was carried out
using Pynguin.

| Metric | Result |
|---|---|
| Generated tests | 30 |
| Tests passed | 29 |
| Expected failures | 1 |
| Unexpected failures | 0 |
| Generated test pass rate | 96.67% |
| Execution time | 0.15 seconds |
| Generated file size | 21 KB |
| Pynguin internal branch coverage | 8.60% |
| Coverage.py combined coverage | 16% |
| Missing statements | 99 |
| Partial branches | 2 |

The generated test file contained 17 lines referencing
update_membership_tier().

The generated test pass rate measures how many tests
passed during pytest execution.

It is not the mutation score.

## 5. Mutation Analysis Statistics

| Mutant outcome | Number |
|---|---:|
| Generated mutants | 390 |
| Surviving mutants | 314 |
| Killed-mutant log entries | 72 |
| Remaining unclassified outcomes | 4 |

The generation log contained 72 entries identifying
mutants killed by tests.

Assuming these entries represent distinct mutants,
the provisional mutation score is calculated as:

Mutation score = (Killed mutants / Generated mutants) * 100

Mutation score = (72 / 390) * 100

Mutation score = 18.46%

The provisional outcome distribution is:

| Outcome | Percentage |
|---|---:|
| Killed | 18.46% |
| Surviving | 80.51% |
| Unclassified | 1.03% |

The four remaining outcomes were not independently
classified.

They have therefore not been included in the
killed-mutant count.

The uniqueness of the killed-mutant entries has not
been independently verified, and the calculation
has not been adjusted for equivalent mutants.

The reported mutation score should therefore be
treated as provisional.

## 6. Expected Failures

The random test suite recorded 37 expected failures,
while the mutation-generated suite recorded one.

These outcomes were retained in the original test
execution evidence and reported separately from
passing tests.

| Outcome | Random | Mutation | Combined |
|---|---:|---:|---:|
| Passed | 63 | 29 | 92 |
| Expected failures | 37 | 1 | 38 |
| Unexpected failures | 0 | 0 | 0 |
| Total | 100 | 30 | 130 |

Combined automated test pass rate:

(92 / 130) * 100 = 70.77%

Expected failures have not been counted as passing
tests when calculating this percentage.

The individual causes of all expected failures were
not investigated in detail.

Consequently, it cannot be assumed that every
expected failure was caused by invalid input
generation rather than an implementation limitation.

## 7. Comparison with Manual Testing

| Testing technique | Tests passed | Combined module coverage |
|---|---:|---:|
| Random testing | 63 | 18% |
| Mutation-generated testing | 29 | 16% |
| Equivalence partitioning | 24 | 32% |
| Boundary value analysis | 33 | 47% |
| Category partitioning | 71 | 32% |
| Combined black-box testing | 128 | 51% |
| Statement testing | 13 | 52% |
| Branch testing | 23 | 53% |
| Condition testing | 24 | 29% |
| Loop testing | 14 | 48% |
| Symbolic execution | 23 | 32% |
| Concolic testing | 24 | 32% |

The manually designed tests were more effective
at reaching the membership eligibility logic.

The coverage percentages relate to the complete
loyalty.py module rather than individual functions.

The combined black-box testing result includes the
equivalence partitioning, boundary value analysis
and category partitioning suites.

It should not be counted as an additional 128 tests.

## 8. Reasons for Low Automated Coverage

The loyalty functions depend on an existing customer
account and correctly structured customer records.

To successfully examine membership updates, the
following conditions must be satisfied:

- The customer account must exist.
- The existing membership tier must be valid.
- Recorded spending must have a valid numeric type.
- Recorded spending must be finite and non-negative.
- Purchase count must be a non-negative integer.
- Spending and purchase thresholds must be satisfied
  to reach the relevant membership upgrade.

Randomly generated inputs may fail these conditions
before reaching the membership eligibility loop.

The manually designed tests explicitly create valid
customer records and establish the required account
states before calling the function.

This makes it easier to examine successful upgrades,
threshold boundaries and downgrade prevention.

The restricted search budget may also have reduced
the opportunity for automated test generation to
discover suitable inputs.

## 9. Limitations of Mutation Testing

The high number of surviving mutants suggests that
the generated tests were unable to detect many of
the changes introduced during mutation analysis.

Possible reasons include:

- Limited execution of the membership update logic.
- Insufficient valid customer account states.
- Limited exploration of membership thresholds.
- Restrictions on the automated search budget.
- Mutants that may be equivalent to the original code.

Equivalent mutants were not independently identified.

The mutation analysis was performed using the
automatically generated test suite rather than the
complete manually designed regression suite.

Therefore, the provisional mutation score should
not be interpreted as the mutation effectiveness
of all ACC-06 tests.

Similarly, high statement and branch coverage from
manual testing does not guarantee a high mutation
score.

## 10. Possible Improvements

Automated testing could be improved by investigating
the following approaches:

- Increasing the search budget where sufficient
  computing resources are available.
- Providing valid customer account states to support
  deeper automated path exploration.
- Investigating the causes of individual expected
  failures.
- Examining surviving mutants to identify weaknesses
  in existing test assertions.
- Performing mutation analysis against the complete
  manually designed regression suite.
- Investigating equivalent and unclassified mutants
  before calculating a final mutation score.

These are potential improvements rather than
additional activities completed during this test run.

## 11. Evaluation

Automated testing provided additional inputs and
highlighted limitations in automatically testing
functions that depend on existing application state.

Random testing achieved 18% combined module coverage,
while mutation-generated testing achieved 16%.

The manually designed black-box suite achieved
51% combined module coverage.

The manual tests were particularly useful for
examining exact membership thresholds, invalid
customer records and successful membership upgrades.

Although automated testing produced lower coverage,
it provided useful evidence for evaluating the
limitations of random test generation and
mutation-based assertions.

Using both automated and manually designed tests
provided a broader testing process.

The results also demonstrate why test pass rates,
structural coverage and mutation scores should be
evaluated as separate software quality measurements.

## 12. Supporting Evidence

Random testing:

- acc06_random_generation.txt
- acc06_random_results.txt
- acc06_random_coverage.txt

Mutation testing:

- acc06_mutation_results.txt
- acc06_mutation_test_results.txt
- acc06_mutation_coverage.txt

Manual testing:

- acc06_blackbox_results.txt
- acc06_blackbox_coverage.txt
- acc06_statement_results.txt
- acc06_statement_coverage.txt
- acc06_branch_results.txt
- acc06_branch_coverage.txt
- acc06_condition_results.txt
- acc06_condition_coverage.txt
- acc06_loop_results.txt
- acc06_loop_coverage.txt
- acc06_symbolic_results.txt
- acc06_symbolic_coverage.txt
- acc06_concolic_results.txt
- acc06_concolic_coverage.txt
