
# ACC-02 - Symbolic Execution

Author: Ahmed Gaffar (ag687)

Function: login_customer()

Tool: Python unittest

Sprint allocation: Sprint 1

## Symbolic variables

- E = email after stripping whitespace and converting to lowercase
- P = supplied password
- D = customer dictionary
- L = account locked status
- H = stored password hash
- S = stored password salt
- F = failed attempts before the current login

## Symbolic conditions

| ID | Condition |
|---|---|
| C1 | E != "" |
| C2 | P != "" |
| C3 | E exists in D |
| C4 | L == False |
| C5 | Hash(P, S) == H |
| C6 | F + 1 >= 3 |

## Symbolic execution tree

```mermaid
flowchart TD
    A[Start] --> B{C1: Email provided?}
    B -- False --> P1[P1: Missing credentials]
    B -- True --> C{C2: Password provided?}
    C -- False --> P2[P2: Missing credentials]
    C -- True --> D{C3: Email registered?}
    D -- False --> P3[P3: Invalid email or password]
    D -- True --> E{C4: Account unlocked?}
    E -- False --> P4[P4: Account locked]
    E -- True --> F{C5: Password hash matches?}
    F -- True --> P7[P7: Login successful - reset counter]
    F -- False --> G[Increment failed attempts]
    G --> H{C6: Failed attempts at least 3?}
    H -- False --> P5[P5: Incorrect password]
    H -- True --> P6[P6: Lock account]
```

## Path conditions

| Path | Path condition | Expected result |
|---|---|---|
| P1 | NOT C1 | Missing credentials |
| P2 | C1 AND NOT C2 | Missing credentials |
| P3 | C1 AND C2 AND NOT C3 | Invalid email or password |
| P4 | C1 AND C2 AND C3 AND NOT C4 | Account locked |
| P5 | C1 AND C2 AND C3 AND C4 AND NOT C5 AND NOT C6 | Incorrect password |
| P6 | C1 AND C2 AND C3 AND C4 AND NOT C5 AND C6 | Account becomes locked |
| P7 | C1 AND C2 AND C3 AND C4 AND C5 | Login successful |

## Concrete test inputs

| Path | Email | Password | Initial state |
|---|---|---|---|
| P1 | Empty | Password123! | Unlocked |
| P2 | test@example.com | Empty | Unlocked |
| P3 | unknown@example.com | Password123! | No matching account |
| P4 | test@example.com | Password123! | Locked |
| P5 | test@example.com | WrongPassword123! | F = 0 |
| P6 | test@example.com | WrongPassword123! | F = 2 |
| P7 | test@example.com | Password123! | F = 1 |

## Path calculations

For P5:

F + 1 = 0 + 1 = 1

1 < 3, so the account remains unlocked.

For P6:

F + 1 = 2 + 1 = 3

3 >= 3, so the account becomes locked.

For P7:

The password hash matches and the failed attempt
counter is reset to zero.

## Evaluation

Seven main execution paths were identified within
the login function. All seven corresponding tests passed.

The missing credentials condition was separated into
two conditions because Python uses short-circuit
evaluation.

Password hashing was treated as a matching condition
rather than symbolically evaluating the hashing algorithm.

This is manual symbolic path analysis supported by
concrete unittest executions.

Execution evidence: acc02_symbolic_results.txt
