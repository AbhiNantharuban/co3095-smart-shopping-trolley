# CHK-09 Daily Sales Report - Testing Evidence

## Symbolic Execution Tree

```
( / = yes     \ = no )

[date missing?]
 /   \
P1    [bad format?]
       /   \
      P2    [date > today?]
             /   \
            P3    [no transactions?]
                   /   \
                  P4    [no previous total?]
                         /   \
                        P5    [net > prev?]
                               /   \
                              P6    [net < prev?]
                                     /   \
                                    P7    P8

net = net revenue, prev = previous day total
```

## Path Table

| Path | Path condition | Test input | Expected output |
|---|---|---|---|
| P1 | date is None or "" | date = None | Report date is required |
| P2 | date not YYYY-MM-DD | "01/01/2027" | Wrong date format |
| P3 | date > today | "2027-02-01" | Date in the future |
| P4 | no paid transactions that day | "2026-12-25" | No transactions for this day |
| P5 | all checks pass, no previous total | prev = None | Report, compared = "no data" |
| P6 | all checks pass, net > prev | prev = 20 | Report, compared = "up" |
| P7 | all checks pass, net < prev | prev = 30 | Report, compared = "down" |
| P8 | all checks pass, net = prev | prev = 26 | Report, compared = "same" |

## Results
- 69 tests for CHK-09 (EP 16, BVA 10, random 3, branch 20, symbolic 8, concolic 12)
- All tests passed, 100% statement and branch coverage on sales_report.py
- Concolic run table is in test_chk09_report_concolic.py