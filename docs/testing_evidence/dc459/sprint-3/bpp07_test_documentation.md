# BPP-07 Test Documentation (Expected vs. Actual)

- **Module Under Test:** `source/basket/voucher.py` (`VoucherManager`)
- **Author:** Delix (`dc459`)
- **Branch:** `feature/bpp-07-discount-vouchers`
- **Techniques Covered:** 4 Black-Box (EP, BVA, CP, RT) + 7 White-Box (ST, BT, CT, LT, MT, SE, CC)
- **Overall Result:** 44/44 tests passed (`0.025s`) | `100%` coverage (`190 Stmts, 0 Miss`)

---

## Expected vs. Actual Results

| Test ID | Technique | Expected | Actual | Status |
| :--- | :--- | :--- | :--- | :--- |
| `test_ep01_valid_fixed_voucher_creation` | EP | Valid fixed voucher created with normalised code and Decimal value | As expected | PASS |
| `test_ep02_valid_percentage_voucher_creation` | EP | Valid percentage voucher created | As expected | PASS |
| `test_ep03_invalid_discount_type` | EP | Unsupported discount type rejected (`success=False`) | As expected | PASS |
| `test_ep04_invalid_empty_code` | EP | Blank voucher code rejected (`success=False`) | As expected | PASS |
| `test_ep05_duplicate_code` | EP | Duplicate voucher code rejected (`success=False`) | As expected | PASS |
| `test_ep06_apply_valid_voucher` | EP | Active valid voucher applies £10.00 discount, final total £15.00 | As expected | PASS |
| `test_ep07_apply_inactive_voucher` | EP | Deactivated voucher rejected (`success=False`) | As expected | PASS |
| `test_ep08_apply_expired_voucher` | EP | Expired voucher rejected (`success=False`) | As expected | PASS |
| `test_bva01_percentage_at_100` | BVA | 100% percentage discount accepted | As expected | PASS |
| `test_bva02_percentage_above_100` | BVA | 100.01% percentage discount rejected | As expected | PASS |
| `test_bva03_value_zero_rejected` | BVA | Zero discount value rejected | As expected | PASS |
| `test_bva04_min_spend_exact_boundary` | BVA | Basket total equal to `min_spend` succeeds | As expected | PASS |
| `test_bva05_min_spend_just_below` | BVA | Basket total £0.01 below `min_spend` rejected | As expected | PASS |
| `test_bva06_expiry_on_exact_date` | BVA | Applying on exact expiry date succeeds | As expected | PASS |
| `test_bva07_expiry_one_day_after` | BVA | Applying one day after expiry date rejected | As expected | PASS |
| `test_bva08_max_redemptions_boundary` | BVA | Succeeds up to limit, fails on next attempt | As expected | PASS |
| `test_cp01_restricted_products_eligible` | CP | Discount applies only to eligible product prices | As expected | PASS |
| `test_cp02_restricted_products_none_eligible` | CP | Fails when no basket items are eligible | As expected | PASS |
| `test_cp03_fixed_discount_clamped_to_eligible_total` | CP | Fixed discount clamped so final total is £0.00 | As expected | PASS |
| `test_cp04_update_voucher_atomic_on_failure` | CP | Failed update preserves original voucher fields | As expected | PASS |
| `test_rt01_random_percentage_vouchers_never_negative` | RT | Random percentage vouchers keep `0 <= final_total <= original_total` | As expected | PASS |
| `test_rt02_random_fixed_vouchers_clamped` | RT | Random fixed vouchers never produce negative final total | As expected | PASS |
| `test_st01_update_and_get_missing_voucher` | ST | Missing voucher returns failure on update/deactivate and `None` on get | As expected | PASS |
| `test_st02_deactivate_already_inactive` | ST | Duplicate deactivation returns failure | As expected | PASS |
| `test_st03_update_voucher_success_and_validation_failure` | ST | Valid update succeeds; invalid update fails cleanly | As expected | PASS |
| `test_st04_apply_invalid_code_date_and_basket` | ST | Invalid code, date, and basket return failure | As expected | PASS |
| `test_st05_validation_error_branches` | ST | Invalid type, `min_spend`, expiry, products, redemptions, `active` rejected | As expected | PASS |
| `test_br01_basket_item_not_dict` | BT | Non-dict basket item rejected | As expected | PASS |
| `test_br02_basket_item_blank_name` | BT | Item with blank name rejected | As expected | PASS |
| `test_br03_basket_item_invalid_price` | BT | Negative or non-numeric item price rejected | As expected | PASS |
| `test_br04_amount_bool_and_non_finite` | BT | Boolean, `NaN`, and `Infinity` amounts rejected | As expected | PASS |
| `test_br05_date_blank_and_non_string` | BT | Blank or non-string dates rejected | As expected | PASS |
| `test_ct01_max_redemptions_type_vs_value` | CT | Boolean and negative `max_redemptions` rejected | As expected | PASS |
| `test_ct02_restricted_products_type_vs_empty` | CT | Non-collection and empty `restricted_products` rejected | As expected | PASS |
| `test_ct03_update_missing_vs_blank_code` | CT | Blank and unknown voucher codes rejected on update | As expected | PASS |
| `test_lt01_empty_basket_zero_iterations` | LT | 0 loop iterations returns £0.00 total and discount | As expected | PASS |
| `test_lt02_single_item_one_iteration` | LT | 1 loop iteration applies discount correctly | As expected | PASS |
| `test_lt03_multiple_items_and_duplicate_restrictions` | LT | Multiple items and duplicate restrictions handled correctly | As expected | PASS |
| `test_mt01_used_count_not_incremented_on_failure` | MT | Failed apply does not mutate `used_count` | As expected | PASS |
| `test_mt02_percentage_calculation_precision` | MT | Percentage divides by 100 and rounds correctly | As expected | PASS |
| `test_mt03_get_voucher_returns_copy` | MT | Mutating returned voucher dict does not affect internal state | As expected | PASS |
| `test_se01_valid_percentage_range` | SE | Z3-solved `0 < p <= 100` succeeds | As expected | PASS |
| `test_se02_invalid_percentage_above_100` | SE | Z3-solved `p > 100` fails | As expected | PASS |
| `test_cc01_min_spend_negated_path` | CC | Concrete seed succeeds; Z3-negated `0 <= t < 20` fails | As expected | PASS |
---

## Summary

- **Test methods passed:** `44/44` (`0.025s`)
- **Voucher statement coverage (`source/basket/voucher.py`):** `100%` (`190 stmts, 0 miss`)