-- SQL Joins - Week 1 Day 2

-- 1. INNER JOIN
SELECT e.employee1_name, d.department1_name
FROM employee1 e
INNER JOIN department1 d
ON e.department1_id = d.department1_id;

-- 2. LEFT JOIN
SELECT e.employee1_name, d.department1_name
FROM employee1 e
LEFT JOIN department1 d
ON e.department1_id = d.department1_id;

-- 3. RIGHT JOIN
SELECT e.employee1_name, d.department1_name
FROM employee1 e
RIGHT JOIN department1 d
ON e.department1_id = d.department1_id;

-- 4. FULL OUTER JOIN
SELECT e.employee1_name, d.department1_name
FROM employee1 e
FULL OUTER JOIN department1 d
ON e.department1_id = d.department1_id;

-- 5. SELF JOIN
SELECT e.employee1_name AS Employee,
       m.employee1_name AS Manager
FROM employee1 e
LEFT JOIN employee1 m
ON e.manager_id = m.employee1_id;