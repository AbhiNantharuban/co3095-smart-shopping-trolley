# Sprint 1 measurements — Group 6

**Period:** 15–21 December 2026 (7 calendar days)  
**Status:** Reported end-of-sprint outcome based on the 23:03 GMT GitHub export and subsequent group-owner report that ACC-01 and ACC-02 closed at 23:35 GMT on 21 December. Assumes no additional closure before midnight; confirm against GitHub at the cutoff.

## 1. Scope and source data

The Sprint 1 GitHub Project iteration assigns 12 original user-story issues to the four development areas. Pull request cards and later sprint issues are excluded to avoid double counting. The 67-point baseline is reconstructed from the reconciled Planning Poker estimates and confirmed GitHub Project fields. The sprint started on 15 December; the Planning Poker export records original estimation activity on 16 December. Therefore this is a fixed-scope reconstruction, not a claim that 67 points had already been formally recorded on 15 December.

| Issue | User story | Points | Issue state | Closure time (UTC) / source |
|---|---|---:|---|---|
| [#1](https://github.com/AbhiNantharuban/co3095-smart-shopping-trolley/issues/1) | INV-01 — Product Registration and Validation | 6 | CLOSED | 2026-12-21T04:26:32Z |
| [#2](https://github.com/AbhiNantharuban/co3095-smart-shopping-trolley/issues/2) | INV-02 — Controlled Product information Updates | 5 | CLOSED | 2026-12-21T04:42:19Z |
| [#3](https://github.com/AbhiNantharuban/co3095-smart-shopping-trolley/issues/3) | INV-03 — Stock Replenishment and Capacity Validation | 7 | CLOSED | 2026-12-21T18:48:47Z |
| [#11](https://github.com/AbhiNantharuban/co3095-smart-shopping-trolley/issues/11) | BPP-01 — Basket Management and Product Scanning | 5 | CLOSED | 2026-12-21T01:22:48Z |
| [#22](https://github.com/AbhiNantharuban/co3095-smart-shopping-trolley/issues/22) | BPP-02 — Basket Modification and Automatic Recalculation | 6 | CLOSED | 2026-12-21T21:36:19Z |
| [#23](https://github.com/AbhiNantharuban/co3095-smart-shopping-trolley/issues/23) | BPP-03 — Dynamic Pricing and Weight-Based Calculations | 7 | CLOSED | 2026-12-21T22:26:37Z |
| [#12](https://github.com/AbhiNantharuban/co3095-smart-shopping-trolley/issues/12) | CHK-01 — Checkout from Trolley | 7 | CLOSED | 2026-12-20T18:49:11Z |
| [#13](https://github.com/AbhiNantharuban/co3095-smart-shopping-trolley/issues/13) | CHK-02 — Card Payment Validation | 5 | CLOSED | 2026-12-20T18:48:31Z |
| [#14](https://github.com/AbhiNantharuban/co3095-smart-shopping-trolley/issues/14) | CHK-03 — Payment Method Selection | 4 | CLOSED | 2026-12-21T18:40:11Z |
| [#30](https://github.com/AbhiNantharuban/co3095-smart-shopping-trolley/issues/30) | ACC-01 — Customer Account Registration | 5 | CLOSED (reported) | 2026-12-21 23:35 GMT (group-owner report) |
| [#31](https://github.com/AbhiNantharuban/co3095-smart-shopping-trolley/issues/31) | ACC-02 — Login and Failed Attempt Management | 5 | CLOSED (reported) | 2026-12-21 23:35 GMT (group-owner report) |
| [#32](https://github.com/AbhiNantharuban/co3095-smart-shopping-trolley/issues/32) | ACC-03 — Customer Information and Password Updates | 5 | OPEN / intended carry-over | Not closed in available records |


## 2. Burndown

![Sprint 1 burndown](sprint_1_burndown.png)

The ideal line is a linear reduction of 67 story points across seven calendar days:

**Ideal remaining at end of day d = 67 × (7 − d) / 7**, where d is the number of elapsed sprint days.

Actual remaining points = 67 − cumulative points of closed Sprint 1 issues. UTC closure times coincide with UK local time during December. Days before the first issue closure retain the reconstructed baseline; the final actual row includes the reported 23:35 closures and assumes no further closures before the cutoff. The final ideal value of zero is the planned end-of-sprint target.

| Date | Ideal remaining | Actual remaining | Newly closed points |
|---|---:|---:|---:|
| 2026-12-15 (start) | 67.00 | 67 | 0 |
| 2026-12-15 | 57.43 | 67 | 0 |
| 2026-12-16 | 47.86 | 67 | 0 |
| 2026-12-17 | 38.29 | 67 | 0 |
| 2026-12-18 | 28.71 | 67 | 0 |
| 2026-12-19 | 19.14 | 67 | 0 |
| 2026-12-20 | 9.57 | 55 | 12 |
| 2026-12-21 (reported) | 0.00 | 5 | 50 |


The underlying series is in [sprint_1_burndown.csv](sprint_1_burndown.csv). Twelve points closed on 20 December and a further fifty by the reported 23:35 status on 21 December. The concentration of closures at the end suggests a late completion pattern; it does not establish when development effort occurred.

## 3. Velocity and delivery progress

| Member / module | Planned stories | Closed stories | Planned points | Closed points | Remaining points |
|---|---:|---:|---:|---:|---:|
| Abhinajan / Inventory | 3 | 3 | 18 | 18 | 0 |
| Delix / Basket | 3 | 3 | 18 | 18 | 0 |
| Hemanth / Checkout | 3 | 3 | 16 | 16 | 0 |
| Ahmed / Accounts | 3 | 2 (reported) | 15 | 10 | 5 |
| **Group total** | **12** | **11** | **67** | **62** | **5** |

- Reported velocity: **62 closed story points in Sprint 1**.
- Point completion: 62 ÷ 67 × 100 = **92.54%**.
- Story completion: 11 ÷ 12 × 100 = **91.67%**.
- Remaining: **5 points**, corresponding to ACC-03, intended for Sprint 2 carry-over.
- The planned/actual point shortfall is **5 points** at the reported status.

## 4. Interpretation and next steps

The chart shows recorded delivery below the ideal trajectory, with issue closures concentrated on the final two days. The inventory, basket and checkout stories are verified closed. ACC-01 and ACC-02 are reported closed at 23:35, and ACC-03 is intended to carry over. Issue closure is used as a proxy for delivery and does not alone establish that every acceptance criterion, integration check or quality requirement has passed. Review outstanding technical risks and confirm any carry-over with the team at sprint close, rather than counting planned work as complete. Refresh the final measurements at or after the sprint cutoff using the actual closure timestamps. Verify the two reported closure timestamps and confirm the carry-over after the cutoff before using velocity as a confirmed measure.

## 5. Reproduction

Sources: the original Planning Poker export, reconciled points in `docs/planning/planning_poker_estimates.csv`, GitHub Project 2 iteration and point fields, and GitHub's issue status/closure timestamps retrieved on 21 December 2026, and the subsequent group-owner report for ACC-01 and ACC-02 (23:35 GMT, minute precision). No development hours or cost assumptions are used.

```bash
gh project item-list 2 --owner AbhiNantharuban --limit 100 --format json
gh issue list --state all --limit 100 --json number,title,state,closedAt
```
