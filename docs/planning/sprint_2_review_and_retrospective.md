cat << 'EOF' > docs/planning/sprint_2_review_and_retrospective.md

# Sprint 2 Review and Retrospective**Project:** Smart Shopping Trolley — Group 6  
**Sprint:** 22–28 December 2026  
**Record updated:** 30 December 2026, based on the live GitHub Project 2 export and issue closure timestamps  
**Status:** Verified end-of-sprint delivery outcome. Individual retrospective reflections should be confirmed and finalised by each member.

## 1. Sprint review

### Sprint objective

Implement and test the next three planned user stories (04–06) in each of the four development areas: inventory, basket/pricing, checkout/payments, and customer accounts. Record results, testing evidence, and Sprint 2 measurements in the shared repository, while continuing to track progress on the GitHub Project board.

### Delivery progress

| Member | Stories in scope | Status (verified) | Planned points | Closed points |
|---|---|---|---:|---:|
| Abhinajan Nantharuban | INV-04, INV-05, INV-06 | All three issues open (INV-04 PR #63 under review) | 20 | 0 |
| Delix Chacko | BPP-04, BPP-05, BPP-06 | All three issues closed | 19 | 19 |
| Hemanth | CHK-04, CHK-05, CHK-06 | All three issues closed | 17 | 17 |
| Ahmed Gaffar | ACC-04, ACC-05, ACC-06 | All three issues closed | 18 | 18 |
| **Total** | **12 original user-story issues** | **9 closed (verified), 3 carry-over** | **74** | **54** |

The verified outcome is **75.00% of planned issues** (9/12) and **72.97% of estimated points** (54/74) closed. Verified sprint velocity is **54 points**, with **20 points remaining** to carry over into Sprint 3. See [Sprint 2 velocity and burndown](../measurements/sprint_2_velocity.md). Compared to Sprint 1 (62/67 points, 92.54%), Sprint 2 took on 7 additional planned points (74 vs 67). Pull request cards are excluded from the story count, and issue closure is used as a proxy for completion.

### Delivered functionality and quality evidence

- **Basket and pricing:** BPP-04 (personalised budget management and spending alerts), BPP-05 (multibuy promotion configuration and management), and BPP-06 (meal deal eligibility and discount application) are all closed (`#24`, `#25`, `#26`). Saved testing evidence and documentation should be confirmed under `docs/testing_evidence/dc459/`.
- **Checkout:** CHK-04 (itemised receipt generation), CHK-05 (returns and refunds), and CHK-06 (transaction history) are all closed (`#15`, `#16`, `#17`). Verify that Sprint 1 follow-up validation (unusual payment amounts and malformed expiry dates) and Sprint 2 evidence are recorded under `docs/testing_evidence/hdpc1/`.
- **Accounts:** ACC-04 (loyalty points calculation), ACC-05 (loyalty points redemption), and ACC-06 (membership tier updates) are all closed (`#33`, `#34`, `#35`). Confirm that all associated testing evidence is saved under `docs/testing_evidence/ag687/`.
- **Inventory:** INV-04 (stock reservation and availability management, `#4`), INV-05 (batch expiry tracking and stock rotation, `#5`), and INV-06 (intelligent stock availability classification, `#6`) remain open in the Sprint 2 snapshot. PR `#63` for INV-04 is open with comprehensive black-box and white-box test suites and evidence filed under `docs/testing_evidence/an414/sprint-2/`, awaiting final merge.

### Outstanding work and risks

- **Inventory carry-over (20 points):** Complete review/merge of PR `#63` (INV-04) and finish implementation, testing, and PRs for INV-05 and INV-06 in Sprint 3.
- **Late closure clustering:** As in Sprint 1, all closed Sprint 2 issues were closed in the final two days of the sprint (19 points on 27 December, 35 points on 28 December), reflecting late PR merge/closure timing.
- **Branch management:** Ensure measurement and planning documentation commits are kept cleanly separated from feature branches (e.g. `feature/bpp-07-discount-vouchers`).
- **Integration and regression verification:** Validate cross-module interfaces between inventory, basket/pricing, accounts, and checkout before final submission.

## 2. Retrospective

*(Note: Draft entries below reflect verified GitHub activity. Each member should add or confirm their own reflections before final submission.)*

### Abhinajan — inventory

- **Completed:** Implementation and full testing evidence for INV-04 submitted via open PR `#63`; INV-05 and INV-06 remain open.
- **What went well:** *(To confirm)* Thorough black-box (EP, BVA, Category Partition, seeded Random Testing) and white-box (branch, concolic, etc.) suites prepared with organised evidence under `docs/testing_evidence/an414/sprint-2/`.
- **Challenges:** *(To confirm)* Time pressure left INV-04, INV-05, and INV-06 unmerged at the Sprint 2 cutoff.
- **Improvement for Sprint 3:** *(To confirm)* Prioritise merging PR `#63` early and start INV-05/INV-06 alongside Sprint 3 tasks.
- **Carry-over:** INV-04 (7 pts), INV-05 (8 pts), and INV-06 (5 pts) — 20 points total.

### Delix — basket and pricing

- **Completed:** BPP-04, BPP-05, and BPP-06 all closed (19/19 points).
- **What went well:** *(To confirm)* All planned Sprint 2 basket and pricing stories closed on schedule, including budget management, multibuy promotions, and meal deals.
- **Challenges:** *(To confirm)* Setting up GitHub CLI authentication for Sprint 2 metrics extraction and managing feature-branch upstream tracking (`feature/bpp-07-discount-vouchers`).
- **Improvement for Sprint 3:** *(To confirm)* Keep docs/measurements commits separate from active feature branches and continue saving evidence incrementally.
- **Carry-over:** No Sprint 2 basket/pricing stories remain open. Work has already started on Sprint 3 (`BPP-07` discount vouchers).

### Hemanth — checkout

- **Completed:** CHK-04, CHK-05, and CHK-06 all closed (17/17 points).
- **What went well:** *(To confirm)* All three planned checkout stories closed by 28 December.
- **Challenges:** *(To confirm)* Confirm whether any testing or branch-sync challenges occurred.
- **Improvement for Sprint 3:** *(To confirm)* Open PRs earlier in the sprint to reduce end-of-sprint closure clustering.
- **Carry-over:** No Sprint 2 checkout stories remain open.

### Ahmed — accounts

- **Completed:** ACC-04, ACC-05, and ACC-06 all closed (18/18 points).
- **What went well:** *(To confirm)* Strong recovery from Sprint 1 carry-over—all three Sprint 2 loyalty and membership tier stories closed on time.
- **Challenges:** *(To confirm)* Confirm whether any testing or board-tracking challenges occurred.
- **Improvement for Sprint 3:** *(To confirm)* Maintain steady progress and ensure testing evidence is committed promptly with each PR.
- **Carry-over:** No Sprint 2 accounts stories remain open.

## 3. Proposed improvement actions for Sprint 3

| Improvement | Proposed responsibility | Check |
|---|---|---|
| Merge PR `#63` (INV-04) and agree a realistic Sprint 3 schedule for INV-05 and INV-06. | Abhinajan and reviewers | Start of Sprint 3 |
| Open PRs incrementally during the sprint instead of clustering merges on the final two days. | Each developer | Mid-sprint check |
| Keep shared docs/measurements commits separate from feature branches. | Each developer | Before committing |
| Complete cross-module integration tests across inventory, basket, accounts, and checkout. | Whole team | During Sprint 3 |
| Add individual retrospective reflections to finalise this document. | Each member | Start of Sprint 3 |

## 4. Evidence and finalisation

- GitHub Project: https://github.com/users/AbhiNantharuban/projects/2
- Planning Poker estimates: [planning_poker_estimates.csv](planning_poker_estimates.csv)
- Burndown and velocity: [sprint_2_velocity.md](../measurements/sprint_2_velocity.md)
- Testing evidence: `docs/testing_evidence/`
- Open PR at snapshot: `#63` (INV-04 — `inv-04-stock-reservations`).

Once all four members confirm their reflections, commit and push this file to `docs/planning/`.
