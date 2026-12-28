
# ACC-06 - Concolic Testing

## Membership Tier Updates

Student ID: ag687

Sprint: 2

Function: update_membership_tier()

## 1. Objective

The purpose of concolic testing is to combine concrete execution
with symbolic path analysis to explore different execution paths.

I started with a successful membership upgrade and identified
the conditions satisfied by the initial input. Alternative
inputs were selected by negating individual path conditions
while preserving the preceding conditions where possible.

The path analysis was carried out manually and the tests were
implemented using unittest.

## 2. Initial Concrete Execution

The initial test used the following customer details.

| Input | Value |
|---|---|
| Customer email | test@example.com |
| Customer exists | True |
| Current membership | Bronze |
| Recorded spending | GBP 300 |
| Purchase count | 6 |
| Highest qualifying tier | Silver |

Expected result:

- Membership successfully upgraded to Silver.
- Recorded spending remains unchanged.
- Purchase count remains unchanged.
- Return value is (True, "Silver").

The initial concrete test passed successfully.

## 3. Initial Path Conditions

The following conditions were satisfied by the initial input.

| ID | Condition | Result |
|---|---|---|
| C1 | Customer exists | True |
| C2 | Current membership is valid | True |
| C3 | Spending type is int or float | True |
| C4 | Spending is finite | True |
| C5 | Spending >= 0 | True |
| C6 | Purchase count type is int | True |
| C7 | Purchase count >= 0 | True |
| C8 | Bronze requirements met | True |
| C9 | Silver requirements met | True |
| C10 | Gold requirements met | False |
| C11 | Platinum requirements met | False |
| C12 | Highest qualifying tier exceeds current tier | True |

The initial path constraint is:

C1 AND C2 AND C3 AND C4 AND C5 AND C6 AND C7
AND C8 AND C9 AND NOT C10 AND NOT C11 AND C12.

## 4. Initial Concrete Execution Trace

The following table shows the membership review loop
for the initial spending of 300 and purchase count of 6.

| Iteration | Tier | Spending sufficient | Purchases sufficient | Highest tier after iteration |
|---|---|---|---|---|
| 1 | Bronze | True | True | Bronze |
| 2 | Silver | True | True | Silver |
| 3 | Gold | False | Not evaluated | Silver |
| 4 | Platinum | False | Not evaluated | Silver |

Python uses short-circuit evaluation for the AND operator.

When the spending requirement is false, the purchase
requirement is not evaluated for that iteration.

After the loop, Silver has an earning rate of 2 and
Bronze has an earning rate of 1.

Since 2 > 1, the membership is upgraded to Silver.

## 5. Concolic Exploration Tree

```mermaid
flowchart TD
    A[Initial input: Bronze, spending 300, purchases 6]
    A --> B[Identify validation conditions]
    B --> V1[Negate customer existence]
    B --> V2[Negate valid membership]
    B --> V3[Negate spending type]
    B --> V4[Negate finite spending]
    B --> V5[Negate non-negative spending]
    B --> V6[Negate purchase count type]
    B --> V7[Negate non-negative purchases]
    A --> C[Explore Silver eligibility]
    C --> C1[Insufficient spending]
    C --> C2[Insufficient purchases]
    C --> C3[Exact Silver requirements]
    A --> D[Explore Gold eligibility]
    D --> D1[Only spending requirement met]
    D --> D2[Only purchase requirement met]
    D --> D3[Both requirements met]
    D3 --> E[Explore Platinum eligibility]
    E --> E1[Only spending requirement met]
    E --> E2[Only purchase requirement met]
    E --> E3[Both requirements met]
    A --> F[Explore final membership comparison]
    F --> F1[Higher qualifying tier]
    F --> F2[Equal qualifying tier]
    F --> F3[Lower qualifying tier]
    A --> G[Repeat membership review]
    G --> G1[Membership remains unchanged]
```

## 6. Plain-Text Exploration Tree

```text
Initial concrete execution
Bronze membership, spending 300, purchases 6
Result: Silver
 |
 |-- Negate validation conditions
 |     |
 |     |-- Unknown customer
 |     |-- Invalid current membership
 |     |-- Invalid spending type
 |     |-- Non-finite spending
 |     |-- Negative spending
 |     |-- Invalid purchase count type
 |     |-- Negative purchase count
 |
 |-- Explore Silver eligibility
 |     |
 |     |-- Spending below threshold
 |     |     Result: Bronze
 |     |
 |     |-- Purchases below threshold
 |     |     Result: Bronze
 |     |
 |     |-- Both thresholds satisfied
 |           Result: Silver
 |
 |-- Explore Gold eligibility
 |     |
 |     |-- Spending requirement only
 |     |     Result: Silver
 |     |
 |     |-- Purchase requirement only
 |     |     Result: Silver
 |     |
 |     |-- Both requirements satisfied
 |           Result: Gold
 |           |
 |           |-- Explore Platinum eligibility
 |                 |
 |                 |-- Spending requirement only
 |                 |     Result: Gold
 |                 |
 |                 |-- Purchase requirement only
 |                 |     Result: Gold
 |                 |
 |                 |-- Both requirements satisfied
 |                       Result: Platinum
 |
 |-- Explore membership comparison
 |     |
 |     |-- Higher qualifying tier: Upgrade
 |     |-- Equal qualifying tier: Retain
 |     |-- Lower qualifying tier: Retain
 |
 |-- Repeat successful membership review
       Result: Silver remains unchanged
```

The tree represents the manually selected exploration
of alternative paths from concrete input values.

It does not represent an automatically recorded
execution tree.

## 7. Validation Condition Negation

Each rejection path preserves the preceding validation
conditions and negates the selected condition.

| Path | Path constraint | Modified input |
|---|---|---|
| P1 | NOT C1 | Unknown customer |
| P2 | C1 AND NOT C2 | Membership = Diamond |
| P3 | C1-C2 AND NOT C3 | Spending = "300" |
| P4 | C1-C3 AND NOT C4 | Spending = infinity |
| P5 | C1-C4 AND NOT C5 | Spending = -100 |
| P6 | C1-C5 AND NOT C6 | Purchases = "6" |
| P7 | C1-C6 AND NOT C7 | Purchases = -1 |

The notation C1-Ck represents all conditions from
C1 to Ck being true.

Every validation rejection occurs before the
membership eligibility loop is reached.

## 8. Eligibility Condition Negation

### Silver membership

Initial eligibility constraint:

S >= 250 AND P >= 5

Negated spending condition:

S < 250

Concrete input:

S = 249.99, P = 6

Expected result: Bronze.

Negated purchase condition while preserving
the spending requirement:

S >= 250 AND P < 5

Concrete input:

S = 300, P = 4

Expected result: Bronze.

### Gold membership

The initial concrete input does not qualify for Gold.

The Gold eligibility constraint is:

S >= 500 AND P >= 10

| Spending | Purchases | Expected membership |
|---:|---:|---|
| 500 | 6 | Silver |
| 300 | 10 | Silver |
| 500 | 10 | Gold |

Changing spending alone does not produce a Gold
upgrade. Both requirements must be satisfied.

### Platinum membership

After identifying a successful Gold input,
alternative Platinum paths were explored.

The Platinum eligibility constraint is:

S >= 1000 AND P >= 20

| Spending | Purchases | Expected membership |
|---:|---:|---|
| 1000 | 10 | Gold |
| 500 | 20 | Gold |
| 1000 | 20 | Platinum |

These inputs preserve Gold eligibility while
exploring the Platinum requirements.

## 9. Final Membership Comparison

The final decision compares the earning rate of the
highest qualifying tier with the current tier.

| Current tier | Highest qualifying tier | Comparison | Result |
|---|---|---|---|
| Silver | Gold | 3 > 2 | Gold |
| Silver | Silver | 2 = 2 | Silver |
| Gold | Silver | 2 < 3 | Gold |
| Platinum | Bronze | 1 < 4 | Platinum |

The comparison has two possible program branches.

The equality and lower eligibility cases both take
the false branch but represent different membership
scenarios.

## 10. Feasible and Infeasible Paths

Under the normal configuration, all valid membership
reviews examine four membership tiers.

The possible sequences of overall eligibility outcomes are:

| Highest eligible tier | Eligibility outcomes |
|---|---|
| Bronze | True, False, False, False |
| Silver | True, True, False, False |
| Gold | True, True, True, False |
| Platinum | True, True, True, True |

A customer cannot qualify for Platinum without also
qualifying for Gold, Silver and Bronze.

Consequently, negating an earlier eligibility condition
while requiring a higher tier to remain eligible may
produce an infeasible path.

Similarly, a valid customer cannot fail the Bronze
eligibility condition because validated spending and
purchase counts are both non-negative.

These restrictions were considered when selecting
alternative concrete inputs.

## 11. Concrete Test Cases

Unless specified otherwise, the initial customer
has Bronze membership, spending of 300 and a
purchase count of 6.

| Test | Input or modification | Expected result |
|---|---|---|
| 1 | Initial concrete input | Silver |
| 2 | Unknown customer | Customer account not found |
| 3 | Membership = Diamond | Invalid membership tier |
| 4 | Spending = "300" | Invalid recorded spending |
| 5 | Spending = infinity | Invalid recorded spending |
| 6 | Spending = -100 | Invalid recorded spending |
| 7 | Purchases = "6" | Invalid purchase count |
| 8 | Purchases = -1 | Invalid purchase count |
| 9 | Spending = 249.99, purchases = 6 | Bronze |
| 10 | Spending = 300, purchases = 4 | Bronze |
| 11 | Spending = 250, purchases = 5 | Silver |
| 12 | Spending = 500, purchases = 6 | Silver |
| 13 | Spending = 300, purchases = 10 | Silver |
| 14 | Spending = 500, purchases = 10 | Gold |
| 15 | Spending = 1000, purchases = 10 | Gold |
| 16 | Spending = 500, purchases = 20 | Gold |
| 17 | Spending = 1000, purchases = 20 | Platinum |
| 18 | Silver, spending = 500, purchases = 10 | Gold |
| 19 | Silver, spending = 300, purchases = 6 | Silver |
| 20 | Gold, spending = 300, purchases = 6 | Gold |
| 21 | Platinum, spending = 0, purchases = 0 | Platinum |
| 22 | Spending = 0, purchases = 0 | Bronze |
| 23 | Spending = 1500, purchases = 25 | Platinum |
| 24 | Repeat initial membership review | Silver retained |

The repeated membership review checks that running the
function again does not unnecessarily change membership,
recorded spending or purchase count.

## 12. Execution Results

Test file:

ag687/test/whitebox/concolic_testing/test_acc06.py

Execution command:


coverage run --branch -m unittest ag687.test.whitebox.concolic_testing.test_acc06 -v


| Metric | Result |
|---|---|
| Tests executed | 24 |
| Tests passed | 24 |
| Failures | 0 |
| Errors | 0 |
| Pass rate | 100% |
| Recorded execution time | 2.207 seconds |
| Combined module coverage | 32% |

Supporting evidence:

- acc06_concolic_results.txt
- acc06_concolic_coverage.txt

The coverage measurement includes the complete loyalty.py
module rather than only the membership update function.

No missing statements or branch destinations were
reported within update_membership_tier() itself.

## 13. Comparison with Symbolic Execution

Symbolic execution examines program paths using symbolic
variables and constraints.

Concolic testing combines concrete execution with
symbolic analysis to identify alternative inputs.

For the symbolic tests, I identified the membership
constraints and selected concrete values for the
different feasible paths.

For the concolic-style tests, I used an initial successful
input and selected alternative inputs by changing the
identified path conditions.

Both approaches were useful for examining validation,
membership eligibility and downgrade prevention.

## 14. Evaluation

All 24 concolic-style tests passed successfully.

The tests demonstrated that membership eligibility
depends on both spending and purchase requirements.

Changing only one requirement did not incorrectly
trigger an upgrade.

The tests also showed that existing higher memberships
were retained and that repeating a membership review
did not change the customer's spending or purchase count.

The main limitation is that path conditions were
identified and negated manually rather than collected
and solved automatically by a concolic execution engine.

The selected tests therefore demonstrate representative
alternative paths rather than exhaustive exploration
of every possible program state.

The results also rely on the normal ordering and values
of the configured membership requirements.
