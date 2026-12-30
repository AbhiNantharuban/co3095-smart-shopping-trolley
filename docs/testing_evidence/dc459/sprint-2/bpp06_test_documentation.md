# BPP-06 Test Documentation (Expected vs. Actual)

- **Module Under Test:** `source/basket/meal_deal.py` (`MealDealManager`)
- **Author:** Delix (`dc459`)
- **Branch:** `feature/bpp-06-meal-deal`
- **Techniques Covered:** 4 Black-Box (EP, BVA, CP, RT) + 7 White-Box (ST, BT, CT, LT, MT, SE, CC)

---

## Expected vs. Actual Results

| Test ID | Technique | Tool | Input / Scenario | Expected Result | Actual Result |
|---|---|---|---|---|---|
| `test_ep01_set_valid_deal_price` | EP | `unittest` | `set_deal_price("4.00")` | `success=True`, `deal_price=4.00` | Pass |
| `test_ep02_invalid_deal_price_zero_and_negative` | EP | `unittest` | Existing `3.50`; set `"0.00"`, `"-2.00"` | Both rejected; price stays `3.50` | Pass |
| `test_ep03_invalid_deal_price_type` | EP | `unittest` | Existing `3.50`; set `"abc"`, `True` | Both rejected; price stays `3.50` | Pass |
| `test_ep04_single_complete_deal` | EP | `unittest` | Main `2.75`, snack `1.00`, drink `1.25` | `deals_applied=1`, `discount=1.50`, `final_total=3.50` | Pass |
| `test_ep05_incomplete_combination_no_discount` | EP | `unittest` | Main `3.00`, drink `1.00` | `deals_applied=0`, `discount=0.00`, `final_total=4.00` | Pass |
| `test_ep06_ineligible_items_excluded` | EP | `unittest` | 1 ineligible (`household`) + 1 valid combo | `deals_applied=1`, `ineligible_count=1`, `final_total=6.00` | Pass |
| `test_bva01_deal_price_zero_rejected` | BVA | `unittest` | `set_deal_price("0.00")` | `success=False` | Pass |
| `test_bva02_deal_price_min_penny_accepted` | BVA | `unittest` | `set_deal_price("0.01")` | `success=True`, `deal_price=0.01` | Pass |
| `test_bva03_combo_below_deal_price` | BVA | `unittest` | Combo total `3.49` vs deal `3.50` | `deals_applied=0`, `discount=0.00` | Pass |
| `test_bva04_combo_equal_to_deal_price` | BVA | `unittest` | Combo total `3.50` vs deal `3.50` | `deals_applied=0`, `discount=0.00` | Pass |
| `test_bva05_combo_one_penny_above_deal_price` | BVA | `unittest` | Combo total `3.51` vs deal `3.50` | `deals_applied=1`, `discount=0.01`, `final_total=3.50` | Pass |
| `test_cp01_multiple_deals_optimal_savings` | CP | `unittest` | 2 mains, 2 snacks, 2 drinks | `deals_applied=2`, `final_total=7.00`, Deluxe Wrap paired first | Pass |
| `test_cp02_remove_item_recalculates_discount` | CP | `unittest` | Full combo, then remove drink | Shifts `deals_applied`: `1` -> `0`, `discount=0.00` | Pass |
| `test_cp03_validation_failure_preserves_basket` | CP | `unittest` | Valid item + negative price item | `success=False`; input list unchanged | Pass |
| `test_rt01_random_baskets_invariants` | RT | `unittest`, `random(42)` | 25 random baskets (0–12 items) | `discount >= 0`; `final_total == original_total - discount` | Pass |
| `test_rt02_random_invalid_deal_prices` | RT | `unittest`, `random(99)` | 15 random non-positive prices (`-50..0`) | All rejected; price stays `3.50` | Pass |
| `test_st01_init_invalid_raises` | ST | `unittest`, `coverage.py` | `MealDealManager("-3.50")` | Raises `ValueError` | Pass |
| `test_st02_set_deal_price_and_validation_paths` | ST | `unittest`, `coverage.py` | `True`, `None`, `"bad"`, `"NaN"`, `"0.00"`, `"4.00"` | Invalid rejected; valid accepted | Pass |
| `test_st03_evaluate_invalid_inputs` | ST | `unittest`, `coverage.py` | Non-list, non-dict, empty name, blank category, negative price | All return `success=False` | Pass |
| `test_st04_evaluate_all_categories_and_combo` | ST | `unittest`, `coverage.py` | 1 main, 1 snack, 1 drink, 1 ineligible | `deals_applied=1`, `ineligible_count=1` | Pass |
| `test_bt01_deal_price_branches` | BT | `unittest`, `coverage.py` | `"Infinity"`, `"4.50"` | Invalid/valid branches covered | Pass |
| `test_bt02_combo_saving_branches` | BT | `unittest`, `coverage.py` | Cheap combo (`3.00`) vs expensive combo (`6.00`) | `deals_applied`: `0` and `1` | Pass |
| `test_bt03_failure_helper_branches` | BT | `unittest`, `coverage.py` | Failure without/with `deal_price` | Key absent / present accordingly | Pass |
| `test_ct01_validation_conditions` | CT | `unittest`, `coverage.py` | `False`, `None`, `NaN`, `Infinity`, `0.00`, `-0.01`, non-str name/cat, bad price | Every atomic invalid condition rejected | Pass |
| `test_lt01_zero_items` | LT | `unittest`, `coverage.py` | Empty basket `[]` | `deals_applied=0`, `final_total=0.00` | Pass |
| `test_lt02_single_deal` | LT | `unittest`, `coverage.py` | 1 complete combo | `deals_applied=1` | Pass |
| `test_lt03_multiple_deals` | LT | `unittest`, `coverage.py` | 3 complete combos | `deals_applied=3`, `final_total=10.50` | Pass |
| `test_mt01_saving_subtracts_not_adds` | MT | `unittest`, `coverage.py` | Combo `5.00`, deal `3.50` | `discount=1.50`, not `8.50` | Pass |
| `test_mt02_sorts_highest_price_first` | MT | `unittest`, `coverage.py` | Mains `1.00` and `4.00` | Pairs `Expensive Main` first | Pass |
| `test_mt03_equal_combo_price_does_not_apply_deal` | MT | `unittest`, `coverage.py` | Combo `3.50`, deal `3.50` | `deals_applied=0` (kills `>=` mutant) | Pass |
| `test_mt04_zero_deal_price_rejected` | MT | `unittest`, `coverage.py` | `set_deal_price("0.00")` | `success=False` (kills `<` mutant) | Pass |
| `test_se01_no_saving_region` | SE | `unittest`, `z3-solver` | Z3 PC: `m >= 0 AND m + 2 <= 3.5` | `deals_applied=0` | Pass |
| `test_se02_saving_region` | SE | `unittest`, `z3-solver` | Z3 PC: `m + 2 > 3.5` | `deals_applied=1` | Pass |
| `test_cc01_concrete_and_negated_deal_price_paths` | CC | `unittest`, `coverage.py` | `"3.50"`, `"0.00"`, `"-1.00"` | Valid succeeds; negated rejected | Pass |
| `test_cc02_concrete_and_negated_combo_threshold_paths` | CC | `unittest`, `coverage.py` | `main`: `"3.00"`, `"1.50"`, `"1.51"` | `deals_applied`: `1`, `0`, `1` | Pass |

---

## Summary

- **Test methods passed:** `35/35`
- **Meal deal statement & branch coverage (`source/basket/meal_deal.py`):** `100%` (`90 stmts, 0 miss, 38 branches, 0 partial`)