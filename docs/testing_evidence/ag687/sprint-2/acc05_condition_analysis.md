# ACC-05 - Condition Analysis

## Loyalty Points Redemption

Student ID: ag687

Sprint: 2

Function: redeem_points()

## 1. Objective

The objective of condition testing is to examine the individual
Boolean conditions within the loyalty points redemption function.

I designed test cases to evaluate individual conditions as both
true and false, including compound conditions that use the OR
operator and Python's short-circuit evaluation behaviour.

## 2. Identified Conditions

| ID | Condition | True outcome | False outcome |
|---|---|---|---|
| C1 | Customer email not in customer records | Reject | Continue |
| C2 | type(requested_points) is not int | Reject | Continue |
| C3 | requested_points <= 0 | Reject | Continue |
| C4 | requested_points > loyalty_points | Reject | Continue |
| C5 | Batch expiry date > current date | Include batch | Exclude batch |
| C6 | requested_points > available_points | Reject | Continue |
| C7 | requested_points < 100 | Reject | Continue |
| C8 | Basket type not in int or float | Reject | Continue |
| C9 | not isfinite(basket_value) | Reject | Evaluate C10 |
| C10 | basket_value <= 0 | Reject | Continue |
| C11 | discount > basket | Reject | Continue |
| C12 | discount > maximum_discount | Reject | Continue |
| C13 | checkout_successful is not True | Reject | Continue |
| C14 | remaining_points == 0 | Break loop | Deduct points |
| C15 | batch points > 0 | Retain batch | Remove batch |

The condition identifiers are local to this document.

## 3. Compound Condition Analysis

The principal compound Boolean decision is:

```python
if not isfinite(basket_value) or basket_value <= 0:
    return False, "Invalid basket value"
```

This decision contains two individual conditions:

- A = not isfinite(basket_value)
- B = basket_value <= 0

The complete decision is A OR B.

### Truth Table

| A | B | A OR B |
|---|---|---|
| False | False | False |
| False | True | True |
| True | False | True |
| True | True | True |

Python uses short-circuit evaluation for the OR operator.
When condition A is true, condition B is not evaluated.

### Concrete Condition Tests

| Basket value | A | B evaluated | Decision | Expected outcome |
|---|---|---|---|---|
| 20.00 | False | False | False | Continue |
| 0 | False | True | True | Reject |
| -20.00 | False | True | True | Reject |
| Positive infinity | True | Not evaluated | True | Reject |
| NaN | True | Not evaluated | True | Reject |

These inputs exercise the individual outcomes of both
conditions when evaluation is possible.

## 4. Data Type Conditions

Python treats Boolean values as a subclass of integers.

However, the implementation uses exact type checking:

```python
if type(requested_points) is not int:
```

This prevents Boolean values from being accepted as
valid loyalty points quantities.

| Input | Expected outcome |
|---|---|
| 200 | Valid integer |
| True | Invalid points |
| "200" | Invalid points |
| 200.5 | Invalid points |

The basket value validation also uses exact type checking.

```python
if type(basket_value) not in (int, float):
```

This prevents invalid data types, including Boolean
values, from being treated as valid monetary amounts.

## 5. Checkout Condition

The checkout condition is:

```python
if checkout_successful is not True:
```

The function requires the actual Boolean value True.

| Input | Condition outcome | Expected behaviour |
|---|---|---|
| True | False | Continue redemption |
| False | True | Reject redemption |
| 1 | True | Reject redemption |

This prevents truthy non-Boolean values from being
accepted as confirmation of successful checkout.

## 6. Expiry and Loop Conditions

The expiry filtering condition is:

```python
if batch["expiry_date"] > date.today():
```

| Expiry date | Expected behaviour |
|---|---|
| Yesterday | Exclude batch |
| Today | Exclude batch |
| Tomorrow | Include batch |

The deduction loop contains the following condition:

```python
if remaining_points == 0:
    break
```

When the remaining requested points reach zero and
another batch is available, the loop terminates without
deducting additional points.

The final batch cleanup condition is:

```python
if batch["points"] > 0
```

Batches containing zero points are removed, while
batches containing positive points are retained.

These conditions are also examined in the branch,
loop, symbolic and concolic testing suites.

## 7. Execution Results

Test file:

ag687/test/whitebox/condition_testing/test_acc05.py


| Metric | Result |
|---|---|
| Tests executed | 10 |
| Tests passed | 10 |
| Failures | 0 |
| Errors | 0 |
| Pass rate | 100% |
| Initial execution time | 0.931 seconds |
| Combined module coverage | 50% |

The coverage measurement includes the entire loyalty.py
module, which contains both ACC-04 and ACC-05.

The reported coverage percentage is therefore not an
isolated condition coverage percentage for redeem_points().

## 8. Evaluation

All 10 dedicated condition tests passed successfully.

The condition testing examined important validation
conditions, including exact data types, finite monetary
values and successful checkout confirmation.

Additional condition outcomes were exercised through
the branch, loop, symbolic and concolic testing suites.

A particular consideration was Python's short-circuit
evaluation, which means that the second operand of an
OR expression is not evaluated when the first operand
is true.

The results provide evidence that the selected
conditions behave as expected.

