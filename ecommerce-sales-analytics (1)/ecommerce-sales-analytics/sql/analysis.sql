-- Monthly revenue and growth
WITH m AS (SELECT month, SUM(revenue) AS revenue FROM orders GROUP BY month)
SELECT month, ROUND(revenue) AS revenue,
       ROUND(100.0 * (revenue - LAG(revenue) OVER (ORDER BY month)) / LAG(revenue) OVER (ORDER BY month), 1) AS growth_pct
FROM m ORDER BY month;

-- Revenue by category
SELECT category, ROUND(SUM(revenue)) AS revenue, COUNT(*) AS orders FROM orders GROUP BY category ORDER BY revenue DESC;

-- Return and cancellation rate by city
SELECT city, ROUND(100.0 * AVG(status = 'Returned'), 1) AS return_pct,
       ROUND(100.0 * AVG(status = 'Cancelled'), 1) AS cancel_pct
FROM orders GROUP BY city ORDER BY return_pct DESC;

-- Top category in each city
SELECT city, category, revenue FROM (
  SELECT city, category, ROUND(SUM(revenue)) AS revenue,
         RANK() OVER (PARTITION BY city ORDER BY SUM(revenue) DESC) AS rnk
  FROM orders GROUP BY city, category) AS ranked
WHERE rnk = 1;
