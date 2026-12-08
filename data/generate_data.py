"""Build the SYNTHETIC online-retail order file used in the take-home case.

Everything is invented by this script: no real company, customer or order.
Data quality problems are injected on purpose (duplicates, messy labels,
blank dates) so the cleaning steps have something real to find.
Deterministic: the same seed always rebuilds the same file.
"""
import csv
import random
from datetime import date, timedelta
from pathlib import Path

rng = random.Random(2026)

CATEGORIES = {  # name: (weight, low price, high price)
    "Electronics": (16, 600, 4500),
    "Fashion": (30, 150, 900),
    "Home & Kitchen": (22, 120, 1600),
    "Beauty": (17, 60, 500),
    "Sports": (9, 100, 1200),
    "Books": (6, 40, 250),
}
REGIONS = (["Cairo", "Giza", "Alexandria", "Delta", "Upper Egypt"], [38, 22, 18, 14, 8])
CHANNELS = (["Website", "Mobile App", "Marketplace"], [45, 38, 17])

rows = []
day, last, n = date(2025, 1, 1), date(2026, 12, 7), 0
while day <= last:
    base = 8.0 + (day - date(2025, 1, 1)).days * 0.004
    if day.month == 11:
        base *= 1.35  # seasonal sale month
    for _ in range(max(1, round(rng.gauss(base, 2)))):
        n += 1
        weights = [v[0] for v in CATEGORIES.values()]
        if day.year == 2026 and day.month >= 9:
            weights[5] *= 0.6  # Books fades late in 2026
        category = rng.choices(list(CATEGORIES), weights)[0]
        _, low, high = CATEGORIES[category]
        quantity = rng.choices([1, 2, 3, 4], [62, 23, 10, 5])[0]
        if rng.random() < 0.003:
            quantity = rng.randint(15, 30)  # rare genuine bulk order
        price = round(rng.uniform(low, high), 2)
        rows.append({
            "order_id": f"ORD-{n:06d}",
            "order_date": day.isoformat(),
            "category": category,
            "region": rng.choices(*REGIONS)[0],
            "channel": rng.choices(*CHANNELS)[0],
            "quantity": quantity,
            "unit_price": f"{price:.2f}",
            "revenue": f"{price * quantity:.2f}",
            "status": rng.choices(["Completed", "Refunded", "Cancelled"], [92, 5, 3])[0],
        })
    day += timedelta(days=1)

# Injected problems
for row in rng.sample(rows, 140):
    row["category"] = rng.choice(
        [row["category"].upper(), row["category"].lower(), f" {row['category']} "])
for row in rng.sample(rows, 22):
    row["order_date"] = ""
rows += [dict(r) for r in rng.sample(rows, 85)]  # exact duplicate exports
rng.shuffle(rows)

out = Path(__file__).with_name("orders_synthetic.csv")
with out.open("w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=list(rows[0]))
    writer.writeheader()
    writer.writerows(rows)
print(len(rows), "rows written to", out.name)
