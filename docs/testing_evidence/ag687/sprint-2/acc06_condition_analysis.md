
# ACC-06 - Condition Analysis

## Membership Tier Updates

Student ID: ag687

Sprint: 2

Function: update_membership_tier()

## 1. Objective

The purpose of condition testing is to examine the individual
Boolean conditions within the membership update function.

The tests examine both true and false condition outcomes,
including compound conditions using the AND and OR operators.

Particular attention was given to Python's short-circuit
evaluation and the requirement for customers to satisfy
both spending and purchase thresholds.

## 2. Identified Conditions

| ID | Condition | True outcome | False outcome |
|---|---|---|---|
| C1 | Customer does not exist | Reject | Continue |
| C2 | Current tier is invalid | Reject | Continue |
| C3 | Spending type is invalid | Reject | Continue |
| C4 | Spending is not finite | Reject | Evaluate C5 |
| C5 | Spending < 0 | Reject | Continue |
| C6 | Purchase count type is invalid | Reject | Continue |
| C7 | Purchases < 0 | Reject | Continue |
| C8 | Spending >= minimum spending | Evaluate C9 | Next iteration |
| C9 | Purchases >= minimum purchases | Update highest tier | Next iteration |
| C10 | Highest tier rate > current tier rate | Upgrade | Retain membership |

The condition identifiers are specific to this document.

## 3. Spending Validation

The spending validation contains the following compound condition:

```python
if not isfinite(spending) or spending < 0:
    return False, "Invalid recorded spending"
```

The individual conditions are:

- A = Spending is not finite.
- B = Spending is negative.

The complete decision is A OR B.

### Truth Table

| A | B | A OR B |
|---|---|---|
| False | False | False |
| False | True | True |
| True | False | True |
| True | True | True |

Python does not evaluate the second operand when
the first operand of an OR expression is true.

### Concrete Test Inputs

| Spending | A | B evaluated | Decision | Expected result |
|---|---|---|---|---|
| 300 | False | False | False | Continue |
| -100 | False | True | True | Reject |
| Positive infinity | True | Not evaluated | True | Reject |
| Negative infinity | True | Not evaluated | True | Reject |
| NaN | True | Not evaluated | True | Reject |
| 0 | False | False | False | Continue |

These inputs examine the true and false outcomes
of both conditions when evaluation is possible.

Zero spending is valid because the function rejects
negative spending rather than non-positive spending.

## 4. Membership Eligibility

The membership eligibility decision is:

```python
if (spending >= minimum_spending
        and purchases >= minimum_purchases):

    highest_tier = tier
```

The individual conditions are:

- A = Spending meets the minimum requirement.
- B = Purchases meet the minimum requirement.

The complete decision is A AND B.

### Truth Table

| A | B | A AND B |
|---|---|---|
| False | False | False |
| False | True | False |
| True | False | False |
| True | True | True |

Python does not evaluate the second operand when
the first operand of an AND expression is false.

## 5. Silver Membership Conditions

Silver membership requires spending of at least
GBP 250 and at least five completed purchases.

All tests in this section start with Bronze membership.

| Spending | Purchases | Spending sufficient | Purchases sufficient when evaluated | Expected membership |
|---:|---:|---|---|---|
| 300 | 6 | True | True | Silver |
| 300 | 2 | True | False | Bronze |
| 100 | 6 | False | Not evaluated | Bronze |
| 100 | 2 | False | Not evaluated | Bronze |

These tests verify that meeting only one requirement
does not incorrectly trigger a Silver upgrade.

## 6. Gold Membership Conditions

Gold membership requires spending of at least
GBP 500 and at least ten completed purchases.

| Spending | Purchases | Spending sufficient | Purchases sufficient when evaluated | Expected membership |
|---:|---:|---|---|---|
| 750 | 15 | True | True | Gold |
| 750 | 6 | True | False | Silver |
| 300 | 15 | False | Not evaluated | Silver |
| 300 | 6 | False | Not evaluated | Silver |

The customer qualifies for Silver when the Gold
requirements are not fully satisfied.

## 7. Platinum Membership Conditions

Platinum membership requires spending of at least
GBP 1000 and at least twenty completed purchases.

| Spending | Purchases | Spending sufficient | Purchases sufficient when evaluated | Expected membership |
|---:|---:|---|---|---|
| 1500 | 25 | True | True | Platinum |
| 1500 | 15 | True | False | Gold |
| 750 | 25 | False | Not evaluated | Gold |
| 750 | 15 | False | Not evaluated | Gold |

These tests verify that the highest membership tier
cannot be reached by satisfying only one requirement.

## 8. Independent Effect of Each Condition

The Silver eligibility tests demonstrate how changing
one condition can affect the overall decision.

Spending condition:

- Spending = 300, purchases = 6: Silver.
- Spending = 100, purchases = 6: Bronze.

Purchase condition:

- Spending = 300, purchases = 6: Silver.
- Spending = 300, purchases = 2: Bronze.

The same approach was applied to Gold and Platinum.

These comparisons demonstrate the independent effect
of the spending and purchase requirements on membership
eligibility.

They provide evidence of independent condition effects
for the selected decisions, but do not establish full
MC/DC coverage of the entire module.

## 9. Data Type Conditions

Spending must be an integer or floating-point number.

```python
if type(spending) not in (int, float):
```

Purchase count must be an integer.

```python
if type(purchases) is not int:
```

Python treats Boolean values as a subclass of integers.
However, exact type checking prevents Boolean values
from being accepted as valid spending or purchase counts.

| Spending | Purchases | Expected result |
|---|---|---|
| True | 6 | Invalid recorded spending |
| 300 | True | Invalid purchase count |
| 300 | 6.5 | Invalid purchase count |

These tests check that unsuitable data types are
rejected before membership eligibility is calculated.

## 10. Membership Upgrade Condition

The final membership decision is:

```python
if (self.EARNING_RATES[highest_tier]
        > self.EARNING_RATES[current_tier]):

    customer["membership_tier"] = highest_tier
```

| Current membership | Highest qualifying tier | Comparison | Expected result |
|---|---|---|---|
| Silver | Gold | 3 > 2 | Gold |
| Gold | Gold | 3 > 3 | Gold |
| Platinum | Bronze | 1 > 4 | Platinum |

The first comparison is true and results in an upgrade.

The second and third comparisons are false, meaning
the customer's existing membership is retained.

This prevents unnecessary membership changes and
protects customers from downgrades.

## 11. Executed Condition Tests

| Test category | Number of tests |
|---|---:|
| Spending validation | 6 |
| Silver eligibility | 4 |
| Gold eligibility | 4 |
| Platinum eligibility | 4 |
| Data type validation | 3 |
| Membership upgrade comparison | 3 |
| Total | 24 |

The remaining validation conditions, including customer
existence and invalid membership tiers, were examined
through the other testing suites.

## 12. Execution Results

Test file:

ag687/test/whitebox/condition_testing/test_acc06.py

Execution command:

coverage run --branch -m unittest ag687.test.whitebox.condition_testing.test_acc06 -v


| Metric | Result |
|---|---|
| Tests executed | 24 |
| Tests passed | 24 |
| Failures | 0 |
| Errors | 0 |
| Pass rate | 100% |
| Recorded execution time | 2.418 seconds |
| Combined module coverage | 29% |

Supporting evidence:

- acc06_condition_results.txt
- acc06_condition_coverage.txt

The coverage percentage includes the entire loyalty.py
module, including ACC-04 and ACC-05.

It is not an isolated measurement of condition coverage
for the membership update function.

## 13. Limitations

Some condition combinations are infeasible under
the normal membership configuration.

For example, a customer cannot fail the Bronze
eligibility requirements after successful validation
because both minimum requirements are zero.

Short-circuit evaluation also means that some operands
are not evaluated even when their logical values can
be determined from the supplied inputs.

Coverage.py measures statement and branch coverage
rather than complete individual Boolean condition coverage.

Therefore, complete condition coverage is not claimed
solely from the reported coverage percentage.

## 14. Evaluation

All 24 dedicated condition tests passed successfully.

The tests demonstrated that both spending and purchase
requirements must be satisfied before a membership
upgrade can occur.

The validation tests also showed that negative,
non-finite and incorrectly typed values were rejected.

The final membership comparison correctly prevented
downgrades and retained existing membership levels
where appropriate.

Condition testing provided a more detailed examination
of compound Boolean decisions than statement testing
alone.

The results complement the branch, symbolic and
concolic testing suites by examining how individual
conditions influence the overall membership decision.
