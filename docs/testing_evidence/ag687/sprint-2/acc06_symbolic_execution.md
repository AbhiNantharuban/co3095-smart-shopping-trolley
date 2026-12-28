
# ACC-06 - Symbolic Execution

## Membership Tier Updates

Student ID: ag687

Sprint: 2

Function: update_membership_tier()

## 1. Objective

The purpose of symbolic execution is to examine the different paths
through the membership tier update function.

I identified the conditions within the function and derived symbolic
path constraints to determine which inputs would reach each path.
Concrete test cases were then selected and implemented using unittest.

The symbolic analysis was carried out manually.

## 2. Symbolic Variables

| Symbol | Description |
|---|---|
| E | Customer account exists |
| T | Current membership tier |
| S | Total recorded spending |
| P | Recorded purchase count |
| H | Highest qualifying membership tier |
| R(T) | Earning rate of the current tier |
| R(H) | Earning rate of the highest qualifying tier |

The membership requirements are:

| Tier | Minimum spending | Minimum purchases | Earning rate |
|---|---:|---:|---:|
| Bronze | 0 | 0 | 1 |
| Silver | 250 | 5 | 2 |
| Gold | 500 | 10 | 3 |
| Platinum | 1000 | 20 | 4 |

Both the spending and purchase requirements must be met
before a customer qualifies for a membership tier.

## 3. Symbolic Execution Tree

```mermaid
flowchart TD
    A[Start membership review] --> B{Customer exists?}
    B -->|No| F1[Customer account not found]
    B -->|Yes| C{Valid current tier?}
    C -->|No| F2[Invalid membership tier]
    C -->|Yes| D{Valid spending type?}
    D -->|No| F3[Invalid recorded spending]
    D -->|Yes| E{Spending finite?}
    E -->|No| F4[Invalid recorded spending]
    E -->|Yes| G{Spending non-negative?}
    G -->|No| F5[Invalid recorded spending]
    G -->|Yes| H{Valid purchase count type?}
    H -->|No| F6[Invalid purchase count]
    H -->|Yes| I{Purchase count non-negative?}
    I -->|No| F7[Invalid purchase count]
    I -->|Yes| J[Set highest tier to Bronze]
    J --> K{Another tier available?}
    K -->|Yes| L{Spending requirement met?}
    L -->|No| K
    L -->|Yes| M{Purchase requirement met?}
    M -->|No| K
    M -->|Yes| N[Update highest qualifying tier]
    N --> K
    K -->|No| O{Highest tier exceeds current tier?}
    O -->|Yes| P[Upgrade membership]
    O -->|No| Q[Retain existing membership]
    P --> Z[Return successful result]
    Q --> Z
```

## 4. Plain-Text Execution Tree

```text
Start
 |
 |-- Customer does not exist
 |     Return customer account not found
 |
 |-- Customer exists
       |
       |-- Invalid current membership
       |     Return invalid membership tier
       |
       |-- Invalid spending type
       |     Return invalid recorded spending
       |
       |-- Non-finite spending
       |     Return invalid recorded spending
       |
       |-- Negative spending
       |     Return invalid recorded spending
       |
       |-- Invalid purchase count type
       |     Return invalid purchase count
       |
       |-- Negative purchase count
       |     Return invalid purchase count
       |
       |-- All validation conditions satisfied
             |
             Set highest tier to Bronze
             |
             Examine each membership tier
             |
             |-- Spending requirement not met
             |     Continue to next tier
             |
             |-- Spending requirement met
                   |
                   |-- Purchase requirement not met
                   |     Continue to next tier
                   |
                   |-- Purchase requirement met
                         Update highest qualifying tier

After all four iterations:
 |
 |-- Highest qualifying tier exceeds current tier
 |     Upgrade membership
 |
 |-- Highest qualifying tier equals current tier
 |     Retain membership
 |
 |-- Highest qualifying tier below current tier
       Prevent downgrade

Return successful result and membership tier
```

## 5. Validation Path Constraints

The following predicates represent successful validation.

| Predicate | Condition |
|---|---|
| A1 | E = True |
| A2 | T is Bronze, Silver, Gold or Platinum |
| A3 | type(S) is int or float |
| A4 | S is finite |
| A5 | S >= 0 |
| A6 | type(P) is int |
| A7 | P >= 0 |

The rejection paths are:

| Path | Path constraint | Expected result |
|---|---|---|
| V1 | NOT A1 | Customer account not found |
| V2 | A1 AND NOT A2 | Invalid membership tier |
| V3 | A1-A2 AND NOT A3 | Invalid recorded spending |
| V4 | A1-A3 AND NOT A4 | Invalid recorded spending |
| V5 | A1-A4 AND NOT A5 | Invalid recorded spending |
| V6 | A1-A5 AND NOT A6 | Invalid purchase count |
| V7 | A1-A6 AND NOT A7 | Invalid purchase count |

The notation A1-Ak means that all predicates from A1
to Ak must be true.

For the membership eligibility loop to be reached,
all seven validation predicates must be satisfied.

This analysis assumes that the email is a string and
the current membership value is hashable. Other malformed
types may cause exceptions before a rejection is returned.

## 6. Membership Eligibility Constraints

The eligibility predicates are:

- B = S >= 0 AND P >= 0
- Si = S >= 250 AND P >= 5
- G = S >= 500 AND P >= 10
- Pl = S >= 1000 AND P >= 20

The following paths identify the highest qualifying tier.

| Path | Constraint | Highest qualifying tier |
|---|---|---|
| M1 | B AND NOT Si | Bronze |
| M2 | Si AND NOT G | Silver |
| M3 | G AND NOT Pl | Gold |
| M4 | Pl | Platinum |

The negated Silver condition can be expanded to:

S < 250 OR P < 5

The negated Gold condition can be expanded to:

S < 500 OR P < 10

The negated Platinum condition can be expanded to:

S < 1000 OR P < 20

These constraints allow separate tests to be selected
for insufficient spending and insufficient purchases.

## 7. Membership Loop Analysis

The normal membership configuration contains four tiers.
Once validation succeeds, the loop executes four times.

| Highest eligible tier | Bronze | Silver | Gold | Platinum |
|---|---|---|---|---|
| Bronze | True | False | False | False |
| Silver | True | True | False | False |
| Gold | True | True | True | False |
| Platinum | True | True | True | True |

These are the four feasible sequences of overall
eligibility outcomes under the normal configuration.

For example, the sequence True, False, True, False
is infeasible because a customer who qualifies for
Gold must also qualify for Silver.

The sequence False, False, False, False is also
infeasible after successful validation because every
valid customer satisfies the Bronze requirements.

Zero iterations are possible when validation rejects
the request before the loop is reached.

The table represents overall eligibility outcomes.
Different short-circuit evaluation paths may occur
within each unsuccessful eligibility decision.

## 8. Final Membership Comparison

After the loop has completed, the function compares
the highest qualifying tier with the existing tier.

| Path | Constraint | Outcome |
|---|---|---|
| U1 | R(H) > R(T) | Upgrade membership |
| U2 | R(H) = R(T) | Retain membership |
| U3 | R(H) < R(T) | Prevent downgrade |

The final membership is therefore the higher of the
existing membership and the highest qualifying tier.

The comparison has two program branches, but equality
and lower eligibility are examined separately because
they represent different membership scenarios.

## 9. Concrete Test Cases

Unless stated otherwise, the customer exists and
their current membership is Bronze.

| Test | Input or modification | Expected result |
|---|---|---|
| 1 | Unknown customer | Customer account not found |
| 2 | T = Diamond | Invalid membership tier |
| 3 | S = "300", P = 6 | Invalid recorded spending |
| 4 | S = infinity, P = 6 | Invalid recorded spending |
| 5 | S = NaN, P = 6 | Invalid recorded spending |
| 6 | S = -100, P = 6 | Invalid recorded spending |
| 7 | S = 300, P = "6" | Invalid purchase count |
| 8 | S = 300, P = -1 | Invalid purchase count |
| 9 | S = 100, P = 2 | Bronze |
| 10 | S = 249.99, P = 5 | Bronze |
| 11 | S = 250, P = 4 | Bronze |
| 12 | S = 250, P = 5 | Silver |
| 13 | S = 499.99, P = 10 | Silver |
| 14 | S = 500, P = 9 | Silver |
| 15 | S = 500, P = 10 | Gold |
| 16 | S = 999.99, P = 20 | Gold |
| 17 | S = 1000, P = 19 | Gold |
| 18 | S = 1000, P = 20 | Platinum |
| 19 | T = Silver, S = 750, P = 15 | Gold |
| 20 | T = Gold, S = 750, P = 15 | Gold |
| 21 | T = Platinum, S = 100, P = 2 | Platinum |
| 22 | T = Bronze, S = 1500, P = 25 | Platinum |
| 23 | S = 0, P = 0 | Bronze |

## 10. Execution Results

Test file:

ag687/test/whitebox/symbolic_execution/test_acc06.py

Execution command:

coverage run --branch -m unittest ag687.test.whitebox.symbolic_execution.test_acc06 -v


| Metric | Result |
|---|---|
| Tests executed | 23 |
| Tests passed | 23 |
| Failures | 0 |
| Errors | 0 |
| Pass rate | 100% |
| Recorded execution time | 2.112 seconds |
| Combined module coverage | 32% |

Supporting evidence:

- acc06_symbolic_results.txt
- acc06_symbolic_coverage.txt

The coverage measurement includes the complete loyalty.py
module, which also contains ACC-04 and ACC-05.

No missing statements or branch destinations were reported
within the membership update function itself.

## 11. Evaluation

All 23 symbolic path tests passed successfully.

The tests examined the validation rejection paths,
membership eligibility conditions, successful upgrades
and prevention of membership downgrades.

The successful tests also checked that reviewing a
customer's membership did not change their recorded
spending or purchase count.

An important finding was that membership eligibility
depends on two separate thresholds. Meeting the spending
requirement alone is not enough to qualify for an upgrade.

The fixed membership requirements also make certain
sequences of loop decisions infeasible. Recognising these
constraints helps avoid unnecessary test cases.

A limitation is that the symbolic analysis was carried
out manually rather than using an automated symbolic
execution engine or constraint solver.

The tests cover selected feasible paths but do not
constitute exhaustive symbolic verification of every
possible input and program state.
