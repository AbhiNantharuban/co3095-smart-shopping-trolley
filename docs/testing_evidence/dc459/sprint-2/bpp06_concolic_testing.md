# BPP-06 - Concolic Testing

- **Author:** Delix (dc459)
- **Module Under Test:** `source/basket/meal_deal.py` (`MealDealManager`)
- **Functions:** `MealDealManager.set_deal_price()`, `MealDealManager.evaluate_basket()`, `MealDealManager._validate_item()`, `MealDealManager._validate_amount()`
- **Branch:** `feature/bpp-06-meal-deal`
- **Tools:** Python `unittest`, `coverage.py`

---

## 1. Initial Concrete Execution

- **Set deal price:** `deal_price = £3.50` → Accepted (`self.deal_price = £3.50`)
- **Single complete combo:** `main = £3.00`, `snack = £1.00`, `drink = £1.00` (`combo = £5.00`) → Deal applied (`saving = £1.50`, `final_total = £