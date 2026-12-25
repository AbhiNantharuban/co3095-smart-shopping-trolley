# BPP-04 - Concolic Testing

Author: Delix (dc459)
Function: BudgetManager.set_budget(), BudgetManager.remove_budget(), BudgetManager.calculate_status()
Tools: unittest and coverage.py

## Initial concrete execution

- Set budget: amount = £100.00 → Accepted (budget = £100.00)
- Basket total: £50.00, discount = £0.00 → Status: OK (£50.00 remaining)
- Discount recalculation: £90.00 (WARNING) with £15.00 discount → £75.00 (OK)

## Alternative path exploration

| Condition | Alternative input | Expected result |
|---|---|---|
| budget > 0 | budget = 0.00 | Rejected (existing preserved) |
| budget > 0 | budget = -1.00 | Rejected (existing preserved) |
| total < 80% budget | total = 79.99 | OK |
| total >= 80% budget | total = 80.00 | WARNING |
| total < 100% budget | total = 99.99 | WARNING |
| total == 100% budget | total = 100.00 | REACHED |
| total > 100% budget | total = 100.01 | EXCEEDED |

## Constraint negation calculation

Original constraint (budget): B > 0
Negated constraint: B <= 0
First invalid budget boundary: 0.00

Original constraint (warning threshold): T >= 0.80 * B
Negated constraint: T < 0.80 * B
Boundary pair for B = £100.00: £79.99 (OK) vs £80.00 (WARNING)

## Results

- Test methods passed: 30/30
- Budget statement & branch coverage: 100% (65 stmts, 0 miss, 28 branches, 0 partial)

The tests use manual concolic path exploration.
Alternative inputs are derived from concrete executions
and selected path constraints.

Full branch coverage does not establish exhaustive path
coverage or prove the absence of defects.