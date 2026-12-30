
# ACC-01 - Concolic Testing

Author: Ahmed Gaffar (ag687)  
Function: register_customer()  
Tool: Python unittest  
Sprint allocation: Sprint 1

## Initial concrete execution

The initial registration uses the following valid inputs:

- Name = Test Customer
- Email = test@example.com
- Phone = 07123456789
- Password = Password123!
- Confirmation = Password123!

The registration is successful and a customer account
is created.

## Alternative path exploration

Each validation condition is negated while keeping
the preceding conditions true.

| Condition | Alternative input or state | Expected result |
|---|---|---|
| Non-empty name | Empty name | Rejected |
| Valid email | Invalid email format | Rejected |
| Unique email | Existing email address | Rejected |
| Valid phone | 12345 | Rejected |
| Password length >= 8 | Ab1! | Rejected |
| Contains uppercase | password123! | Rejected |
| Contains lowercase | PASSWORD123! | Rejected |
| Contains number | Password! | Rejected |
| Contains special character | Password123 | Rejected |
| Matching passwords | Different confirmation | Rejected |

## Concolic execution tree

```mermaid
flowchart TD
    A[Initial valid inputs] --> B[Successful registration]
    B --> C[Negate individual path conditions]
    C --> D[Invalid name]
    C --> E[Invalid email]
    C --> F[Duplicate email]
    C --> G[Invalid phone]
    C --> H[Short password]
    C --> I[Missing uppercase]
    C --> J[Missing lowercase]
    C --> K[Missing number]
    C --> L[Missing special character]
    C --> M[Password mismatch]
    D --> R[Registration rejected]
    E --> R
    F --> R
    G --> R
    H --> R
    I --> R
    J --> R
    K --> R
    L --> R
    M --> R
```

## Path calculations

Password length:

- Initial length: 12
- Successful condition: length >= 8
- Negated condition: length < 8
- Alternative password: Ab1!
- Alternative length: 4

Email uniqueness:

- Initial condition: E not in D
- Negated condition: E in D
- Alternative state: Register the same email twice

Password confirmation:

- Initial condition: P = C
- Negated condition: P != C
- Alternative confirmation: Different123!

## Constructor

The constructor has no conditions to negate.
Its single execution path creates an empty dictionary.

## Evaluation

The successful registration provides a starting point
for exploring alternative paths.

Each validation condition is tested by changing the
relevant input or account state.

This is manual concolic path exploration rather than
automated constraint solving. The tree summarises
the alternative paths explored.

Execution evidence: acc01_concolic_results.txt
