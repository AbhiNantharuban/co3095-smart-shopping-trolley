
# ACC-01 - Symbolic Execution

Author: Ahmed Gaffar (ag687)  
Function: register_customer()  
Tool: Python unittest  
Sprint allocation: Sprint 1

## Symbolic variables

- N = Customer name
- E = Email address
- T = Phone number
- P = Password
- C = Password confirmation
- D = Existing customer dictionary

Name, email and phone number are normalised before validation.

## Symbolic tree

```mermaid
flowchart TD
    A[Start] --> C1{Name not empty?}
    C1 -- No --> R1[Reject name]
    C1 -- Yes --> C2{Valid email?}
    C2 -- No --> R2[Reject email]
    C2 -- Yes --> C3{Unique email?}
    C3 -- No --> R3[Reject duplicate]
    C3 -- Yes --> C4{Valid phone number?}
    C4 -- No --> R4[Reject phone]
    C4 -- Yes --> C5{Password length at least 8?}
    C5 -- No --> R5[Reject short password]
    C5 -- Yes --> C6{Contains uppercase?}
    C6 -- No --> R6[Reject password]
    C6 -- Yes --> C7{Contains lowercase?}
    C7 -- No --> R7[Reject password]
    C7 -- Yes --> C8{Contains number?}
    C8 -- No --> R8[Reject password]
    C8 -- Yes --> C9{Contains special character?}
    C9 -- No --> R9[Reject password]
    C9 -- Yes --> C10{Passwords match?}
    C10 -- No --> R10[Reject confirmation]
    C10 -- Yes --> S[Create customer account]
```

## Path conditions

| Path | Condition | Expected result |
|---|---|---|
| P1 | NOT C1 | Rejected |
| P2 | C1 AND NOT C2 | Rejected |
| P3 | C1-C2 AND NOT C3 | Rejected |
| P4 | C1-C3 AND NOT C4 | Rejected |
| P5 | C1-C4 AND NOT C5 | Rejected |
| P6 | C1-C5 AND NOT C6 | Rejected |
| P7 | C1-C6 AND NOT C7 | Rejected |
| P8 | C1-C7 AND NOT C8 | Rejected |
| P9 | C1-C8 AND NOT C9 | Rejected |
| P10 | C1-C9 AND NOT C10 | Rejected |
| P11 | C1-C10 | Accepted |

C1-Cn means that all preceding conditions are true.

## Concrete test inputs

Default valid inputs:

- Name: Test Customer
- Email: test@example.com
- Phone: 07123456789
- Password: Password123!
- Confirmation: Password123!

| Path | Changed input or state |
|---|---|
| P1 | Empty name |
| P2 | Invalid email |
| P3 | Email already exists in D |
| P4 | Phone = 12345 |
| P5 | P = Ab1! |
| P6 | P = password123! |
| P7 | P = PASSWORD123! |
| P8 | P = Password! |
| P9 | P = Password123 |
| P10 | C = Different123! |
| P11 | All inputs valid |

All remaining inputs are valid. Password confirmation
matches the password except in P10.

## Constructor

The __init__() function has one unconditional path
which creates an empty customer dictionary.

## Evaluation

The 11 main registration paths were identified and
tested using concrete inputs. All 11 tests passed.

The regular expressions and password character
checks were treated as individual conditions.

This is manual symbolic path analysis rather than
automated symbolic execution.

Execution evidence: acc01_symbolic_results.txt
