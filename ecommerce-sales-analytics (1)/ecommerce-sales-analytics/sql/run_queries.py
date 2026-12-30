import os, sqlite3, pandas as pd
os.makedirs("outputs", exist_ok=True)
names = ["monthly_revenue", "category_revenue", "city_return_rate", "top_category_by_city"]
db = sqlite3.connect("data/sales.db")
queries = [q for q in open("sql/analysis.sql").read().split(";") if q.strip()]
for name, q in zip(names, queries):
    res = pd.read_sql(q, db)
    res.to_csv(f"outputs/{name}.csv", index=False)
    print(f"\n== {name} ==\n" + res.to_string(index=False))
