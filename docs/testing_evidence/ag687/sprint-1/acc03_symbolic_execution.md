
# ACC-03 - Symbolic Execution

Author: Ahmed Gaffar (ag687)

Function: update_customer()

Tool: Python unittest

Sprint allocation: Sprint 1

## Symbolic variables

- E = current email after normalisation
- P = current password
- D = customer dictionary
- L = account locked status
- A = authentication result
- N = updated name after stripping whitespace
- E2 = updated email after normalisation
- T = updated phone number
- W = new password
- C = password confirmation

## Path predicates

| Predicate | Meaning |
|---|---|
| C1 | E exists in D |
| C2 | Account is not locked |
| C3 | Authentication succeeds |
| C4 | N is not empty |
| C5 | E2 matches the email format |
| C6 | E2 equals E or E2 is not in D |
| C7 | T matches the phone format |
| C8 | W or C is not None |
| C9 | W and C are both not None |
| C10 | Length of W is at least 8 |
| C11 | W contains uppercase |
| C12 | W contains lowercase |
| C13 | W contains a number |
| C14 | W contains a special character |
| C15 | W equals C |
| C16 | E2 differs from E |

## Symbolic tree

```mermaid
flowchart TD
    S[Start] --> A{C1}
    A -- False --> R1[Account not found]
    A -- True --> B{C2}
    B -- False --> R2[Account locked]
    B -- True --> C{C3}
    C -- False --> R3[Authentication failed]
    C -- True --> D{C4}
    D -- False --> R4[Invalid name]
    D -- True --> E{C5}
    E -- False --> R5[Invalid email]
    E -- True --> F{C6}
    F -- False --> R6[Duplicate email]
    F -- True --> G{C7}
    G -- False --> R7[Invalid phone]
    G -- True --> H{C8}
    H -- False --> Q[Update details]
    H -- True --> I{C9}
    I -- False --> R8[Missing password field]
    I -- True --> J{C10}
    J -- False --> R9[Short password]
    J -- True --> K{C11}
    K -- False --> R10[Missing uppercase]
    K -- True --> M{C12}
    M -- False --> R11[Missing lowercase]
    M -- True --> N{C13}
    N -- False --> R12[Missing number]
    N -- True --> O{C14}
    O -- False --> R13[Missing special character]
    O -- True --> P{C15}
    P -- False --> R14[Password mismatch]
    P -- True --> U[Update password hash and salt]
    U --> Q
    Q --> V{C16}
    V -- True --> Y[Migrate customer record]
    V -- False --> Z[Return success]
    Y --> Z
```

## Path conditions

AND represents conjunction and NOT represents
negation.

B = C1 AND C2 AND C3 AND C4 AND C5 AND C6 AND C7

K = C9 AND C10 AND C11 AND C12 AND C13 AND C14 AND C15

| Path | Path condition | Expected result |
|---|---|---|
| P1 | NOT C1 | Account not found |
| P2 | C1 AND NOT C2 | Locked account |
| P3 | C1 AND C2 AND NOT C3 | Authentication failed |
| P4 | C1-C3 AND NOT C4 | Empty name |
| P5 | C1-C4 AND NOT C5 | Invalid email |
| P6 | C1-C5 AND NOT C6 | Duplicate email |
| P7 | C1-C6 AND NOT C7 | Invalid phone |
| P8 | B AND C8 AND W != None AND C = None | Missing confirmation |
| P9 | B AND C8 AND W = None AND C != None | Missing password |
| P10 | B AND C8 AND C9 AND NOT C10 | Short password |
| P11 | B AND C8 AND C9-C10 AND NOT C11 | Missing uppercase |
| P12 | B AND C8 AND C9-C11 AND NOT C12 | Missing lowercase |
| P13 | B AND C8 AND C9-C12 AND NOT C13 | Missing number |
| P14 | B AND C8 AND C9-C13 AND NOT C14 | Missing special character |
| P15 | B AND C8 AND C9-C14 AND NOT C15 | Password mismatch |
| P16 | B AND NOT C8 AND NOT C16 | Details updated |
| P17 | B AND NOT C8 AND C16 | Email changed |
| P18 | B AND C8 AND K AND NOT C16 | Password changed |
| P19 | B AND C8 AND K AND C16 | Email and password changed |

A range such as C1-C3 means all predicates in
that range must be true.

## Concrete test inputs

The default account is test@example.com with
current password Password123!.

Valid updated details are Updated Customer,
test@example.com and 07987654321.

| Path | Input or state changed | Corresponding test |
|---|---|---|
| P1 | unknown@example.com | test_unknown_account |
| P2 | Three failed logins | test_locked_account |
| P3 | WrongPassword | test_authentication_failure |
| P4 | Empty name | test_empty_name |
| P5 | invalid | test_invalid_email |
| P6 | other@example.com already registered | test_duplicate_email |
| P7 | Phone = 123 | test_invalid_phone |
| P8 | W = NewPassword123!, C = None | test_missing_confirmation |
| P9 | W = None, C = NewPassword123! | test_confirmation_without_password |
| P10 | W = Ab1! | test_short_password |
| P11 | W = password123! | test_missing_uppercase |
| P12 | W = PASSWORD123! | test_missing_lowercase |
| P13 | W = Password! | test_missing_number |
| P14 | W = Password123 | test_missing_special_character |
| P15 | W = NewPassword123!, C = Different123! | test_password_mismatch |
| P16 | Both password fields omitted | test_successful_update |
| P17 | E2 = new@example.com, no password change | test_new_email_without_password_change |
| P18 | W = NewPassword123!, same email | test_same_email_with_password_change |
| P19 | E2 = new@example.com, W = NewPassword123! | test_email_and_password_update |

Where a new password is supplied, confirmation
matches it unless stated otherwise.

## Evaluation

All 19 symbolic test executions passed.
Sixteen tests were reused from statement testing.

The analysis covers the main validation and
successful update paths.

Authentication, regular expressions and password
character checks are treated as abstract predicates.
This is manual symbolic path analysis rather than
automated symbolic execution.

Execution evidence: acc03_symbolic_results.txt
