"""
User Story: BPP-05
White-box Testing Technique: Condition Testing (CT)
Module Under Test: source/basket/promotions.py (PromotionManager)
Author: Delix Chacko (dc459)
Tools: Python unittest, coverage.py
Purpose: Test individual atomic boolean conditions (bool masquerading as int, NaN, and Infinity values).
"""

import unittest
from datetime import date
from source.basket.promotions import PromotionManager


class TestBPP05ConditionTesting(unittest.TestCase):
    # CT: verify bool inputs and non-finite Decimal values (NaN, Infinity) evaluate as invalid
    def test_ct01_boolean_and_non_finite_conditions(self):
        pm = PromotionManager()
        s, e = date(2026, 12, 1), date(2026, 12, 31)
        self.assertFalse(pm.create_promotion("P1", "BOGOF", ["A"], True, s, e)["success"])
        self.assertFalse(pm.create_promotion("P2", "FIXED_BUNDLE", ["A"], 3, s, e, fixed_price="NaN")["success"])
        self.assertFalse(pm.create_promotion("P3", "FIXED_BUNDLE", ["A"], 3, s, e, fixed_price="Infinity")["success"])
        self.assertFalse(pm.create_promotion("P4", "BOGOF", ["A"], 2, s, e, redemption_limit=False)["success"])


if __name__ == "__main__":
    unittest.main()
