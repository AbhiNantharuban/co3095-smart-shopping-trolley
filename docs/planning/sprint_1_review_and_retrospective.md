# Sprint 1 Review and Retrospective

**Project:** Smart Shopping Trolley — Group 6  
**Sprint:** 15–21 December 2026  
**Record updated:** Reported status on 21 December 2026 at 23:35 GMT, following the earlier GitHub snapshot  
**Status:** Reported end-of-sprint outcome, assuming no further closure before midnight; confirm GitHub closure timestamps. Retrospective feedback has been received from all four members.

## 1. Sprint review

### Sprint objective

Implement and test the first three planned user stories in each of the four development areas: inventory, basket/pricing, checkout/payments, and customer accounts. Record results and testing evidence in the shared repository and use the GitHub Project board to track delivery.

### Delivery progress

| Member | Stories in scope | Status (verified or reported) | Planned points | Closed points |
|---|---|---|---:|---:|
| Abhinajan Nantharuban | INV-01, INV-02, INV-03 | All three issues closed | 18 | 18 |
| Delix Chacko | BPP-01, BPP-02, BPP-03 | All three issues closed | 18 | 18 |
| Hemanth | CHK-01, CHK-02, CHK-03 | All three issues closed | 16 | 16 |
| Ahmed Gaffar | ACC-01, ACC-02, ACC-03 | ACC-01 and ACC-02 reported closed at 23:35; ACC-03 carry-over | 15 | 10 |
| **Total** | **12 original user-story issues** | **11 closed (9 verified, 2 reported), 1 carry-over** | **67** | **62** |

The reported outcome is 91.67% of planned issues and 92.54% of estimated points closed. Reported sprint velocity is 62 points, with 5 points remaining. See [Sprint 1 velocity and burndown](../measurements/sprint_1_velocity.md). Pull request cards are excluded from the story count, and issue closure is used as a proxy for completion, not as independent proof of all acceptance criteria.

### Delivered functionality and quality evidence

- Inventory: product registration, controlled updates and stock replenishment. The inventory regression evidence reports 199 passing test methods, 100% combined statement and branch coverage, and 28 of 28 selected mutants detected. The reported average combined coverage across seven measured black-box/white-box technique suites is 89.3%, and across the two measured symbolic/concolic suites is 97.5%. These figures are coverage measurements, not evidence of exhaustive correctness.
- Basket and pricing: product scanning, basket modification/recalculation, and dynamic weight-based pricing. BPP-02's merged pull request reports 278 passing BPP-01/BPP-02 tests and 100% statement and branch coverage of basket.py. BPP-03's pull request reports 50 passing tests and 99% combined coverage of pricing.py. The provisional discount calculation remains a placeholder for a later promotion story.
- Checkout: checkout validation, card payment validation and payment method selection. The three related issues are closed and the corresponding pull requests are recorded on the project board. Hemanth reports 202 passing tests and 100% coverage across his files, with testing evidence for all three stories. These self-reported results should be verified against his saved test and coverage reports.
- Accounts: Ahmed reports implementing ACC-01, ACC-02 and ACC-03 and successfully testing the functionality. All three account issues were open in the 23:03 GitHub export; the group owner subsequently reported ACC-01 and ACC-02 closed at 23:35. Ahmed intends to carry ACC-03 into Sprint 2 for remaining work. The reported closures and saved testing evidence require verification.

### Outstanding work and risks

- Verify the reported ACC-01 and ACC-02 closures and associated testing evidence. Ahmed intends to move ACC-03 to Sprint 2; preserve its original five-point Sprint 1 allocation and record it as carry-over if not accepted by the cutoff. Other outstanding accounts documentation, evidence and integration should also be tracked.
- Validate integration across the separately developed inventory, basket, accounts and checkout interfaces.
- Follow up on the BPP-03 review finding concerning preserving basket state when recalculation fails, and strengthen mutation/path-analysis evidence where required. The review identified this risk in the supplied PR version; resolution has not been independently verified.
- Complete later promotion and discount rules in their planned stories.
- Hemanth intends to address additional payment-amount and expiry-date validation identified in the CHK-03 review during Sprint 2.
- Verify final coverage and test output from the merged repository and retain the relevant development branches and reviews.

## 2. Retrospective

### Abhinajan — inventory

- **Completed:** INV-01, INV-02 and INV-03, with unit tests, coverage measurements, selected mutation testing and symbolic/concolic evidence.
- **What went well:** All inventory regression test methods passed. Peer reviews and recorded test evidence helped demonstrate the implemented validation and stock operations.
- **Challenges:** Implementation began late in the sprint, creating time pressure. GitHub authentication caused an initial push problem. Individual testing-technique coverage required further improvement after the first implementation commits.
- **Improvement for Sprint 2:** Begin implementation earlier, create and use feature branches from the start, and add tests and record evidence incrementally.
- **Carry-over:** No planned inventory story remains open at the snapshot. Shared integration and group documentation still require completion.

### Delix — basket and pricing

- **Completed (self-reported):** BPP-01, BPP-02 and BPP-03. All three issues are now closed in the GitHub snapshot.
- **What went well:** Reusing the BPP-01 test structure and saving test results and coverage reports directly from the terminal made testing faster and more consistent. Basket module statement and branch coverage reached 100% in the reported results.
- **Challenges:** Feature branches and main became out of sync; BPP-02 was at one point 30 commits behind. There were debugging issues involving test setup and validation order, as well as the need to stage code and evidence separately.
- **Improvement for Sprint 2:** Synchronise feature branches more regularly, save test and coverage evidence after each suite, and check the active branch before committing.
- **Carry-over:** When Delix provided his response, final reviews and merges were outstanding; the later board snapshot shows those three issues and their associated PR cards as Done. Real discount rules remain scheduled for later work.

### Hemanth — checkout

- **Completed:** CHK-01, CHK-02 and CHK-03, including testing and evidence. The corresponding issues were closed in the GitHub snapshot.
- **What went well:** Hemanth reports completing all three stories on time, achieving 202 passing tests and 100% coverage on his files, retaining separate development branches for each story, and participating in peer review.
- **Challenges:** Switching branches and keeping changes synchronised with main caused difficulties. Symbolic and concolic testing took longer than expected.
- **Improvement for Sprint 2:** Start development earlier, update main before creating each feature branch, test incrementally, and save test evidence after each suite.
- **Carry-over:** No outstanding planned checkout stories. Hemanth intends to address the CHK-03 review follow-up in Sprint 2 by adding validation for unusual payment amounts and malformed expiry dates.

### Ahmed — accounts

- **Completed (self-reported implementation):** ACC-01, ACC-02 and ACC-03, covering customer registration, login management and customer information updates. The group owner subsequently reported ACC-01 and ACC-02 closed at 23:35 GMT, with ACC-03 intended for Sprint 2 carry-over.
- **What went well:** Ahmed reports that all three customer account features were implemented, the functionality worked during testing, and separate development branches and commits were maintained for each story.
- **Challenges:** Initial GitHub Project permissions and Scrum board updates caused difficulties. Starting development later than intended reduced the time available for testing.
- **Improvement for Sprint 2:** Improve time management, start implementation earlier, test throughout development and collect evidence incrementally.
- **Carry-over:** Ahmed reports no outstanding implementation work. Remaining testing evidence, documentation and cross-component integration are expected to continue into Sprint 2. Ahmed has separately indicated that ACC-03 will move to Sprint 2; the exact acceptance status and carry-over should be confirmed at sprint close.

## 3. Proposed improvement actions for Sprint 2

These are proposed actions arising from the available feedback and recorded project activity, not a claim of unanimous agreement. Confirm owners and actions with the group.

| Improvement | Proposed responsibility | Check |
|---|---|---|
| Start stories earlier and create linked feature branches before development. | Each developer | First day of Sprint 2 |
| Check branch status and regularly integrate current main before opening or merging a PR. | Each developer | Before review / merge |
| Save real test results and individual technique coverage alongside implementation work. | Each developer | After each testing suite |
| Request timely peer reviews and address or explicitly record review findings. | Each developer and reviewer | Before merging |
| Verify story points, issue status and project-board access. | Project owner and team | Sprint planning and throughout the sprint |
| Confirm cross-module interfaces and run shared regression/integration tests. | Whole team | During Sprint 2 |
| Review any unfinished Sprint 1 accounts work and agree revised scope. | Ahmed and group | Sprint 2 planning |
| Add regression tests and validation for unusual payment amounts and malformed expiry dates, responding to CHK-03 review feedback. | Hemanth | During Sprint 2 |

## 4. Evidence and finalisation

- GitHub Project: https://github.com/users/AbhiNantharuban/projects/2
- Planning Poker estimates: [planning_poker_estimates.csv](planning_poker_estimates.csv)
- Burndown and velocity: [sprint_1_velocity.md](../measurements/sprint_1_velocity.md)
- Testing evidence: `docs/testing_evidence/`
- PRs: #39–#47, including inventory #43–#45 and basket #41, #46 and #47.

The retrospective record incorporates all four members' supplied reflections: Abhinajan, Delix, Hemanth and Ahmed. No attendance, meeting discussion or agreement is asserted without supporting records. At sprint close, verify the reported 23:35 closures and update the measurements if delivery status changes.
