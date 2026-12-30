# Build the Power BI dashboard
1. Get Data > Text/CSV > `data/clean_orders.csv` > Load.
2. Set `order_date` to Date type.
3. Add each line of `measures.dax` with Modeling > New measure.
4. Format Return Rate as a percentage.
5. Add visuals:
   - Cards: Total Revenue, Total Orders, Avg Order Value, Return Rate
   - Line chart: month vs Total Revenue
   - Bar chart: category vs Total Revenue
   - Bar chart: city vs Return Rate
   - Slicers: city, category, status
6. Save as `powerbi/ecommerce_dashboard.pbix`.
