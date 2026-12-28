
# ACC-04 - Symbolic Execution

Author: Ahmed Gaffar (ag687)

Function: award_points()

Sprint allocation: Sprint 2

Method: Manual symbolic path analysis with Python unittest

## Symbolic Variables

- E = normalised customer email
- C = customer account dictionary
- T = supplied transaction
- S = transaction status
- O = transaction owner
- I = transaction ID
- A = previously awarded transaction IDs
- V = transaction amount
- M = customer membership tier
- R = membership earning rate
- P = calculated loyalty points
- B = whether point_batches exists in the customer record

Points are calculated as:

P = floor(V * R)

For valid positive transaction amounts, the earning rates are:

- Bronze = 1
- Silver = 2
- Gold = 3
- Platinum = 4

## Symbolic Execution Tree

```text
Start
 |
 |-- E exists in C?
 |   |-- False: Customer account not found
 |   |-- True
 |       |-- T is a dictionary?
 |           |-- False: Invalid transaction
 |           |-- True
 |               |-- S == completed?
 |                   |-- False: Transaction not completed
 |                   |-- True
 |                       |-- O == E?
 |                           |-- False: Incorrect owner
 |                           |-- True
 |                               |-- I is a string?
 |                                   |-- False: Invalid ID
 |                                   |-- True
 |                                       |-- I.strip() is non-empty?
 |                                           |-- False: Invalid ID
 |                                           |-- True
 |                                               |-- I not in A?
 |                                                   |-- False: Duplicate transaction
 |                                                   |-- True
 |                                                       |-- V is int or float?
 |                                                           |-- False: Invalid amount
 |                                                           |-- True
 |                                                               |-- V is finite?
 |                                                                   |-- False: Invalid amount
 |                                                                   |-- True
 |                                                                       |-- V > 0?
 |                                                                           |-- False: Invalid amount
 |                                                                           |-- True
 |                                                                               |-- M is valid?
 |                                                                                   |-- False: Invalid tier
 |                                                                                   |-- True: Calculate points
```

## Successful Execution Subtree

```text
Calculate points
 |
 |-- B exists?
 |   |-- False: Initialise point_batches
 |   |-- True: Retain existing batches
 |
 |-- P > 0?
 |   |-- True: Append points batch
 |   |-- False: Do not append points batch
 |
 Update points balance
 Update total spending
 Increment purchase count
 Record transaction ID
 Return True, P
```

## Path Conditions

Each path requires all preceding validation conditions
to be satisfied unless stated otherwise.

| Path | Condition | Expected outcome |
|---|---|---|
| P1 | E not in C | Unknown customer |
| P2 | T is not a dictionary | Invalid transaction |
| P3 | S != completed | Incomplete transaction |
| P4 | O != E | Incorrect transaction owner |
| P5 | I is not a string | Invalid transaction ID |
| P6 | I.strip() is empty | Invalid transaction ID |
| P7 | I in A | Duplicate transaction |
| P8 | V is not int or float | Invalid amount |
| P9 | V is not finite | Invalid amount |
| P10 | V <= 0 | Invalid amount |
| P11 | M is not a recognised tier | Invalid tier |
| P12 | B absent and P > 0 | Initialise and append batch |
| P13 | B absent and P == 0 | Initialise empty batch list |
| P14 | B present and P > 0 | Append to existing batches |
| P15 | B present and P == 0 | Retain existing batches |

## Results

Tests executed: 15

Tests passed: 15

Tests failed: 0

## Evaluation

Symbolic path analysis was used to identify alternative
execution paths through the loyalty points function.

Concrete inputs were selected to satisfy the identified
path conditions and were executed using Python unittest.

Transaction validation, duplicate detection, membership
validation, points calculation and batch management
were included.

This was manual symbolic path analysis rather than
automated symbolic constraint solving. The analysis
models library operations using their expected results.

Execution evidence: acc04_symbolic_results.txt
