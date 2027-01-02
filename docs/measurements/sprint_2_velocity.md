# Sprint 2 measurements — Group 6

**Period:** 22–28 December 2026 (7 calendar days)  
**Status:** Verified end-of-sprint outcome based on the live GitHub Project 2 export and issue closure timestamps retrieved on 30 December 2026.

## 1. Scope and source data

The Sprint 2 GitHub Project iteration assigns 12 user-story issues across the four development areas. Pull request cards and later sprint issues are excluded to avoid double counting.

| Issue | User story | Points | Issue state | Closure time (UTC) |
|---|---|---:|---|---|
| [#4](https://github.com/AbhiNantharuban/co3095-smart-shopping-trolley/issues/4) | INV-04 — Stock Reservation and Availability Management | 7 | OPEN | Not closed |
| [#5](https://github.com/AbhiNantharuban/co3095-smart-shopping-trolley/issues/5) | INV-05 — Batch Expiry Tracking and Stock Rotation | 8 | OPEN | Not closed |
| [#6](https://github.com/AbhiNantharuban/co3095-smart-shopping-trolley/issues/6) | INV-06 — Intelligent Stock Availability Classification | 5 | OPEN | Not closed |
| [#24](https://github.com/AbhiNantharuban/co3095-smart-shopping-trolley/issues/24) | BPP-04 — Personalised Budget Management and Spending Alerts | 5 | CLOSED | 2026-12-28T20:50:39Z |
| [#25](https://github.com/AbhiNantharuban/co3095-smart-shopping-trolley/issues/25) | BPP-05 — Multibuy Promotion Configuration and Management | 6 | CLOSED | 2026-12-27T21:03:58Z |
| [#26](https://github.com/AbhiNantharuban/co3095-smart-shopping-trolley/issues/26) | BPP-06 — Meal Deal Eligibility and Discount Application | 8 | CLOSED | 2026-12-28T20:44:36Z |
| [#15](https://github.com/AbhiNantharuban/co3095-smart-shopping-trolley/issues/15) | CHK-04 — Itemised Receipt Generation | 5 | CLOSED | 2026-12-27T18:35:04Z |
| [#16](https://github.com/AbhiNantharuban/co3095-smart-shopping-trolley/issues/16) | CHK-05 — Returns and Refunds | 8 | CLOSED | 2026-12-27T18:35:49Z |
| [#17](https://github.com/AbhiNantharuban/co3095-smart-shopping-trolley/issues/17) | CHK-06 — Transaction History | 4 | CLOSED | 2026-12-28T22:17:41Z |
| [#33](https://github.com/AbhiNantharuban/co3095-smart-shopping-trolley/issues/33) | ACC-04 — Loyalty Points Calculation | 5 | CLOSED | 2026-12-28T05:40:17Z |
| [#34](https://github.com/AbhiNantharuban/co3095-smart-shopping-trolley/issues/34) | ACC-05 — Loyalty Points Redemption | 8 | CLOSED | 2026-12-28T16:25:44Z |
| [#35](https://github.com/AbhiNantharuban/co3095-smart-shopping-trolley/issues/35) | ACC-06 — Membership Tier Updates | 5 | CLOSED | 2026-12-28T20:46:02Z |

## 2. Burndown

![Sprint 2 burndown](sprint_2_burndown.png)

The ideal line is a linear reduction of 74 story points across seven calendar days:

**Ideal remaining at end of day d = 74 × (7 − d) / 7**, where d is the number of elapsed sprint days.

Actual remaining points = 74 − cumulative points of closed Sprint 2 issues. UTC closure times coincide with UK local time during December.

| Date | Ideal remaining | Actual remaining | Newly closed points |
|---|---:|---:|---:|
| 2026-12-22 (start) | 74.00 | 74 | 0 |
| 2026-12-22 | 63.43 | 74 | 0 |
| 2026-12-23 | 52.86 | 74 | 0 |
| 2026-12-24 | 42.29 | 74 | 0 |
| 2026-12-25 | 31.71 | 74 | 0 |
| 2026-12-26 | 21.14 | 74 | 0 |
| 2026-12-27 | 10.57 | 55 | 19 |
| 2026-12-28 | 0.00 | 20 | 35 |

The underlying series is in [sprint_2_burndown.csv](sprint_2_burndown.csv). Nineteen points closed on 27 December (`#15`, `#16`, `#25`) and a further thirty-five points closed on 28 December (`#17`, `#24`, `#26`, `#33`, `#34`, `#35`).

## 3. Velocity and delivery progress

| Member / module | Planned stories | Closed stories | Planned points | Closed points | Remaining points |
|---|---:|---:|---:|---:|---:|
| Abhinajan / Inventory | 3 | 0 | 20 | 0 | 20 |
| Delix / Basket | 3 | 3 | 19 | 19 | 0 |
| Hemanth / Checkout | 3 | 3 | 17 | 17 | 0 |
| Ahmed / Accounts | 3 | 3 | 18 | 18 | 0 |
| **Group total** | **12** | **9** | **74** | **54** | **20** |

- Verified velocity: **54 closed story points in Sprint 2**.
- Point completion: 54 ÷ 74 × 100 = **72.97%**.
- Story completion: 9 ÷ 12 × 100 = **75.00%**.
- Remaining: **20 points**, corresponding to INV-04, INV-05, and INV-06, to carry over into Sprint 3.
- Sprint-over-sprint comparison: Sprint 1 delivered **62 / 67 points (92.54%)**; Sprint 2 delivered **54 / 74 points (72.97%)**.

## 4. Interpretation and next steps

Basket, Checkout, and Accounts completed all planned Sprint 2 stories (100% of their assigned points). Inventory stories INV-04, INV-05, and INV-06 remain open and carry over 20 points into Sprint 3. Closures were again concentrated on the final two days of the sprint (27–28 December), reflecting late PR merge/closure timing rather than when development started.

## 5. Reproduction

```bash
gh project item-list 2 --owner AbhiNantharuban --limit 100 --format json
gh issue list --state all --limit 100 --json number,title,state,closedAt
```
