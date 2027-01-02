# INV-04 - Symbolic Execution

Author: Abhinajan (an414)

## Functions analysed

- `_get_product()`
- `_validate_reservation_request()`
- `_batch_availability()`
- `get_available_stock()`
- `reserve_stock()`
- `release_stock()`

Supporting operations include `get_batches()`, `get_reservation()`,
`_record_reservation()` and `StockReservation.quantity`.

## Symbolic variables

- Q = requested reservation or release quantity
- S = batch stock quantity
- R = reserved quantity
- D = damaged quantity
- A = available sellable stock
- E = batch expiry date
- T = current date

## Reservation symbolic tree

```mermaid
flowchart TD
    A[Start reservation] --> B{Valid product and trolley?}
    B -- No --> X[Reject]
    B -- Yes --> C{Q positive integer?}
    C -- No --> X
    C -- Yes --> D{Product active?}
    D -- No --> X
    D -- Yes --> E[Calculate eligible batch availability]
    E --> F{More batches needed?}
    F -- Yes --> G[Allocate available quantity]
    G --> F
    F -- No --> H{Remaining quantity greater than zero?}
    H -- Yes --> X
    H -- No --> I[Save reservation]
```

## Release symbolic tree

```mermaid
flowchart TD
    A[Start release] --> B{Valid request?}
    B -- No --> X[Reject]
    B -- Yes --> C{Reservation exists and Q <= R?}
    C -- No --> X
    C -- Yes --> D{Reserved batch exists?}
    D -- No --> X
    D -- Yes --> E{Batch reservation consistent?}
    E -- No --> X
    E -- Yes --> F[Release allocated quantity]
    F --> G{Remaining quantity zero?}
    G -- No --> D
    G -- Yes --> H[Save updated reservation]
```

## Derived path conditions

The test fixture contains two eligible batches of five units,
giving total available stock A = 10.

| Path | Constraint | Concrete input | Expected result |
|---|---|---|---|
| SE01 | Q <= 0 | 0 | Reject |
| SE02 | 0 < Q <= A | 1 | Accept |
| SE03 | Q = A | 10 | Accept |
| SE04 | Q > A | 11 | Reject |
| SE05 | Invalid product identifier | 123 | Reject |
| SE06 | Product does not exist | Unknown barcode | Reject |
| SE07 | Invalid trolley identifier | T@001 | Reject |
| SE08 | Product inactive | Active = False | Reject |
| SE09 | Q > first batch availability | 7 | Allocate across two batches |
| SE10 | Q <= 0 | Release 0 | Reject |
| SE11 | 0 < Q < R | Release 1 from 5 | Remaining reservation = 4 |
| SE12 | Q = R | Release 5 from 5 | Reservation removed |
| SE13 | Q > R | Release 6 from 5 | Reject |

## Batch availability calculations

For eligible batches:

A = max(0, S - R - D)

For expired batches or batches missing a required expiry date:

A = 0

| S | R | D | Expiry | Expected A |
|---|---|---|---|---|
| 5 | 2 | 1 | Today | 2 |
| 5 | 5 | 0 | Today | 0 |
| 5 | 4 | 2 | Today | 0 |
| 5 | 0 | 0 | Yesterday | 0 |
| 5 | 0 | 0 | Missing required date | 0 |

The third case is a defensive test using a modified batch object,
rather than a valid inventory state.

## Allocation calculation

For a reservation of seven units:

- First batch: min(7, 5) = 5
- Remaining quantity: 7 - 5 = 2
- Second batch: min(2, 5) = 2
- Final remaining quantity: 2 - 2 = 0

The reservation succeeds because the complete quantity is allocated.

## Supporting function behaviour

- `get_batches()` retrieves batches matching the product barcode.
- `get_reservation()` retrieves the reservation for a product and trolley.
- `StockReservation.quantity` sums the allocated quantities.
- `_record_reservation()` updates product and batch reservation totals.
- A reservation reduced to zero is removed from the catalogue.

## Results and limitations

- Symbolic test methods passed: 5/5.
- Execution time: 0.002 seconds.
- Rejected quantity requests preserved existing batch records.
- Evidence: `inv04_symbolic_results.txt`.

The analysis uses manual symbolic path derivation rather
than a automated symbolic execution engine. The diagrams group
related decisions, and the symbolic test suite covers selected
paths rather than exhaustive paths through every helper function.