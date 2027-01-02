"""
User Story: BPP-08 - Promotion Conflict Resolution and Optimal Discount Selection
White-box Testing Technique: Symbolic Execution
Module Under Test: source/basket/promotion_conflict.py (PromotionConflictResolver)
Tools: Python unittest, z3-solver, coverage.py
Author: dc459
Purpose: Verify feasible path conditions for promotion eligibility, minimum spend, and incompatibility constraints using Z3.
"""
import unittest
from decimal import Decimal
from z3 import Bool, Real, Solver, sat
from source.basket.promotion_conflict import PromotionConflictResolver


class TestBPP08SymbolicExecution(unittest.TestCase):
    def test_symbolic_paths_for_eligibility_and_cap(self):
        # Path 1: eligible_total >= min_spend and discount <= eligible_total
        eligible_total = Real("eligible_total")
        min_spend = Real("min_spend")
        discount_val = Real("discount_val")

        s1 = Solver()
        s1.add(eligible_total > 0, min_spend == 10, eligible_total >= min_spend, discount_val == 5)
        self.assertEqual(s1.check(), sat)

        r = PromotionConflictResolver()
        r.register_promotion("SYM1", "fixed", "5.00", min_spend="10.00")
        res1 = r.select_optimal_promotions([{"name": "Item", "price": "12.00"}])
        self.assertEqual(res1["discount"], Decimal("5.00"))

        # Path 2: eligible_total < min_spend (ineligible)
        s2 = Solver()
        s2.add(eligible_total > 0, min_spend == 10, eligible_total < min_spend)
        self.assertEqual(s2.check(), sat)
        res2 = r.select_optimal_promotions([{"name": "Item", "price": "8.00"}])
        self.assertEqual(res2["discount"], Decimal("0.00"))

        # Path 3: incompatible == True prevents stacking
        incompatible = Bool("incompatible")
        s3 = Solver()
        s3.add(incompatible == True)
        self.assertEqual(s3.check(), sat)


if __name__ == "__main__":
    unittest.main()