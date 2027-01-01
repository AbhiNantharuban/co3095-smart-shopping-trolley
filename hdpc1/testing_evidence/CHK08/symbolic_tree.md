# CHK-08 Age-Restricted Item Verification - Testing Evidence

## Symbolic Execution Tree

```
( / = yes     \ = no )

[no restricted items?]
 /   \
P1    [staff approved?]
       /   \
      P2    [DOB missing?]
             /   \
            P3    [bad format?]
                   /   \
                  P4    [age < 0?]
                         /   \
                        P5    [age < 16?]
                               /   \
                              P6    [age < 18?]
                                     /   \
                                    P7    P8

DOB = date of birth
```

## Path Table

| Path | Path condition | Test input | Expected output |
|---|---|---|---|
| P1 | no restricted items in trolley | only bread | Passed, no restricted items |
| P2 | restricted and staff approved | age 12, staff = True | Passed, approved by staff |
| P3 | DOB is None or "" | DOB = None | Staff approval needed |
| P4 | DOB not YYYY-MM-DD | "15/06/2009" | Wrong date format |
| P5 | age < 0 | DOB = 2030 | DOB in the future |
| P6 | age < 16 | age 15, full trolley | All 4 restricted items blocked |
| P7 | 16 <= age < 18, 18+ item in trolley | age 17, beer + Red Bull | Beer blocked, Red Bull allowed |
| P8 | age >= 18 | age 30 | Passed, age verified |

## Results
- 66 tests for CHK-08 (EP 15, BVA 10, random 3, branch 18, symbolic 8, concolic 12)
- All tests passed, 100% statement and branch coverage on age_check.py
- Concolic run table is in test_chk08_age_concolic.py