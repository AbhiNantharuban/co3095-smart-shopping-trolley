
# ACC-05 - Concolic Testing

## Loyalty Points Redemption

Student ID: ag687

Sprint: 2

Function: redeem_points()

## 1. Objective

The objective of concolic testing is to combine concrete execution
with symbolic path analysis to explore alternative execution paths.

I selected an initial successful redemption and manually identified
the conditions satisfied during its execution. Individual conditions
were then negated while preserving preceding path constraints wherever
possible to derive additional concrete test inputs.

The resulting tests were implemented using Python's unittest framework.

## 2. Initial Concrete Execution

The initial execution used the following input values.

| Input | Concrete value |
|---|---|
| Customer email | test@example.com |
| Customer exists | True |
| Total points balance | 500 |
| Available unexpired points | 500 |
| Requested points | 200 |
| Basket value | GBP 20.00 |
| Checkout successful | True |
| Number of batches | 1 |
| Batch expiry | Current date + 30 days |

### Expected result

- Redemption successful.
- Monetary discount: GBP 2.00.
- Remaining points balance: 300.
- Remaining batch contains 300 points.

### Actual result

The initial concrete execution passed successfully and returned
(True, 2.0).

## 3. Initial Path Conditions

The following predicates describe the successful validation path.

| Predicate | Condition | Initial result |
|---|---|---|
| C1 | Customer exists | True |
| C2 | Requested points are an integer | True |
| C3 | Requested points > 0 | True |
| C4 | Requested points <= total balance | True |
| C5 | Requested points <= unexpired balance | True |
| C6 | Requested points >= 100 | True |
| C7 | Basket type is int or float | True |
| C8 | Basket value is finite | True |
| C9 | Basket value > 0 | True |
| C10 | Discount <= basket value | True |
| C11 | Discount <= 50% of basket value | True |
| C12 | Checkout successful is True | True |

The initial validation path constraint is:

C1 AND C2 AND C3 AND C4 AND C5 AND C6 AND C7
AND C8 AND C9 AND C10 AND C11 AND C12.

## 4. Concolic Execution Tree

```mermaid
flowchart TD
    A[Initial successful concrete execution] --> B[Identify path conditions]
    B --> C1[Negate customer existence]
    B --> C2[Negate points data type]
    B --> C3[Negate positive points]
    B --> C4[Negate sufficient balance]
    B --> C5[Negate sufficient unexpired points]
    B --> C6[Negate minimum redemption]
    B --> C7[Negate basket data type]
    B --> C8[Negate finite basket value]
    B --> C9[Negate positive basket value]
    B --> C10[Negate discount within basket]
    B --> C11[Negate maximum redemption limit]
    B --> C12[Negate successful checkout]
    B --> D[Explore alternative batch paths]
    D --> D1[Expired batches]
    D --> D2[Mixed expiry batches]
    D --> D3[Zero filtering iterations]
    D --> D4[Multiple deduction iterations]
    D --> D5[Early loop termination]
    D --> D6[All batches consumed]
    D --> D7[Earliest expiry first]
    B --> E[Explore valid boundaries]
    E --> E1[Exact minimum redemption]
    E --> E2[Exact maximum redemption]
```

## 5. Plain-Text Concolic Exploration Tree

```text
Initial successful concrete execution
 |
 |-- Negate C1: Customer existence
 |     Unknown customer
 |
 |-- Negate C2: Valid points type
 |     Requested points supplied as string
 |
 |-- Negate C3: Positive points
 |     Requested points equal zero
 |
 |-- Negate C4: Sufficient total balance
 |     Requested points exceed balance
 |
 |-- Negate C5: Sufficient unexpired points
 |     Insufficient valid points
 |
 |-- Negate C6: Minimum redemption
 |     Requested points below 100
 |
 |-- Negate C7: Valid basket type
 |     Basket value supplied as string
 |
 |-- Negate C8: Finite basket value
 |     Infinite basket value
 |
 |-- Negate C9: Positive basket value
 |     Basket value equal zero
 |
 |-- Negate C10: Discount within basket
 |     Discount exceeds basket value
 |
 |-- Negate C11: Maximum redemption limit
 |     Discount exceeds 50% of basket
 |
 |-- Negate C12: Successful checkout
 |     Checkout unsuccessful
 |
 |-- Explore alternative expiry paths
 |     |-- All points expired
 |     |-- Expiry date equals today
 |     |-- Mixed expired and valid batches
 |
 |-- Explore alternative loop paths
 |     |-- Zero filtering iterations
 |     |-- Multiple deduction iterations
 |     |-- Early termination
 |     |-- All batches consumed
 |     |-- Earliest expiry first
 |
 |-- Explore successful boundary paths
       |-- Exactly 100 points
       |-- Exactly 50% basket discount
```

This tree represents manual path exploration from an initial
concrete execution, rather than a complete enumeration of all
possible execution paths.

## 6. Path Condition Negation

Each rejection path preserves the preceding validation conditions
and negates the selected condition.

| Path | Constraint | Concrete modification |
|---|---|---|
| P1 | NOT C1 | Unknown customer |
| P2 | C1 AND NOT C2 | Points = "200" |
| P3 | C1-C2 AND NOT C3 | Points = 0 |
| P4 | C1-C3 AND NOT C4 | Points = 501 |
| P5 | C1-C4 AND NOT C5 | Unexpired points = 100 |
| P6 | C1-C5 AND NOT C6 | Points = 99 |
| P7 | C1-C6 AND NOT C7 | Basket = "20" |
| P8 | C1-C7 AND NOT C8 | Basket = infinity |
| P9 | C1-C8 AND NOT C9 | Basket = 0 |
| P10 | C1-C9 AND NOT C10 | Basket = 1 |
| P11 | C1-C10 AND NOT C11 | Basket = 3 |
| P12 | C1-C11 AND NOT C12 | Checkout = False |

Notation C1-Ck represents the conjunction of all predicates
from C1 through Ck.

## 7. Concrete Test Cases

Unless specified otherwise, each test begins with an existing
customer, 500 unexpired points, 200 requested points, a basket
value of GBP 20 and successful checkout.

| Test | Input or modification | Expected outcome |
|---|---|---|
| 1 | Initial concrete execution | Successful, GBP 2 discount |
| 2 | Unknown customer | Customer not found |
| 3 | Points = "200" | Invalid points |
| 4 | Points = 0 | Invalid points |
| 5 | Points = 501 | Insufficient balance |
| 6 | 400 expired, 100 valid points | Insufficient unexpired points |
| 7 | Points = 99 | Below minimum redemption |
| 8 | Basket = "20" | Invalid basket |
| 9 | Basket = infinity | Invalid basket |
| 10 | Basket = 0 | Invalid basket |
| 11 | Basket = 1 | Discount exceeds basket |
| 12 | Basket = 3 | Maximum limit exceeded |
| 13 | Checkout = False | Checkout unsuccessful |
| 14 | All batches expired | Insufficient unexpired points |
| 15 | Batch expires today | Insufficient unexpired points |
| 16 | 100 expired, 400 valid points | Successful, 300 stored points remain |
| 17 | Empty batch list, stored balance 500 | Insufficient unexpired points |
| 18 | Valid batches of 100 and 400 | Successful, 300 points remain |
| 19 | Valid batches of 200 and 300 | Early loop termination |
| 20 | Redeem 500 from two valid batches | All points consumed |
| 21 | Batches supplied in reverse expiry order | Earliest expiry consumed first |
| 22 | Points = 100 | Successful minimum redemption |
| 23 | Points = 200, basket = 4 | Successful maximum redemption |

Test 17 deliberately simulates an inconsistent stored customer
balance to examine defensive validation when no points batches
are available.

## 8. Alternative Loop Paths

The expiry filtering loop was examined using empty, expired,
unexpired and mixed points batches.

The deduction loop was examined using:

- A single sufficient batch.
- Multiple batches required to satisfy redemption.
- Early termination when the remaining requested points reach zero.
- Complete consumption of all available batches.
- Batches supplied in reverse expiry order.

The reverse-order test verified that redemption prioritises the
earliest expiry date rather than the original storage order.

The deduction loop cannot be reached with zero valid batches under
normal validated conditions because the minimum redemption is positive
and insufficient unexpired points are rejected beforehand.

## 9. Execution Results

Test file:

ag687/test/whitebox/concolic_testing/test_acc05.py


| Metric | Result |
|---|---|
| Tests executed | 23 |
| Tests passed | 23 |
| Failures | 0 |
| Errors | 0 |
| Pass rate | 100% |
| Initial execution time | 2.138 seconds |
| Combined module coverage | 61% |

Execution evidence: acc05_concolic_results.txt

The coverage measurement includes ACC-04 and ACC-05 because
both implementations are contained within loyalty.py.

## 10. Evaluation

All 23 manually derived concolic-style tests passed successfully.

The tests demonstrated that alternative validation paths could
be reached by modifying concrete inputs based on the identified
symbolic path conditions.

The rejection tests verified that unsuccessful redemption requests
did not alter the customer's points balance or stored points batches.

Successful redemption tests verified correct discount calculation,
expiry filtering, points deduction and batch ordering.

A limitation is that path conditions were identified and negated
manually rather than collected and solved by an automated concolic
execution engine.

The tests therefore represent selected execution paths rather
than exhaustive exploration of every possible input and loop
combination.
