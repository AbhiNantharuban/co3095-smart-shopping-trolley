
# ACC-05 - Symbolic Execution

## Loyalty Points Redemption

Student ID: ag687

Sprint: 2

Function: redeem_points()

## 1. Objective

The purpose of symbolic execution is to examine the different execution
paths within the loyalty points redemption function. I identified the
decision conditions, derived symbolic path constraints and selected
concrete input values to exercise representative paths.

The analysis was performed manually and the resulting test cases were
implemented using Python's unittest framework.

## 2. Symbolic Variables

| Symbol | Description |
|---|---|
| E | Customer account exists |
| P | Requested number of points |
| B | Customer's total loyalty points balance |
| U | Available unexpired loyalty points |
| V | Basket value |
| C | Checkout successful |
| D | Calculated monetary discount |
| M | Minimum redemption requirement |
| L | Maximum permitted discount |
| R | Remaining points to deduct |
| N | Number of stored points batches |
| T | Current date |
| X_i | Expiry date of batch i |
| Q_i | Points contained in batch i |

The redemption rules are:

- M = 100 points
- D = P * 0.01
- L = V * 0.50
- A batch is valid when X_i > T
- U is the sum of points in all valid batches

## 3. Symbolic Execution Tree

```mermaid
flowchart TD
    A[Start redemption] --> B{Customer exists?}
    B -->|No| F1[Reject unknown customer]
    B -->|Yes| C{Points are integer?}
    C -->|No| F2[Reject invalid points]
    C -->|Yes| D{Points positive?}
    D -->|No| F3[Reject invalid points]
    D -->|Yes| E{Sufficient total balance?}
    E -->|No| F4[Reject insufficient balance]
    E -->|Yes| G[Filter unexpired batches]
    G --> H{Sufficient unexpired points?}
    H -->|No| F5[Reject expired or insufficient points]
    H -->|Yes| I{Minimum redemption met?}
    I -->|No| F6[Reject below minimum]
    I -->|Yes| J{Valid basket type?}
    J -->|No| F7[Reject invalid basket]
    J -->|Yes| K{Finite basket value?}
    K -->|No| F8[Reject invalid basket]
    K -->|Yes| L{Positive basket value?}
    L -->|No| F9[Reject invalid basket]
    L -->|Yes| M[Calculate discount]
    M --> N{Discount within basket?}
    N -->|No| F10[Reject excessive discount]
    N -->|Yes| O{Discount within maximum limit?}
    O -->|No| F11[Reject maximum limit exceeded]
    O -->|Yes| P{Checkout successful?}
    P -->|No| F12[Reject unsuccessful checkout]
    P -->|Yes| Q[Sort batches by expiry date]
    Q --> R{More valid batches?}
    R -->|No| U[Update balance and remove empty batches]
    R -->|Yes| S{Remaining points equal zero?}
    S -->|Yes| U
    S -->|No| W[Deduct points from current batch]
    W --> R
    U --> Z[Return successful redemption]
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
       |-- Invalid points type
       |     Return invalid number of points
       |
       |-- Points are zero or negative
       |     Return invalid number of points
       |
       |-- Requested points exceed total balance
       |     Return insufficient loyalty points
       |
       |-- Filter unexpired points batches
       |     |
       |     |-- Batch expired: exclude
       |     |-- Batch unexpired: include
       |
       |-- Insufficient unexpired points
       |     Return insufficient unexpired loyalty points
       |
       |-- Below minimum redemption
       |     Return minimum redemption error
       |
       |-- Invalid basket data type
       |     Return invalid basket value
       |
       |-- Non-finite basket value
       |     Return invalid basket value
       |
       |-- Zero or negative basket value
       |     Return invalid basket value
       |
       |-- Discount exceeds basket value
       |     Return discount exceeds basket value
       |
       |-- Discount exceeds maximum limit
       |     Return maximum redemption limit exceeded
       |
       |-- Checkout unsuccessful
       |     Return checkout not completed
       |
       |-- All validation conditions satisfied
             |
             |-- Sort valid batches by expiry
             |
             |-- Single batch deduction
             |
             |-- Multiple batch deductions
             |
             |-- Early loop termination
             |
             |-- All available points consumed
             |
             |-- Update customer balance
             |-- Remove empty batches
             |
             Return successful redemption
```

Each rejection represents a separate path reached only when all preceding
validation conditions have been satisfied.

## 5. Symbolic Path Constraints

The following predicates represent successful validation decisions.

| Predicate | Constraint |
|---|---|
| A1 | E = True |
| A2 | type(P) = int |
| A3 | P > 0 |
| A4 | P <= B |
| A5 | P <= U |
| A6 | P >= 100 |
| A7 | type(V) is int or float |
| A8 | V is finite |
| A9 | V > 0 |
| A10 | D <= V |
| A11 | D <= 0.50 * V |
| A12 | C is True |

For each rejection path, the preceding predicates must be true and the
current predicate must be false.

| Path | Path constraint | Expected outcome |
|---|---|---|
| P1 | NOT A1 | Customer not found |
| P2 | A1 AND NOT A2 | Invalid points type |
| P3 | A1-A2 AND NOT A3 | Invalid points quantity |
| P4 | A1-A3 AND NOT A4 | Insufficient balance |
| P5 | A1-A4 AND NOT A5 | Insufficient unexpired points |
| P6 | A1-A5 AND NOT A6 | Below minimum |
| P7 | A1-A6 AND NOT A7 | Invalid basket type |
| P8 | A1-A7 AND NOT A8 | Non-finite basket value |
| P9 | A1-A8 AND NOT A9 | Non-positive basket value |
| P10 | A1-A9 AND NOT A10 | Discount exceeds basket |
| P11 | A1-A10 AND NOT A11 | Maximum limit exceeded |
| P12 | A1-A11 AND NOT A12 | Checkout unsuccessful |
| P13 | A1-A12 AND one valid batch is sufficient | Successful single-batch redemption |
| P14 | A1-A12 AND multiple batches are required | Successful multiple-batch redemption |
| P15 | A1-A12 AND expired and valid batches exist | Deduct only unexpired points |
| P16 | A1-A12 AND R = 0 before another batch | Early loop termination |
| P17 | A1-A12 AND P = B = U | All points consumed |

Notation A1-Ak means that every predicate from A1 to Ak is true.

## 6. Symbolic Loop Analysis

### Expiry filtering loop

For each stored batch:

- If X_i > T, include Q_i in the available points.
- If X_i <= T, exclude Q_i from the available points.

The loop may execute zero, one or multiple times.

### Points deduction loop

The initial value of R is P.

For each valid batch, ordered by expiry date:

- If R = 0, terminate the loop.
- Otherwise, deducted = min(Q_i, R).
- Update Q_i = Q_i - deducted.
- Update R = R - deducted.

When the available points are sufficient and stored batch values are valid,
the remaining points to deduct should reach zero.

### Batch cleanup

After successful redemption, only batches containing more than zero
points are retained.

Expired batches that still contain points are retained by the current
implementation but cannot be redeemed.

## 7. Concrete Test Cases

Unless otherwise specified, the customer exists, has 500 unexpired
points, a basket value of GBP 20 and successful checkout.

| Test | Input or modification | Expected outcome |
|---|---|---|
| 1 | Unknown customer | Customer not found |
| 2 | P = "100" | Invalid points |
| 3 | P = True | Invalid points |
| 4 | P = 0 | Invalid points |
| 5 | P = -100 | Invalid points |
| 6 | P = 501 | Insufficient balance |
| 7 | P = 100, U = 0 | Insufficient unexpired points |
| 8 | P = 200, U = 100 | Insufficient unexpired points |
| 9 | P = 99 | Below minimum |
| 10 | P = 100, V = "20" | Invalid basket |
| 11 | P = 100, V = infinity | Invalid basket |
| 12 | P = 100, V = NaN | Invalid basket |
| 13 | P = 100, V = 0 | Invalid basket |
| 14 | P = 100, V = -20 | Invalid basket |
| 15 | P = 200, V = 1 | Discount exceeds basket |
| 16 | P = 200, V = 3 | Maximum limit exceeded |
| 17 | P = 100, C = False | Checkout unsuccessful |
| 18 | P = 200, one batch of 500 | GBP 2 discount, 300 points remaining |
| 19 | P = 400, batches of 200 and 300 | GBP 4 discount, 100 points remaining |
| 20 | P = 200, 100 expired and 400 valid | GBP 2 discount, 300 stored points remaining |
| 21 | P = 200, batches of 200 and 300 | Early termination, 300 points remaining |
| 22 | P = 500, one batch of 500 | GBP 5 discount, zero points remaining |

## 8. Execution Results

Test file:

ag687/test/whitebox/symbolic_execution/test_acc05.py


| Metric | Result |
|---|---|
| Tests executed | 22 |
| Tests passed | 22 |
| Failures | 0 |
| Errors | 0 |
| Pass rate | 100% |
| Initial execution time | 2.210 seconds |
| Combined module coverage | 61% |

Execution evidence: acc05_symbolic_results.txt

The coverage percentage includes the ACC-04 implementation within
the shared loyalty.py module. It is therefore not an isolated
measurement of the redeem_points function.

## 9. Evaluation

All 22 manually derived symbolic path tests passed successfully.
The tests exercised the principal validation decisions, successful
redemption, expiry filtering, multiple-batch deductions and early
loop termination.

The rejection tests also verified that invalid redemption requests
did not modify the customer's points balance or stored batches.

A limitation is that symbolic analysis was conducted manually rather
than using an automated symbolic execution engine or constraint solver.
The number of potential paths increases with the number of stored
points batches. Representative loop paths were therefore selected
instead of attempting exhaustive enumeration.

