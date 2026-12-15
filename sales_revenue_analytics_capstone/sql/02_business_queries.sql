USE SalesAnalytics;
GO
-- 1. Executive KPIs
SELECT SUM(revenue) total_revenue, SUM(profit) total_profit,
       SUM(profit)/NULLIF(SUM(revenue),0) profit_margin,
       COUNT(DISTINCT order_id) orders, COUNT(DISTINCT customer_id) customers
FROM dbo.Sales;

-- 2. Monthly revenue and month-over-month growth
WITH m AS (
 SELECT DATEFROMPARTS(YEAR(order_date),MONTH(order_date),1) month_start,
        SUM(revenue) revenue
 FROM dbo.Sales GROUP BY YEAR(order_date),MONTH(order_date)
)
SELECT month_start,revenue,
       LAG(revenue) OVER(ORDER BY month_start) previous_month,
       (revenue-LAG(revenue) OVER(ORDER BY month_start)) /
       NULLIF(LAG(revenue) OVER(ORDER BY month_start),0) mom_growth
FROM m ORDER BY month_start;

-- 3. Region profitability
SELECT region,SUM(revenue) revenue,SUM(profit) profit,
       SUM(profit)/NULLIF(SUM(revenue),0) margin
FROM dbo.Sales GROUP BY region ORDER BY profit DESC;

-- 4. Category and product performance
SELECT category,product,SUM(revenue) revenue,SUM(profit) profit,
       SUM(quantity) units
FROM dbo.Sales GROUP BY category,product
ORDER BY revenue DESC;

-- 5. Customer lifetime value proxy
SELECT customer_id,COUNT(DISTINCT order_id) order_count,
       SUM(revenue) lifetime_revenue,SUM(profit) lifetime_profit,
       MAX(order_date) last_order_date
FROM dbo.Sales GROUP BY customer_id ORDER BY lifetime_revenue DESC;

-- 6. Discount impact
SELECT CASE WHEN discount_pct=0 THEN 'No discount'
            WHEN discount_pct<=0.10 THEN '1-10%'
            WHEN discount_pct<=0.20 THEN '11-20%' ELSE 'Above 20%' END discount_band,
       COUNT(*) lines,SUM(revenue) revenue,SUM(profit) profit,
       SUM(profit)/NULLIF(SUM(revenue),0) margin
FROM dbo.Sales GROUP BY CASE WHEN discount_pct=0 THEN 'No discount'
            WHEN discount_pct<=0.10 THEN '1-10%'
            WHEN discount_pct<=0.20 THEN '11-20%' ELSE 'Above 20%' END;

-- 7. Rank products within category
WITH p AS (
 SELECT category,product,SUM(revenue) revenue
 FROM dbo.Sales GROUP BY category,product
)
SELECT *,DENSE_RANK() OVER(PARTITION BY category ORDER BY revenue DESC) category_rank
FROM p;

-- 8. Sales channel contribution
SELECT sales_channel,SUM(revenue) revenue,
       100.0*SUM(revenue)/SUM(SUM(revenue)) OVER() revenue_share_pct
FROM dbo.Sales GROUP BY sales_channel ORDER BY revenue DESC;
