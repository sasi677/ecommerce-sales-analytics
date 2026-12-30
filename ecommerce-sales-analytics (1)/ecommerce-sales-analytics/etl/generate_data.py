"""Creates a synthetic, deliberately messy order file for ETL practice."""
import numpy as np, pandas as pd
r = np.random.default_rng(7); n = 5000
d = pd.DataFrame({"order_id": [f"ORD{i:05d}" for i in range(n)],
    "order_date": pd.to_datetime("2025-01-01") + pd.to_timedelta(r.integers(0, 365, n), "D"),
    "city": r.choice(["Hyderabad", "hyderabad ", "Bengaluru", "Chennai", "Mumbai", "Pune"], n),
    "category": r.choice(["Electronics", "Fashion", "Home", "Beauty", "Grocery"], n),
    "quantity": r.integers(1, 6, n),
    "unit_price": r.uniform(100, 3000, n).round(2),
    "discount": r.choice([0, .05, .1, .2], n),
    "status": r.choice(["Delivered", "Returned", "Cancelled"], n, p=[.85, .09, .06])})
d.loc[r.choice(n, 150, False), "unit_price"] = np.nan
pd.concat([d, d.sample(100, random_state=1)]).to_csv("data/raw_orders.csv", index=False)
