
# ACC-03 - Concolic Testing

Author: Ahmed Gaffar (ag687)

Function: update_customer()

Tool: Python unittest

Sprint allocation: Sprint 1

## Initial concrete execution

An existing unlocked customer account was used
with the following inputs:

- Current email: test@example.com
- Current password: Password123!
- Updated name: Updated Customer
- Updated email: test@example.com
- Updated phone: 07987654321
- New password: NewPassword123!
- Confirmation: NewPassword123!

The initial execution returned a successful
customer information update.

## Initial path condition

Using the predicates defined in
acc03_symbolic_execution.md:

C1 AND C2 AND C3 AND C4 AND C5 AND C6 AND C7
AND C8 AND C9 AND C10 AND C11 AND C12 AND C13
AND C14 AND C15 AND NOT C16

## Concolic exploration tree

```mermaid
flowchart TD
    A[Initial concrete inputs] --> B[Successful password update]
    B --> C[Negate selected path condition]
    C --> D[Account and authentication]
    C --> E[Customer details]
    C --> F[Password validation]
    C --> G[Optional update paths]
    D --> D1[Unknown account]
    D --> D2[Locked account]
    D --> D3[Incorrect password]
    E --> E1[Empty name]
    E --> E2[Invalid email]
    E --> E3[Duplicate email]
    E --> E4[Invalid phone]
    F --> F1[Missing password fields]
    F --> F2[Short password]
    F --> F3[Missing character types]
    F --> F4[Password mismatch]
    G --> G1[No password change]
    G --> G2[Email change]
    G --> G3[Email change without password change]
```

## Alternative path exploration

Each alternative starts with a fresh account.
The relevant input or account state is changed
while preceding path conditions remain satisfied.

| Negated condition | Alternative input | Expected result |
|---|---|---|
| C1 | unknown@example.com | Rejected |
| C2 | Three failed logins | Rejected |
| C3 | WrongPassword | Rejected |
| C4 | Empty name | Rejected |
| C5 | invalid | Rejected |
| C6 | Existing alternative email | Rejected |
| C7 | Phone = 123 | Rejected |
| C9 | Confirmation = None | Rejected |
| C9 | New password = None | Rejected |
| C10 | Abcd12! | Rejected |
| C11 | newpassword123! | Rejected |
| C12 | NEWPASSWORD123! | Rejected |
| C13 | NewPassword! | Rejected |
| C14 | NewPassword123 | Rejected |
| C15 | Different123! as confirmation | Rejected |
| C8 | Both password fields = None | Accepted |
| NOT C16 | new@example.com | Accepted |
| C8 and NOT C16 | New email and no password change | Accepted |

For the password character tests, confirmation
is changed alongside the new password.

## Path calculations

Password length:

Initial password length = 15

Required length >= 8

Negated constraint: length < 8

Alternative password: Abcd12!

Length = 7, so the update is rejected.

Account status:

Initial failed attempts = 0

Three incorrect login attempts set locked to True.

Negating the unlocked condition therefore rejects
the update before validating the new details.

Optional password change:

W != None OR C != None

Negated condition:

W = None AND C = None

This skips password validation and allows the
customer details to be updated.

## Evaluation

All 19 concolic tests passed.

The initial successful execution was used to
derive alternative inputs and account states.

Execution evidence: acc03_concolic_results.txt
