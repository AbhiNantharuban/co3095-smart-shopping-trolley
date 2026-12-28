
# ACC-06 - Final Regression Summary

## Membership Tier Updates

Student ID: ag687

Sprint: 2

## 1. Implementation Summary

ACC-06 introduces automatic membership tier updates based
on recorded spending and completed purchases.

The implementation supports Bronze, Silver, Gold and
Platinum membership levels.

Both spending and purchase requirements must be satisfied
before a membership upgrade occurs.

Existing higher membership levels are retained to prevent
downgrades.

Membership is reviewed automatically following successful
loyalty points calculations.

The upgraded earning rate applies to subsequent purchases.

## 2. Manual Testing Results

| Testing technique | Executed | Passed |
|---|---:|---:|
| Equivalence partitioning | 24 | 24 |
| Boundary value analysis | 33 | 33 |
| Category partitioning | 71 | 71 |
| Statement testing | 13 | 13 |
| Branch testing | 23 | 23 |
| Condition testing | 24 | 24 |
| Loop testing | 14 | 14 |
| Symbolic execution | 23 | 23 |
| Concolic testing | 24 | 24 |
| Total | 249 | 249 |

All 71 generated TSL test frames were implemented
and executed successfully.

## 3. ACC-06 Regression Results

| Metric | Result |
|---|---:|
| Tests executed | 249 |
| Tests passed | 249 |
| Failures | 0 |
| Errors | 0 |
| Pass rate | 100% |
| Execution time | 23.479 seconds |
| Combined module coverage | 54% |

The coverage percentage includes the entire loyalty.py
module rather than only the ACC-06 function.

No missing statements or branch destinations were reported
within the membership update function.

## 4. Combined Sprint 2 Regression

The combined regression suite includes ACC-04, ACC-05
and ACC-06.

| User story | Tests executed | Tests passed |
|---|---:|---:|
| ACC-04 - Loyalty Points Calculation | 116 | 116 |
| ACC-05 - Loyalty Points Redemption | 145 | 145 |
| ACC-06 - Membership Tier Updates | 249 | 249 |
| Total | 510 | 510 |

| Metric | Result |
|---|---:|
| Tests executed | 510 |
| Tests passed | 510 |
| Failures | 0 |
| Errors | 0 |
| Pass rate | 100% |
| Execution time | 46.343 seconds |
| Executable statements | 125 |
| Missing statements | 0 |
| Branch outcomes | 74 |
| Partial branches | 0 |
| Combined coverage | 100% |

The combined results demonstrate that all selected
regression tests passed and all measured statements
and branch destinations were covered.

This does not establish that the implementation is
free from every possible defect.

## 5. Automated Testing Results

| Testing technique | Passed | Expected failures | Total |
|---|---:|---:|---:|
| Random testing | 63 | 37 | 100 |
| Mutation-generated testing | 29 | 1 | 30 |
| Total | 92 | 38 | 130 |

The automated results are reported separately from
the manual regression suite.

The automated test pass rate was 70.77%.

Across the ACC-06 manual and automated suites,
341 of 379 tests passed, giving a pass rate of 89.97%.

Expected failures have not been counted as passes.

Further evaluation is provided in
acc06_automated_testing_limitations.md.

## 6. Functional Verification

| Requirement examined | Result |
|---|---|
| Bronze membership eligibility | Passed |
| Silver membership eligibility | Passed |
| Gold membership eligibility | Passed |
| Platinum membership eligibility | Passed |
| Spending threshold validation | Passed |
| Purchase threshold validation | Passed |
| Highest qualifying tier selection | Passed |
| Automatic membership upgrades | Passed |
| Membership downgrade prevention | Passed |
| Updated loyalty earning rates | Passed |
| Duplicate transaction protection | Passed |
| Incomplete transaction protection | Passed |
| Invalid membership review data | Passed |
| Invalid stored data during points award | Defect identified |

## 7. Integration Testing

The repeated purchase test examined 21 completed
transactions worth 50 each.

The customer progressed from Bronze to Silver,
Gold and finally Platinum.

The final customer details were:

| Customer detail | Result |
|---|---|
| Membership | Platinum |
| Total spending | 1050 |
| Completed purchases | 21 |
| Loyalty points | 2450 |

The test confirmed that the purchase triggering
an upgrade used the existing earning rate and
subsequent purchases used the new rate.

This verifies interaction between award_points()
and update_membership_tier().

Full integration with the wider checkout system
was not independently verified by this test.

## 8. Identified Implementation Limitation

An additional investigation was carried out using
a customer record containing an invalid negative
purchase count.

The initial recorded spending was 250 and the
purchase count was -2.

A completed transaction worth 50 was processed.

The observed results were:

| Detail | Result |
|---|---|
| Points award result | (True, 50) |
| Membership review | Invalid purchase count |
| Membership | Bronze |
| Recorded spending | 300 |
| Purchase count | -1 |
| Loyalty points | 50 |

The investigation identified that award_points()
does not check the result returned by
update_membership_tier().

As a result, inconsistent stored customer data can
cause membership validation to fail after the loyalty
transaction has already updated the customer record.

A future improvement would be to validate the
stored customer information before modifying
loyalty balances and transaction records.

This limitation remains unresolved and should be
considered during further integration testing.

The investigation also demonstrates that 100%
structural coverage does not guarantee that every
possible application defect has been identified.

## 9. Evaluation

The manual regression suite achieved a 100%
test pass rate and 100% combined structural
coverage across the three Sprint 2 loyalty stories.

The testing techniques examined valid and invalid
inputs, exact membership thresholds, compound
conditions, loop behaviour and representative
symbolic and concolic paths.

Automated testing achieved lower coverage and
identified limitations in generating suitable
customer account states.

The results provide evidence that the intended
membership functionality works for the tested
scenarios.

Further defensive validation and wider system
integration testing remain areas for improvement.

## 10. Supporting Evidence

- acc06_regression_results.txt
- acc06_regression_coverage.txt
- sprint2_regression_results.txt
- sprint2_regression_coverage.txt
- acc06_symbolic_execution.md
- acc06_concolic_testing.md
- acc06_condition_analysis.md
- acc06_loop_analysis.md
- acc06_automated_testing_limitations.md
