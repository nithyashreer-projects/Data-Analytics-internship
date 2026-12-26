-- SQL Aggregations - Week 1 Day 3

-- 1. COUNT
SELECT COUNT(*) AS total_sales
FROM sales_day3;

-- 2. SUM
SELECT SUM(amount) AS total_sales_amount
FROM sales_day3;

-- 3. AVG
SELECT AVG(amount) AS average_sales
FROM sales_day3;

-- 4. MAX
SELECT MAX(amount) AS highest_sale
FROM sales_day3;

-- 5. MIN
SELECT MIN(amount) AS lowest_sale
FROM sales_day3;

-- 6. GROUP BY Region
SELECT region, SUM(amount) AS total_sales
FROM sales_day3
GROUP BY region;

-- 7. GROUP BY Category
SELECT category, SUM(amount) AS total_sales
FROM sales_day3
GROUP BY category;

-- 8. GROUP BY Month
SELECT strftime('%Y-%m', sale_date) AS sales_month,
       SUM(amount) AS monthly_sales
FROM sales_day3
GROUP BY sales_month
ORDER BY sales_month;

-- HAVING
SELECT region, SUM(amount) AS total_sales
FROM sales_day3
GROUP BY region
HAVING SUM(amount) > 30000;

-- Window Function
SELECT product, region, amount,
       SUM(amount) OVER() AS total_sales
FROM sales_day3;