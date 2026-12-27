
# ACC-02 - Concolic Testing

Author: Ahmed Gaffar (ag687)

Function: login_customer()

Tool: Python unittest

Sprint allocation: Sprint 1


## Initial concrete execution

Email: test@example.com

Password: Password123!

Account locked: False

Failed attempts: 0

The initial login was successful using the
registered email and correct password.

## Alternative path exploration

| Condition | Alternative input or state | Expected result |
|---|---|---|
| Email provided | Empty email | Rejected |
| Password provided | Empty password | Rejected |
| Registered email | unknown@example.com | Rejected |
| Account unlocked | Locked account | Rejected |
| Password matches | WrongPassword123! | Rejected, counter increases |
| Failed attempts below 3 | F = 2 before incorrect login | Account locked |
| Correct password after failures | F = 2 before correct login | Accepted, counter reset |

## Concolic execution tree

```mermaid
flowchart TD
    A[Initial concrete login] --> B{Email provided?}
    B -- No --> P1[Missing credentials]
    B -- Yes --> C{Password provided?}
    C -- No --> P2[Missing credentials]
    C -- Yes --> D{Email registered?}
    D -- No --> P3[Invalid email or password]
    D -- Yes --> E{Account unlocked?}
    E -- No --> P4[Account locked]
    E -- Yes --> F{Password matches?}
    F -- Yes --> P7[Successful login - reset counter]
    F -- No --> G[Increment failed attempts]
    G --> H{Failed attempts at least 3?}
    H -- No --> P5[Incorrect password]
    H -- Yes --> P6[Lock account]
```

## Path calculations

### Incorrect password

Initial failed attempts: F = 0

F + 1 = 0 + 1 = 1

1 < 3

The login is rejected but the account remains unlocked.

### Account locking

The previous incorrect-password path is used
to explore the alternative threshold condition.

Two failed attempts are made before the next login.

F + 1 = 2 + 1 = 3

3 >= 3

The account becomes locked.

### Successful login after failed attempts

Initial failed attempts: F = 2

The correct password is supplied.

The login succeeds and F is reset to 0.

## Evaluation

The successful login was used as the starting
point for exploring alternative execution paths.

Each alternative was explored by changing the
relevant input or account state while keeping
the preceding path conditions satisfied.

All eight concolic tests passed.

This is manual concolic path exploration rather
than automated constraint solving.

Execution evidence: acc02_concolic_results.txt
