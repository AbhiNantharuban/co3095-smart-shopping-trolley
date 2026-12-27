# BPP-05 - Concolic Testing

Author: Delix (dc459)
Function: PromotionManager.create_promotion(), PromotionManager.update_promotion(), PromotionManager.deactivate_promotion(), PromotionManager.apply_promotion()
Tools: unittest, coverage.py, and Z3

## Initial concrete execution

- Create promotion: `C1`, type = `BOGOF`, products = `["A"]`, `min_quantity = 2`, dates = `2026-12-01` to `2026-12-31`, `redemption_limit = 1` → Created
- Apply promotion: `product_code = "A"`, `quantity = 2`, `unit_price = £2.50`, `current_date = 2026-12-15` → Applied (`discount = £2.50`, `final_total = £2.50`, `redemptions_used = 1`)

## Alternative path exploration

| Condition | Alternative input | Expected result |
|---|---|---|
| `min_quantity >= 2` (BOGOF) | `min_quantity = 1` | Rejected |
| `expiry_date >= start_date` | `start = 2026-12-31`, `expiry = 2026-12-01` | Rejected |
| `redemptions_used < redemption_limit` | 2nd redemption when `limit = 1` | Rejected |
| `start_date <= current_date <= expiry_date` | `2026-12-09` / `2026-12-21` | Rejected |
| `product_code in eligible_products` | `product_code = "BREAD"` | Rejected |
| `active == True` | Deactivated promotion | Rejected |

## Constraint negation calculation

Original constraint (BOGOF minimum quantity): `Q >= 2`
Negated constraint: `Q < 2` (with `Q >= 1`)
Boundary pair: `Q = 1` (rejected) vs `Q = 2` (accepted)

Original constraint (redemption limit): `U < L`
Negated constraint: `U >= L`
Boundary pair for `L = 1`: 1st redemption (`U = 0 < 1`, accepted) vs 2nd redemption (`U = 1 >= 1`, rejected)

## Results

- Test methods passed: 24/24
- Promotions statement & branch coverage: 100% (132 stmts, 0 miss, 74 branches, 0 partial)

The tests use manual concolic path exploration.
Alternative inputs are derived from concrete executions
and selected path constraints.

Full branch coverage does not establish exhaustive path
coverage or prove the absence of defects.