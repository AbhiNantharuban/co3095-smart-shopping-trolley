# BPP-04 Test Documentation (Expected vs. Actual)

- **Module Under Test:** `source/basket/budget.py` (`BudgetManager`)
- **Author:** Delix (`dc459`)
- **Branch:** `feature/bpp-04-budget-management`
- **Techniques Covered:** 4 Black-Box (EP, BVA, CP, RT) + 7 White-Box (ST, BT, CT, LT, MT, SE, CC)

---

## Expected vs. Actual Results

| Test ID | Technique | Tool | Input / Scenario | Expected Result | Actual Result |
|---|---|---|---|---|---|
| `test_ep01_set_valid_budget` | EP | `unittest` | `set_budget("50.00")` | `success=True`, `budget=Decimal("50.00")` | Pass |
| `test_ep02_invalid_budget_zero_and_negative` | EP | `unittest` | Existing `40.00`; set `"0"`, `"-10.00"` | Both rejected; budget stays `40.00` | Pass |
| `test_ep03_invalid_budget_type` | EP | `unittest` | Existing `30.00`; set `"abc"`, `True` | Both rejected; budget stays `30.00` | Pass |
| `test_ep04_remove_budget` | EP | `unittest` | Remove existing `25.00`, then remove again | 1st succeeds (`budget=None`), 2nd fails | Pass |
| `test_ep05_status_ok` | EP | `unittest` | `budget=100.00`, `total="50.00"` | `OK`, `remaining=50.00`, `alert=None` | Pass |
| `test_ep06_status_warning` | EP | `unittest` | `budget=100.00`, `total="85.00"` | `WARNING`, `alert` not `None` | Pass |
| `test_ep07_status_reached_and_exceeded` | EP | `unittest` | `budget=100.00`, `total="100.00"`, `"115.00"` | `REACHED`, `EXCEEDED` | Pass |
| `test_ep08_no_budget_configured` | EP | `unittest` | No budget set; `total="20.00"` | `success=True`, `NO_BUDGET`, `remaining=None` | Pass |
| `test_bva01_budget_zero_rejected` | BVA | `unittest` | `set_budget("0.00")` | `success=False` | Pass |
| `test_bva02_budget_min_penny_accepted` | BVA | `unittest` | `set_budget("0.01")` | `success=True`, `budget=Decimal("0.01")` | Pass |
| `test_bva03_below_80_percent_is_ok` | BVA | `unittest` | `budget=100.00`, `total="79.99"` | `status="OK"` | Pass |
| `test_bva04_at_80_percent_is_warning` | BVA | `unittest` | `budget=100.00`, `total="80.00"` | `status="WARNING"` | Pass |
| `test_bva05_below_100_percent_is_warning` | BVA | `unittest` | `budget=100.00`, `total="99.99"` | `status="WARNING"` | Pass |
| `test_bva06_at_100_percent_is_reached` | BVA | `unittest` | `budget=100.00`, `total="100.00"` | `REACHED`, `remaining=0.00` | Pass |
| `test_bva07_above_100_percent_is_exceeded` | BVA | `unittest` | `budget=100.00`, `total="100.01"` | `EXCEEDED`, `remaining=-0.01` | Pass |
| `test_cp01_set_then_update_budget` | CP | `unittest` | Set `"50.00"`, then set `"75.00"` | `success=True`, message contains `"updated"`, `budget=75.00` | Pass |
| `test_cp02_discount_reduces_warning_to_ok` | CP | `unittest` | `budget=50.00`, `total="45.00"`, `discount="10.00"` | Shifts `WARNING` -> `OK`, `basket_total=35.00` | Pass |
| `test_cp03_discount_larger_than_total_clamps_to_zero` | CP | `unittest` | `budget=50.00`, `total="10.00"`, `discount="20.00"` | `basket_total=0.00`, `remaining=50.00` | Pass |
| `test_cp04_invalid_basket_total_and_discount` | CP | `unittest` | `total="-5.00"`; `discount="-1.00"` | Both return `success=False` | Pass |
| `test_rt01_random_budgets_and_totals` | RT | `unittest`, `random(42)` | 30 random valid budget/total/discount sets | Valid status; `remaining == budget - basket_total` | Pass |
| `test_rt02_random_invalid_budgets_preserve_existing` | RT | `unittest`, `random(99)` | 15 random non-positive budgets (`-100..0`) | All rejected; budget stays `50.00` | Pass |
| `test_st01_init_invalid_raises` | ST | `unittest`, `coverage.py` | `BudgetManager("-5.00")` | Raises `ValueError` | Pass |
| `test_st02_validate_amount_paths` | ST | `unittest`, `coverage.py` | `True`, `"not-a-number"`, `"NaN"`, `"0"`, `"10.00"`, `"-1"` | Invalid rejected; valid accepted | Pass |
| `test_st03_remove_and_all_status_paths` | ST | `unittest`, `coverage.py` | Remove empty, `NO_BUDGET`, `OK`, `WARNING`, `REACHED`, `EXCEEDED`, remove valid | All statements & status paths executed | Pass |
| `test_bt01_set_and_update_braches` | BT | `unittest`, `coverage.py` | Set `"20.00"`, update `"30.00"`, set `"Infinity"` | Set/update messages & rejection covered | Pass |
| `test_bt02_status_braches` | BT | `unittest`, `coverage.py` | `budget=50.00`; totals `0`, `40`, `50`, `60` | All 4 threshold branches covered | Pass |
| `test_ct01_validation_conditions` | CT | `unittest`, `coverage.py` | `False`, `"NaN"`, `"Infinity"`, `"0.00"`, `"-0.01"`, `discount="bad"` | Every atomic invalid condition rejected | Pass |
| `test_lt01_sequential_basket_updates` | LT | `unittest`, `coverage.py` | Loop over 7 sequential totals on `budget=100.00` | Matches `OK, OK, OK, WARNING, REACHED, EXCEEDED, OK` | Pass |
| `test_mt01_warning_threshold_is_80_not_90` | MT | `unittest`, `coverage.py` | `budget=100.00`, `total="80.00"` | Returns `WARNING` (kills 90% mutant) | Pass |
| `test_mt02_remaining_subtracts_not_adds` | MT | `unittest`, `coverage.py` | `budget=100.00`, `total="40.00"` | `remaining=60.00`, not `140.00` | Pass |
| `test_mt03_discount_subtracts_from_total` | MT | `unittest`, `coverage.py` | `budget=100.00`, `total="50.00"`, `discount="10.00"` | `basket_total=40.00` | Pass |
| `test_mt04_zero_budget_rejected` | MT | `unittest`, `coverage.py` | `set_budget("0.00")` | `success=False` (kills `<=` to `<` mutant) | Pass |
| `test_se01_ok_region` | SE | `unittest`, `z3-solver` | Z3 PC: `0 <= t < 80` | `status="OK"` | Pass |
| `test_se02_warning_region` | SE | `unittest`, `z3-solver` | Z3 PC: `80 <= t < 100` | `status="WARNING"` | Pass |
| `test_se03_exceeded_region` | SE | `unittest`, `z3-solver` | Z3 PC: `t > 100` | `status="EXCEEDED"` | Pass |
| `test_cc01_concrete_and_negated_budget_paths` | CC | `unittest`, `coverage.py` | Valid `"100.00"`, negated `"0.00"`, `"-1.00"` | Valid succeeds; negated rejected | Pass |
| `test_cc02_concrete_and_negated_threshold_paths` | CC | `unittest`, `coverage.py` | Concrete `"50.00"`, negated threshold edges | `OK, OK, WARNING, WARNING, REACHED, EXCEEDED` | Pass |
| `test_cc03_discount_recalculation_path` | CC | `unittest`, `coverage.py` | `"90.00"` then `"90.00"` with `discount="15.00"` | Shifts `WARNING` -> `OK` | Pass |

---

## Summary

- **Total test methods:** `30/30` passed
- **Statement & branch coverage (`source/basket/budget.py`):** `100%` (`65 stmts, 0 miss, 28 branches, 0 partial`)
