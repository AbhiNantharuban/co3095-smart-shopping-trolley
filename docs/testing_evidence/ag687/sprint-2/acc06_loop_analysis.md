
# ACC-06 - Loop Analysis

## Membership Tier Updates

Student ID: ag687

Sprint: 2

Function: update_membership_tier()

## 1. Objective

The purpose of loop testing is to examine how the membership
update function processes the available membership tiers.

The tests examine different numbers of iterations, membership
eligibility, highest tier selection and downgrade prevention.

The interaction between membership updates and repeated
completed purchases was also tested.

## 2. Identified Loop

The membership update function contains the following loop:

```python
highest_tier = "Bronze"

for tier, requirements in self.TIER_REQUIREMENTS.items():

    minimum_spending, minimum_purchases = requirements

    if (spending >= minimum_spending
            and purchases >= minimum_purchases):

        highest_tier = tier
```

The loop examines each membership tier and checks whether
the customer satisfies both eligibility requirements.

The highest qualifying tier is updated whenever both
requirements are satisfied.

The normal configuration contains four membership tiers.

| Iteration | Tier | Minimum spending | Minimum purchases |
|---|---|---:|---:|
| 1 | Bronze | 0 | 0 |
| 2 | Silver | 250 | 5 |
| 3 | Gold | 500 | 10 |
| 4 | Platinum | 1000 | 20 |

The tiers are examined in ascending order.

## 3. Loop Execution Diagram

```mermaid
flowchart TD
    A[Start membership review] --> B{Validation successful?}
    B -->|No| C[Return error]
    B -->|Yes| D[Set highest tier to Bronze]
    D --> E{Another tier available?}
    E -->|Yes| F{Spending requirement met?}
    F -->|No| E
    F -->|Yes| G{Purchase requirement met?}
    G -->|No| E
    G -->|Yes| H[Update highest qualifying tier]
    H --> E
    E -->|No| I{Highest tier exceeds current tier?}
    I -->|Yes| J[Upgrade membership]
    I -->|No| K[Retain membership]
    J --> L[Return membership]
    K --> L
```

## 4. Plain-Text Loop Execution Tree

```text
Start membership review
 |
 Validation successful?
 |
 |-- No
 |     Return error
 |     Zero loop iterations
 |
 |-- Yes
       Set highest tier to Bronze
       |
       Another tier available?
       |
       |-- No
       |     Exit loop
       |
       |-- Yes
             |
             Spending requirement met?
             |
             |-- No
             |     Continue to next tier
             |
             |-- Yes
                   |
                   Purchase requirement met?
                   |
                   |-- No
                   |     Continue to next tier
                   |
                   |-- Yes
                         Update highest qualifying tier
                         Continue to next tier

After loop:
 Compare highest qualifying tier with current tier
 |
 |-- Higher tier: Upgrade membership
 |
 |-- Equal or lower tier: Retain membership

Return successful result
```

## 5. Loop Iteration Testing

Unlike the points redemption loop in ACC-05, the membership
loop normally executes a fixed number of four iterations.

The number of successful eligibility checks depends on the
customer's recorded spending and purchase count.

| Scenario | Iterations | Successful eligibility checks |
|---|---:|---:|
| Unknown customer | 0 | 0 |
| Invalid spending | 0 | 0 |
| Bronze eligibility | 4 | 1 |
| Silver eligibility | 4 | 2 |
| Gold eligibility | 4 | 3 |
| Platinum eligibility | 4 | 4 |

The number of successful eligibility checks should not be
confused with the total number of loop iterations.

For example, a customer who only qualifies for Bronze
still requires all four membership tiers to be examined.

## 6. Controlled Loop Configurations

To examine shorter loops, unittest.mock.patch was used
to temporarily modify the membership requirements.

| Configuration | Number of tiers | Expected iterations |
|---|---:|---:|
| Bronze only | 1 | 1 |
| Bronze and Silver | 2 | 2 |
| Bronze, Silver and Gold | 3 | 3 |
| Normal configuration | 4 | 4 |

Example:

```python
requirements = {
    "Bronze": (0, 0),
    "Silver": (250, 5)
}

with patch.object(
    LoyaltyAccounts, "TIER_REQUIREMENTS", requirements
):
    self.check_membership(300, 6, "Silver")
```

The patch temporarily replaces the membership configuration
during the test and restores it afterwards.

This allows shorter loop configurations to be examined
without permanently changing the source code.

These tests use controlled configurations rather than
normal production inputs.

The tests check the resulting membership. The iteration
counts are derived from the size of the configured
dictionary rather than measured using an execution counter.

An empty configuration cannot reach the loop through
normal validation because the current membership must
exist within TIER_REQUIREMENTS.

Zero iterations were therefore examined through early
validation rejection.

## 7. Loop Execution Example

Consider a customer with Bronze membership, recorded
spending of 750 and 15 completed purchases.

| Iteration | Tier | Spending sufficient | Purchases sufficient | Highest tier |
|---|---|---|---|---|
| 1 | Bronze | True | True | Bronze |
| 2 | Silver | True | True | Silver |
| 3 | Gold | True | True | Gold |
| 4 | Platinum | False | Not evaluated | Gold |

After four iterations, Gold is the highest qualifying tier.

The final comparison checks whether Gold is higher than
the customer's existing Bronze membership.

The customer is upgraded to Gold and the function returns:

(True, "Gold")

## 8. Loop Invariants

Under the normal membership configuration, the following
properties should remain true during the loop:

- The highest qualifying tier is always a valid tier.
- The highest qualifying tier cannot decrease as the
  ascending membership requirements are examined.
- A tier is selected only when both eligibility
  requirements are satisfied.
- Recorded spending remains unchanged.
- Recorded purchase count remains unchanged.

After the loop finishes, the existing membership is
compared with the highest qualifying tier.

The customer must not be downgraded if their existing
membership is higher than their current eligibility.

These properties are derived from the implementation.
The tests examine representative outcomes but do not
constitute a formal proof of every loop invariant.

## 9. Feasible Loop Paths

The normal membership thresholds increase for each tier.

Consequently, the following sequences of overall eligibility
outcomes are feasible.

| Highest qualifying tier | Bronze | Silver | Gold | Platinum |
|---|---|---|---|---|
| Bronze | True | False | False | False |
| Silver | True | True | False | False |
| Gold | True | True | True | False |
| Platinum | True | True | True | True |

A customer cannot qualify for Gold without satisfying
the requirements for Silver.

Similarly, a customer cannot qualify for Platinum without
satisfying the requirements for all lower membership tiers.

A valid customer also cannot fail the Bronze requirements
because both minimum requirements are zero.

These constraints reduce the number of feasible overall
eligibility sequences through the loop.

## 10. Repeated Purchase Testing

The final loop test examines automatic membership updates
over 21 completed purchases.

Each purchase has a transaction value of 50.

The customer begins with:

- Bronze membership.
- Zero recorded spending.
- Zero completed purchases.
- Zero loyalty points.

The expected progression is:

| Completed purchases | Total spending | Membership after purchase |
|---:|---:|---|
| 1 | 50 | Bronze |
| 4 | 200 | Bronze |
| 5 | 250 | Silver |
| 9 | 450 | Silver |
| 10 | 500 | Gold |
| 19 | 950 | Gold |
| 20 | 1000 | Platinum |
| 21 | 1050 | Platinum |

The purchase that triggers an upgrade earns points using
the customer's existing membership rate.

The upgraded earning rate applies to subsequent purchases.

| Purchases | Earning rate | Points per purchase | Total points |
|---|---:|---:|---:|
| 1-5 | 1 | 50 | 250 |
| 6-10 | 2 | 100 | 500 |
| 11-20 | 3 | 150 | 1500 |
| 21 | 4 | 200 | 200 |
| Total | | | 2450 |

The test checks the membership, spending, purchase count
and accumulated loyalty points after each transaction.

The final expected customer details are:

| Customer detail | Expected value |
|---|---|
| Membership | Platinum |
| Total spending | 1050 |
| Purchase count | 21 |
| Loyalty points | 2450 |

This test passed successfully.

It provides integration evidence between award_points()
and update_membership_tier().

It does not independently verify integration with the
complete checkout system.

## 11. Executed Loop Tests

| Test method | Purpose |
|---|---|
| test_zero_iterations_unknown_customer | Reject an unknown customer before the loop |
| test_zero_iterations_invalid_spending | Reject invalid spending before the loop |
| test_single_iteration | Examine a one-tier configuration |
| test_two_iterations | Examine a two-tier configuration |
| test_three_iterations | Examine a three-tier configuration |
| test_four_iterations_bronze | Examine Bronze eligibility |
| test_four_iterations_silver | Examine Silver eligibility |
| test_four_iterations_gold | Examine Gold eligibility |
| test_four_iterations_platinum | Examine Platinum eligibility |
| test_highest_tier_selected | Select the highest qualifying tier |
| test_no_downgrade_after_loop | Prevent membership downgrades |
| test_loop_spending_requirement_only | Examine insufficient purchases |
| test_loop_purchase_requirement_only | Examine insufficient spending |
| test_membership_progression_over_21_purchases | Verify automatic upgrades and earning rates |

## 12. Execution Results

Test file:

ag687/test/whitebox/loop_testing/test_acc06.py

Execution command:

coverage run --branch -m unittest ag687.test.whitebox.loop_testing.test_acc06 -v


| Metric | Result |
|---|---|
| Tests executed | 14 |
| Tests passed | 14 |
| Failures | 0 |
| Errors | 0 |
| Pass rate | 100% |
| Recorded execution time | 1.793 seconds |
| Combined module coverage | 48% |

Supporting evidence:

- acc06_loop_results.txt
- acc06_loop_coverage.txt

The coverage percentage relates to the entire loyalty.py
module, including ACC-04 and ACC-05.

It is not an isolated measurement of loop coverage.

## 13. Limitations

The normal implementation contains exactly four
membership tiers.

Testing five or more iterations would require introducing
additional membership tiers that are not part of the
current system requirements.

The shorter loop tests use temporarily modified
configurations to examine alternative iteration counts.

These configurations should not be treated as normal
customer behaviour.

The implementation also depends on the membership tiers
being examined in ascending order.

Changing the configuration order could affect the
selection of the highest qualifying tier.

The repeated purchase test covers a representative
sequence of 21 transactions rather than every possible
purchase history.

## 14. Evaluation

All 14 loop tests passed successfully.

The tests examined early validation rejection, shorter
controlled loop configurations and the normal four-tier
membership configuration.

The results demonstrated that the highest qualifying
membership was selected for the tested inputs and that
existing higher memberships were retained.

The repeated purchase test also confirmed that automatic
membership upgrades occurred at the expected thresholds
and that subsequent purchases used the appropriate
loyalty points earning rate.

The results provide evidence of correct loop behaviour
for the selected configurations and purchase sequences.

However, exhaustive loop verification is not claimed.
