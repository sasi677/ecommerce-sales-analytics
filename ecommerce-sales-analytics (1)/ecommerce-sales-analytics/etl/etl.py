"""Extract raw CSV -> Transform with pandas -> Load into CSV and SQLite."""
import sqlite3
import numpy as np, pandas as pd

d = pd.read_csv("data/raw_orders.csv", parse_dates=["order_date"])      # Extract
raw = len(d)
d = d.drop_duplicates(subset="order_id")                                # Transform
d["city"] = d.city.str.strip().str.title()
missing = d.unit_price.isna().sum()
d["unit_price"] = d.unit_price.fillna(d.groupby("category").unit_price.transform("median"))
d["revenue"] = np.where(d.status == "Delivered",
                        d.quantity * d.unit_price * (1 - d.discount), 0).round(2)
d["month"] = d.order_date.dt.strftime("%Y-%m")
d["order_date"] = d.order_date.dt.strftime("%Y-%m-%d")
d.to_csv("data/clean_orders.csv", index=False)                          # Load
with sqlite3.connect("data/sales.db") as db:
    d.to_sql("orders", db, index=False, if_exists="replace")
print(f"Raw rows: {raw} | Clean rows: {len(d)} | Prices filled: {missing}")
