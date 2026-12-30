# E-commerce Sales Analytics
An ETL and reporting project on **synthetic** order data (not from a real company).

**Tools:** Python (pandas, NumPy), SQL (SQLite), Excel, Power BI

**Flow:** raw CSV → ETL (deduplicate, standardize cities, fill missing prices, calculate revenue) → SQLite → SQL analysis, Excel report, Power BI dashboard

## Run
```
pip install pandas numpy openpyxl
python etl/generate_data.py
python etl/etl.py
python sql/run_queries.py
python excel/build_report.py
```
Power BI: follow `powerbi/dashboard_guide.md`.

Revenue counts delivered orders only. Missing prices use the category median.

## Outputs
ETL log and SQL query results are in the `outputs/` folder. Clean data is in `data/`.
