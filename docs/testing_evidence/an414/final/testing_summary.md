# Final Inventory Testing Summary

Author: Abhinajan (an414)

Scope: INV-01 to INV-09

Tools: Python unittest, coverage.py and controlled mutation testing.

## Black-box testing

| Technique | Tests | Passed | Failed | Coverage |
|---|---:|---:|---:|---:|
| Equivalence partitioning | 103 | 103 | 0 | 97% |
| Boundary value analysis | 67 | 67 | 0 | 83% |
| Category partitioning | 32 | 32 | 0 | 83% |
| Random testing | 18 | 18 | 0 | 81% |
| Total | 220 | 220 | 0 | 86% average |

## White-box testing

| Technique | Tests | Passed | Failed | Coverage |
|---|---:|---:|---:|---:|
| Statement testing | 37 | 37 | 0 | 98% |
| Branch testing | 58 | 58 | 0 | 94% |
| Condition testing | 45 | 45 | 0 | 90% |
| Loop testing | 23 | 23 | 0 | 73% |
| Symbolic execution | 33 | 33 | 0 | 94% |
| Concolic testing | 25 | 25 | 0 | 87% |
| Mutation testing | 27 | 27 | 0 | Reported separately |

## Mutation testing

| User story | Selected mutants | Killed |
|---|---:|---:|
| INV-01 | 8 | 8 |
| INV-02 | 10 | 10 |
| INV-03 | 10 | 10 |
| INV-04 | 10 | 10 |
| INV-05 | 10 | 10 |
| INV-06 | 10 | 10 |
| INV-07 | 8 | 8 |
| INV-08 | 8 | 8 |
| INV-09 | 8 | 8 |
| Total | 82 | 82 |

Mutation score = (82 / 82) * 100 = 100%

Failures and errors produced by deliberately mutated
implementations demonstrate that the tests detected
introduced defects.

The original implementations passed their baseline tests.
The mutation score applies to the selected controlled
mutants rather than every possible mutation.

## Overall results

- Total test methods: 468
- Tests passed: 468
- Tests failed: 0
- Statement coverage: 637/637 statements executed
- Branch outcomes covered: 244/246
- Combined coverage: 99%
- Average measured black-box coverage: 86%
- Average measured white-box coverage: 89.33%
- Overall average measured coverage: 88%

Average coverage is calculated from the ten individual
coverage reports. Mutation testing is measured separately.

## Evaluation

All nine inventory user stories passed their regression
tests. The combined coverage and controlled mutation
results demonstrate extensive testing of the inventory module.

Loop testing achieved the lowest individual coverage at 73%.
This represents an area for potential improvement.

High test coverage does not guarantee the absence of defects.
Symbolic and concolic testing involved manual exploration
of selected paths rather than exhaustive automated analysis.

## Supporting evidence

Individual test results and coverage reports are stored
in this directory and the corresponding sprint directories.