import sqlite3
import pandas as pd

# Create an in-memory sales database
conn = sqlite3.connect(':memory:')
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE sales (
    id INTEGER PRIMARY KEY,
    product TEXT,
    region TEXT,
    amount DECIMAL(10,2),
    sale_date DATE,
    quantity INTEGER,
    discount DECIMAL(4,2)
)
''')
cursor.executemany("INSERT INTO sales VALUES (?,?,?,?,?,?,?)", [
(1,  'Laptop',     'North', 85000, '2026-01-15', 2, 0.05),
(2,  'Phone',      'South', 45000, '2026-02-20', 5, 0.10),
(3,  'Tablet',     'East',  32000, '2026-01-28', 3, 0.00),
(4,  'Laptop',     'West',  85000, '2026-03-10', 1, 0.15),
(5,  'Phone',      'North', 45000, '2026-02-05', 4, 0.05),
(6,  'Headphones', 'South',  8000, '2026-03-15',10, 0.00),
(7,  'Tablet',     'North', 32000, '2026-04-01', 2, 0.08),
(8,  'Laptop',     'East',  85000, '2026-01-20', 3, 0.10),
(9,  'Phone',      'West',  45000, '2026-04-18', 6, 0.00),
(10, 'Headphones', 'East',   8000, '2026-02-28', 8, 0.05),
(11, 'Tablet',     'South', 32000, '2026-03-22', 1, 0.12),
(12, 'Laptop',     'South', 85000, '2026-05-10', 2, None),
])
conn.commit()
# Query 1: Display all sales records
query1 = pd.read_sql("SELECT * FROM sales", conn)

print(query1)
# Query 2: Display sales from the North region
query2 = pd.read_sql(
    "SELECT * FROM sales WHERE region = 'North'", conn
)
print(query2)
# Query 3: Display sales with amount greater than 50000
query3 = pd.read_sql(
    "SELECT * FROM sales WHERE amount > 50000", conn
)
print(query3)
# Query 4: Display Laptop sales from the North region
query4 = pd.read_sql(
    "SELECT * FROM sales WHERE product = 'Laptop' AND region = 'North'", conn
)
print(query4)
# Query 5: Display sales from North or South regions
query5 = pd.read_sql(
    "SELECT * FROM sales WHERE region = 'North' OR region = 'South'", conn
)
print(query5)
# Query 6: Display sales that are not from the North region
query6 = pd.read_sql(
    "SELECT * FROM sales WHERE NOT region = 'North'", conn
)
print(query6)
# Query 7: Display products containing 'Phone'
query7 = pd.read_sql(
    "SELECT * FROM sales WHERE product LIKE '%Phone%'", conn
)
print(query7)
# Query 8: Display sales from selected regions
query8 = pd.read_sql(
    "SELECT * FROM sales WHERE region IN ('North', 'East')", conn
)
print(query8)
# Query 9: Display sales with amount between 30000 and 85000
query9 = pd.read_sql(
    "SELECT * FROM sales WHERE amount BETWEEN 30000 AND 85000", conn
)
print(query9)
# Query 10: Display sales where discount is missing
query10 = pd.read_sql(
    "SELECT * FROM sales WHERE discount IS NULL", conn
)
print(query10)
# Export Query 1 result to CSV
query1.to_csv("sales_query1.csv", index=False)
