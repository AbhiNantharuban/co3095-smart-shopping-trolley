"""
CHK-01: Checkout from Trolley
Black-box testing - Random Testing
Tool: pytest + Python's random module
Author: Hemanth (hdpc1)

Generates 500 random checkouts (fixed seed so results are repeatable)
and checks that every result obeys the rules of the specification.
"""
import random

from source.checkout.checkout import checkout

SEED = 3095
RUNS = 500
VALID_FAIL_MESSAGES = (
    "Trolley is empty",
    "Shopper must be logged in",
    "Invalid quantity for",
    "Not enough stock for",
    "Trolley weight check failed",
    "Age-restricted items have not been verified",
    "Payment failed",
)


def random_inputs(rng):
    """Builds one set of random inputs."""
    trolley = {}
    stock = {}
    for i in range(rng.randint(0, 4)):          # 0 to 4 items
        pid = f"P{i}"
        trolley[pid] = {"name": pid,
                        "price": round(rng.uniform(0.10, 20.00), 2),
                        "quantity": rng.randint(-1, 5)}
        stock[pid] = rng.randint(0, 6)
    shopper = rng.choice(["U1", "U2", None, ""])
    budget = rng.choice([None, round(rng.uniform(0, 50), 2)])
    flags = [rng.choice([True, False]) for _ in range(3)]
    return trolley, shopper, stock, flags, budget


# RT1 - every random result has the correct structure and a valid message
def test_random_results_are_well_formed():
    rng = random.Random(SEED)
    for _ in range(RUNS):
        trolley, shopper, stock, flags, budget = random_inputs(rng)
        result = checkout(trolley, shopper, stock, *flags, budget=budget)
        assert set(result) == {"success", "message", "warning", "transaction"}
        if result["success"]:
            assert result["message"] == "Checkout complete"
        else:
            assert result["message"].startswith(VALID_FAIL_MESSAGES)
            assert result["transaction"] is None


# RT2 - failed checkouts never change stock; successful ones reduce it exactly
def test_random_stock_is_updated_correctly():
    rng = random.Random(SEED + 1)
    for _ in range(RUNS):
        trolley, shopper, stock, flags, budget = random_inputs(rng)
        before = dict(stock)
        result = checkout(trolley, shopper, stock, *flags, budget=budget)
        if result["success"]:
            for pid, item in trolley.items():
                assert stock[pid] == before[pid] - item["quantity"]
                assert stock[pid] >= 0
        else:
            assert stock == before


# RT3 - successful totals always equal the sum of price x quantity
def test_random_totals_are_correct():
    rng = random.Random(SEED + 2)
    for _ in range(RUNS):
        trolley, shopper, stock, flags, budget = random_inputs(rng)
        result = checkout(trolley, shopper, stock, *flags, budget=budget)
        if result["success"]:
            expected = round(sum(i["price"] * i["quantity"] for i in trolley.values()), 2)
            assert result["transaction"]["total"] == expected
            # warning appears only when the budget is exceeded
            over = budget is not None and expected > budget
            assert (result["warning"] is not None) == over