
# ACC-04 - Concolic Testing

Author: Ahmed Gaffar (ag687)

Function: award_points()

Sprint allocation: Sprint 2

Method: Manual concolic path exploration with Python unittest

## Initial Concrete Execution

Customer email: test@example.com

Transaction ID: TXN-001

Transaction status: completed

Transaction owner: test@example.com

Transaction amount: 25

Membership tier: Bronze

Initial points balance: 0

Initial transaction history: Empty

Expected result: (True, 25)

Calculated points:

25 * 1 = 25 points

## Initial Path Conditions

- Customer account exists
- Transaction is a dictionary
- Transaction status is completed
- Transaction owner matches customer
- Transaction ID is a string
- Transaction ID is not empty
- Transaction ID has not already been awarded
- Transaction amount has a valid numeric type
- Transaction amount is finite
- Transaction amount is greater than zero
- Membership tier is valid
- Points batch does not already exist
- Calculated points are greater than zero

## Concolic Execution Tree

```text
Initial successful execution
 |
 |-- Negate customer existence
 |   Return unknown customer
 |
 |-- Negate transaction type
 |   Return invalid transaction
 |
 |-- Negate completed status
 |   Return incomplete transaction
 |
 |-- Negate transaction ownership
 |   Return incorrect owner
 |
 |-- Negate transaction ID type
 |   Return invalid transaction ID
 |
 |-- Negate non-empty transaction ID
 |   Return invalid transaction ID
 |
 |-- Negate transaction uniqueness
 |   Return duplicate transaction
 |
 |-- Negate numeric amount
 |   Return invalid amount
 |
 |-- Negate finite amount
 |   Return invalid amount
 |
 |-- Negate positive amount
 |   Return invalid amount
 |
 |-- Negate valid membership tier
 |   Return invalid membership tier
 |
 |-- Negate missing batch condition
 |   Append to existing batch list
 |
 |-- Negate positive points condition
 |   Award zero points
 |
 |-- Existing batch with zero points
     Retain existing batch list
```

## Alternative Concrete Inputs

All earlier validation conditions remain satisfied
when exploring each alternative path.

| Test | Modified input or state | Expected result |
|---|---|---|
| C1 | Initial valid transaction | Award 25 points |
| C2 | Unknown customer email | Reject |
| C3 | Transaction = None | Reject |
| C4 | Status = pending | Reject |
| C5 | Different transaction owner | Reject |
| C6 | Transaction ID = 123 | Reject |
| C7 | Transaction ID = empty string | Reject |
| C8 | Previously awarded transaction ID | Reject |
| C9 | Amount = string "25" | Reject |
| C10 | Amount = infinity | Reject |
| C11 | Amount = 0 | Reject |
| C12 | Tier = Invalid | Reject |
| C13 | Existing empty batch list | Award 25 points |
| C14 | Amount = 0.50, Bronze tier | Award zero points |
| C15 | Existing batch list, amount = 0.50 | Award zero points |

## Results

Tests executed: 15

Tests passed: 15

Tests failed: 0

## Evaluation

A successful transaction was selected as the initial
concrete execution.

Alternative paths were explored by negating individual
path conditions and selecting suitable concrete inputs
or modifying the initial account state.

All fifteen tests passed.

This approach combined concrete execution with manual
symbolic reasoning. An automated concolic engine or
constraint solver was not used.

Execution evidence: acc04_concolic_results.txt
