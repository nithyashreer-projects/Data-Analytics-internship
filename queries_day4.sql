-- Task 1: Non-Correlated Subquery
-- Find sales transactions above the average sales amount

SELECT *
FROM sales
WHERE amount > (
    SELECT AVG(amount)
    FROM sales
);
-- Task 2: Correlated Subquery
-- Find the highest sales transaction in each region

SELECT *
FROM sales s
WHERE amount = (
    SELECT MAX(s2.amount)
    FROM sales s2
    WHERE s2.region = s.region
);
-- Task 3: Common Table Expression (CTE)
-- Find sales transactions above average using WITH

WITH average_sales AS (
    SELECT AVG(amount) AS avg_amount
    FROM sales
)
SELECT *
FROM sales
WHERE amount > (
    SELECT avg_amount
    FROM average_sales
);
-- Task 4: Chain Two CTEs
-- Find regions with sales above the overall average

WITH region_sales AS (
    SELECT region, SUM(amount) AS total_sales
    FROM sales
    GROUP BY region
),
average_sales AS (
    SELECT AVG(total_sales) AS avg_region_sales
    FROM region_sales
)
SELECT *
FROM region_sales
WHERE total_sales > (
    SELECT avg_region_sales
    FROM average_sales
);
