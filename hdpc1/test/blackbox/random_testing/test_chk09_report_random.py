# test_chk09_report_random.py
# CHK-09 - Random tests for generate_daily_report
# Fixed seed so the results can be repeated
# Written by Hemanth (hdpc1)
import random
from source.checkout.sales_report import generate_daily_report

SEED = 3095
RUNS = 500
TODAY = "2027-01-01"
DATES = ["2026-12-28", "2026-12-29", "2026-12-30", "2026-12-31", "2027-01-01"]


def random_transactions(rng):
    data = []
    for i in range(rng.randint(1, 12)):
        total = rng.randint(100, 10000) / 100
        status = rng.choice(["completed", "refunded", "cancelled"])
        items = {}
        for j in range(rng.randint(1, 4)):
            pid = "P" + str(rng.randint(1, 8))
            items[pid] = {"name": pid, "quantity": rng.randint(1, 5)}
        t = {"transaction_id": "T" + str(i), "date": rng.choice(DATES), "total": total,
             "status": status, "payment_method": rng.choice(["card", "gift card", "contactless"]),
             "items": items}
        if status == "refunded":
            t["refund_amount"] = rng.randint(0, int(total * 100)) / 100
        data.append(t)
    return data


def test_random_totals():
    rng = random.Random(SEED)
    for _ in range(RUNS):
        data = random_transactions(rng)
        day = rng.choice(DATES)
        r = generate_daily_report(data, day, TODAY)

        # work out by hand
        total = 0
        refunds = 0
        count = 0
        for t in data:
            if t["date"] == day and t["status"] != "cancelled":
                total += t["total"]
                count += 1
                if t["status"] == "refunded":
                    refunds += t["refund_amount"]

        if count == 0:
            assert r["message"] == "No transactions for this day"
        else:
            rep = r["report"]
            assert rep["transaction_count"] == count
            assert abs(rep["total_sales"] - total) <= 0.01
            assert abs(rep["net_revenue"] - (total - refunds)) <= 0.02
            assert abs(rep["average_value"] - total / count) <= 0.01


def test_random_future_dates():
    rng = random.Random(SEED)
    for _ in range(RUNS):
        data = random_transactions(rng)
        day = "2027-01-" + str(rng.randint(2, 28)).zfill(2)
        r = generate_daily_report(data, day, TODAY)
        assert r["message"] == "Report date cannot be in the future"


def test_random_top_products():
    rng = random.Random(SEED)
    for _ in range(RUNS):
        data = random_transactions(rng)
        r = generate_daily_report(data, "2027-01-01", TODAY)
        if r["report"] is None:
            continue

        # count quantities by hand
        counts = {}
        for t in data:
            if t["date"] == "2027-01-01" and t["status"] != "cancelled":
                for pid in t["items"]:
                    counts[pid] = counts.get(pid, 0) + t["items"][pid]["quantity"]

        top = r["report"]["top_products"]
        assert len(top) <= 3
        # every top product must have sold at least as much as any product not in the top
        for name in top:
            for pid in counts:
                if pid not in top:
                    assert counts[name] >= counts[pid]
