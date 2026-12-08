-- 1. Total sales by store
SELECT store_id, ROUND(SUM(sales),2) AS total_sales
FROM sales GROUP BY store_id ORDER BY total_sales DESC;

-- 2. Sales by product category
SELECT category, ROUND(SUM(sales),2) AS total_sales
FROM sales GROUP BY category ORDER BY total_sales DESC;

-- 3. Monthly chain sales
SELECT substr(date,1,7) AS month, ROUND(SUM(sales),2) AS monthly_sales
FROM sales GROUP BY month ORDER BY month;

-- 4. Promotion vs non-promotion average sales
SELECT promotion, ROUND(AVG(sales),2) AS average_sales, COUNT(*) AS records
FROM sales GROUP BY promotion;
