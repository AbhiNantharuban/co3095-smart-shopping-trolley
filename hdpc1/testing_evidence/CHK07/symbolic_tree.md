# CHK-07 Payment Cancellation - Testing Evidence

## Symbolic Execution Tree

```
( / = yes     \ = no )

[TXN missing?]
 /   \
P1    [wrong shopper?]
       /   \
      P2    [already cancelled?]
             /   \
            P3    [completed?]
                   /   \
                  P4    [not pending?]
                         /   \
                        P5    [M < 0?]
                               /   \
                              P6    [M > 5?]
                                     /   \
                                    P7    [no reason?]
                                           /   \
                                          P8    [gift card?]
                                                 /   \
                                  [card missing?]    P11
                                       /   \
                                      P9   P10

M = minutes since payment
```

## Path Table

| Path | Path condition | Test input | Expected output |
|---|---|---|---|
| P1 | TXN not in transactions | "TXN-9" | Transaction not found |
| P2 | shopper not the same | shopper = "S2" | Only the shopper can cancel |
| P3 | status = cancelled | TXN-4 | Already cancelled |
| P4 | status = completed | TXN-3 | Completed cannot be cancelled |
| P5 | status not pending | TXN-5 (failed) | Only pending can be cancelled |
| P6 | M < 0 | minutes = -3 | Invalid time |
| P7 | M > 5 | minutes = 10 | 5 minute window passed |
| P8 | reason empty | reason = None | Reason required |
| P9 | gift card and card missing | gift_cards = None | Gift card not found |
| P10 | gift card and card found | TXN-2 | Cancelled, balance 5 -> 9 |
| P11 | not a gift card | TXN-1 (card) | Cancelled, refund 10 |

## Results
- 69 tests for CHK-07 (EP 15, BVA 10, random 3, branch 18, symbolic 11, concolic 12)
- All tests passed, 100% statement and branch coverage on cancellation.py
- Concolic run table is in test_chk07_cancel_concolic.py