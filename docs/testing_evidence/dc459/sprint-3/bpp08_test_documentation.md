# BPP-08 Test Documentation (Expected vs. Actual)

- **Module Under Test:** `source/basket/promotion_conflict.py` (`PromotionConflictResolver`)
- **Author:** Delix (`dc459`)
- **Branch:** `feature/bpp-08-promotion-conflicts`
- **Techniques Covered:** 4 Black-Box (EP, BVA, CP, RT) + 7 White-Box (ST, BT, CT, LT, MT, SE, CC)

---

## Expected vs. Actual Results

| Test ID | Technique | Tool | Input / Scenario | Expected Result | Actual Result |
|---|---|---|---|---|---|
| `test_valid_promotion_registration` | EP | `unittest` | Register `SAVE5` (fixed `5.00`, `min_spend=10.00`) & `PCT20` (percentage `20%`, `Coffee`) | Both `success=True`; lookup `get_promotion("save5")` succeeds | Pass |
| `test_invalid_discount_type` | EP | `unittest` | Register `BAD1` with `discount_type="bogo"` | `success=False`, `"discount_type must be 'fixed' or 'percentage'"` | Pass |
| `test_percentage_over_100` | EP | `unittest` | Register `PCT150` with percentage `"150"` | `success=False`, `"Percentage discount cannot exceed 100"` | Pass |
| `test_duplicate_promotion_id` | EP | `unittest` | Register `DUP`, then duplicate `dup` | Second registration rejected (`success=False`) | Pass |
| `test_optimal_selection_with_conflict` | EP | `unittest` | `P1` (`5.00`, conflicts `P2`), `P2` (`3.00`, conflicts `P1`), `P3` (`2.00`, `Coffee`) | Applies `["P1", "P3"]`, `discount=7.00`, `final_total=8.00` | Pass |
| `test_empty_basket` | EP | `unittest` | `select_optimal_promotions([])` | `success=True`, `applied_promotions=[]`, `final_total=0.00` | Pass |
| `test_invalid_basket_type` | EP | `unittest` | `select_optimal_promotions("not-a-list")` | `success=False` | Pass |
| `test_value_boundaries` | BVA | `unittest` | `value="0.00"` vs `value="0.01"` | `0.00` rejected; `0.01` accepted | Pass |
| `test_percentage_upper_boundaries` | BVA | `unittest` | `percentage="100.00"` vs `"100.01"` | `100.00` accepted; `100.01` rejected | Pass |
| `test_min_spend_exact_boundary` | BVA | `unittest` | `min_spend="10.00"`; basket `9.99` vs `10.00` | `9.99` ineligible; `10.00` applies `TEN` | Pass |
| `test_discount_capped_at_total` | BVA | `unittest` | Fixed discount `50.00` on basket `3.00` | `discount=3.00`, `final_total=0.00` (no negative total) | Pass |
| `test_non_stackable_prevents_combination` | CP | `unittest` | `NS` (`4.00`, non-stackable) vs `S1` (`2.50`) + `S2` (`2.50`) | Applies `["S1", "S2"]`, `discount=5.00` | Pass |
| `test_inactive_promotion_excluded` | CP | `unittest` | `OFF` (`5.00`, `active=False`) | `eligible_promotions=[]`, `discount=0.00` | Pass |
| `test_tie_breaking_consistency` | CP | `unittest` | `B_PROMO` (`4.00`, non-stackable) vs `A_PROMO` (`4.00`, non-stackable) | Deterministic tie-break picks `["A_PROMO"]` | Pass |
| `test_recalculation_on_basket_change` | CP | `unittest` | `TENOFF` (`3.00`, `min_spend=10.00`); basket `10.00` then `5.00` | Discount shifts `3.00` -> `0.00` | Pass |
| `test_random_baskets_never_negative_and_valid` | RT | `unittest`, `random(3095)` | 50 random baskets (0–5 items) & 1–4 random promotions | `success=True`, `final_total >= 0.00`, `discount <= original_total` | Pass |
| `test_all_core_statements` | ST | `unittest`, `coverage.py` | Validation failures, self-conflict ignored, missing lookup, empty/bad basket | All error and success statements executed | Pass |
| `test_percentage_and_fixed_branches` | BT | `unittest`, `coverage.py` | `PCT` (`10%` on `Milk 10.00`) + `FIX` (`2.00` on `Bread 5.00`) | Applies `["FIX", "PCT"]`, `discount=3.00` | Pass |
| `test_incompatible_branch` | BT | `unittest`, `coverage.py` | `P1` (`2.00`, conflicts `P2`) vs `P2` (`4.00`) | Rejects conflict; applies `["P2"]` | Pass |
| `test_validate_amount_bool_and_none_conditions` | CT | `unittest`, `coverage.py` | `value=True` and `value=None` | Both rejected (`success=False`) | Pass |
| `test_code_empty_vs_non_string_conditions` | CT | `unittest`, `coverage.py` | `promo_id=123` and `promo_id="   "` | Both rejected (`success=False`) | Pass |
| `test_product_filter_matches_and_misses` | CT | `unittest`, `coverage.py` | `ONLY` (`Tea`) against `Coffee` vs `Tea` basket | Miss -> `[]`; Hit -> `["ONLY"]` | Pass |
| `test_loop_zero_one_and_multiple_promotions` | LT | `unittest`, `coverage.py` | Evaluate with `0`, `1`, and `3` registered promotions | `0` -> `[]`, `1` -> `["P1"]`, `3` -> `discount=12.00` | Pass |
| `test_kills_relational_and_tiebreak_mutants` | MT | `unittest`, `coverage.py` | `min_spend=10.00` exact hit; `SINGLE` (`6.00`, non-stackable) vs `PAIR1+PAIR2` (`3.00+3.00`) | `discount=5.00` (kills `<`/`<=` mutant); picks `["SINGLE"]` | Pass |
| `test_symbolic_paths_for_eligibility_and_cap` | SE | `unittest`, `z3-solver` | Z3 PCs for `eligible_total >= min_spend`, `< min_spend`, `incompatible == True` | All 3 Z3 checks `sat`; concrete results match | Pass |
| `test_concolic_condition_flips` | CC | `unittest`, `coverage.py` | Seed (`price=15.00`), flip `min_spend` (`9.00`), `active=False`, `stackable=False` | Outcomes: `4.00`, `0.00`, `0.00`, `["C2"]` | Pass |

---

## Summary

- **Test methods passed:** `26/26` (`0.022s`)
- **Statement coverage (`source/basket/promotion_conflict.py`):** `100%` (`177 stmts, 0 miss`)