"""Quick-reference SQL, Python, and Power BI answers for DVA Sets 1-9."""

SALES_SCHEMA_SQL = """CREATE TABLE sales (
    item VARCHAR(50),
    location VARCHAR(50),
    time DATE,
    sales_amount DECIMAL(10,2)
);

INSERT INTO sales (item, location, time, sales_amount) VALUES
('Laptop','Store1','2024-06-01',1000.00),
('Phone','Store1','2024-06-01',500.00),
('Laptop','Store2','2024-06-01',1500.00),
('Tablet','Store1','2024-06-02',750.00),
('Phone','Store2','2024-06-02',300.00),
('Laptop','Store3','2024-07-01',2000.00),
('Phone','Store3','2024-07-01',700.00),
('Tablet','Store2','2024-07-02',800.00),
('Laptop','Store1','2024-07-02',1700.00),
('Phone','Store1','2024-07-02',600.00);

CREATE MATERIALIZED VIEW sales_cube AS
SELECT item, location, time, SUM(sales_amount) AS total_sales
FROM sales
GROUP BY CUBE (item, location, time);"""

DEPT_EMP_SCHEMA_SQL = """CREATE TABLE department (
    dept_id INT PRIMARY KEY,
    dept_name VARCHAR(50)
);

CREATE TABLE employee (
    emp_id INT PRIMARY KEY,
    emp_name VARCHAR(50),
    salary DECIMAL(10,2),
    dept_id INT REFERENCES department(dept_id)
);

INSERT INTO department VALUES
(1,'Sales'), (2,'HR'), (3,'IT'), (4,'Finance');

INSERT INTO employee VALUES
(101,'Ravi',50000,1), (102,'Sita',60000,3),
(103,'Kiran',45000,2), (104,'Anu',70000,3),
(105,'Mohan',40000,1), (106,'Latha',55000,NULL);"""

STAR_SCHEMA_SQL = """CREATE TABLE dim_time (
    time_id INT PRIMARY KEY, day DATE, month VARCHAR(20),
    quarter VARCHAR(5), year INT
);

INSERT INTO dim_time VALUES
(1,'2024-06-01','June','Q2',2024),
(2,'2024-06-02','June','Q2',2024),
(3,'2024-06-15','June','Q2',2024),
(4,'2024-07-01','July','Q3',2024),
(5,'2024-07-02','July','Q3',2024),
(6,'2024-07-03','July','Q3',2024),
(7,'2024-08-01','August','Q3',2024),
(8,'2024-08-15','August','Q3',2024);

CREATE TABLE dim_product (
    product_id INT PRIMARY KEY, item_name VARCHAR(50),
    brand VARCHAR(50), category VARCHAR(50)
);

INSERT INTO dim_product VALUES
(1,'Laptop','BrandA','Electronics'),
(2,'Phone','BrandB','Electronics'),
(3,'Tablet','BrandA','Electronics'),
(4,'Headphones','BrandC','Accessories'),
(5,'Smartwatch','BrandB','Accessories'),
(6,'Monitor','BrandA','Electronics'),
(7,'Keyboard','BrandD','Accessories'),
(8,'Charger','BrandE','Accessories');

CREATE TABLE dim_city (
    city_id INT PRIMARY KEY, city VARCHAR(50),
    state VARCHAR(50), country VARCHAR(50)
);

INSERT INTO dim_city VALUES
(1,'CityA','State1','Country1'),
(2,'CityB','State1','Country1'),
(3,'CityC','State2','Country1'),
(4,'CityD','State2','Country1'),
(5,'CityE','State3','Country1'),
(6,'CityF','State3','Country1'),
(7,'CityG','State4','Country1'),
(8,'CityH','State4','Country1');

CREATE TABLE fact_sales (
    sales_id INT PRIMARY KEY,
    product_id INT REFERENCES dim_product(product_id),
    city_id INT REFERENCES dim_city(city_id),
    time_id INT REFERENCES dim_time(time_id),
    sales_amount DECIMAL(10,2)
);

INSERT INTO fact_sales VALUES
(1,1,1,1,1000),(2,2,1,1,500),(3,1,2,2,1500),
(4,3,1,3,750),(5,2,2,4,300),(6,1,3,5,2000),
(7,3,4,6,800),(8,5,5,7,600);

CREATE MATERIALIZED VIEW sales_cube_star AS
SELECT p.category, p.item_name, c.state, c.city, t.month,
    SUM(f.sales_amount) AS total_sales
FROM fact_sales f
JOIN dim_product p ON f.product_id = p.product_id
JOIN dim_city c ON f.city_id = c.city_id
JOIN dim_time t ON f.time_id = t.time_id
GROUP BY CUBE (p.category, p.item_name, c.state, c.city, t.month);"""

DVA_SETS = {
    1: {
        "title": "SET 1: OLAP Roll Up / Drill Down + Horizontal and Vertical Bar Charts",
        "sql": f"""-- Setup (run once)
{SALES_SCHEMA_SQL}

-- 1(a) i. Roll Up -- total sales by item
SELECT item, total_sales
FROM sales_cube
WHERE item IS NOT NULL AND location IS NULL AND time IS NULL
ORDER BY item;
-- Expected: Laptop = 6200.00; Phone = 2100.00; Tablet = 1550.00.

-- 1(a) ii. Drill Down -- sales for each item by location
SELECT item, location, total_sales
FROM sales_cube
WHERE item IS NOT NULL AND location IS NOT NULL AND time IS NULL
ORDER BY item, location;""",
        "python": """import matplotlib.pyplot as plt
import numpy as np

regions = ['North', 'South', 'East', 'West']
sales = [200, 220, 250, 190]
positions = np.arange(len(regions))

# Vertical bar chart
plt.figure(figsize=(6, 4))
plt.bar(positions, sales, color='steelblue')
plt.xticks(positions, regions)
plt.xlabel('Region')
plt.ylabel('Sales')
plt.title('Vertical Bar Chart of Sales by Region')
plt.show()

# Horizontal bar chart
plt.figure(figsize=(6, 4))
plt.barh(positions, sales, color='steelblue')
plt.yticks(positions, regions)
plt.xlabel('Sales')
plt.ylabel('Region')
plt.title('Horizontal Bar Chart of Sales by Region')
plt.show()""",
        "powerbi": None,
    },
    2: {
        "title": "SET 2: OLAP Slice / Dice + Grouped and Stacked Bar Charts",
        "sql": f"""-- Setup (run once if not already created)
{SALES_SCHEMA_SQL}

-- 2(a) i. Slice -- sales on 2024-06-01
SELECT item, location, total_sales
FROM sales_cube
WHERE time = DATE '2024-06-01'
  AND item IS NOT NULL AND location IS NOT NULL
ORDER BY item, location;
-- Expected: Laptop-Store1-1000; Laptop-Store2-1500; Phone-Store1-500.

-- 2(a) ii. Dice -- Laptop and Phone in Store1 and Store2 on 2024-06-01
SELECT item, location, total_sales
FROM sales_cube
WHERE item IN ('Laptop', 'Phone')
  AND location IN ('Store1', 'Store2')
  AND time = DATE '2024-06-01'
ORDER BY item, location;""",
        "python": """import matplotlib.pyplot as plt
import numpy as np

regions = ['North', 'South', 'East', 'West']
product1 = np.array([200, 220, 250, 190])
product2 = np.array([150, 180, 200, 160])
product3 = np.array([100, 130, 150, 120])
positions = np.arange(len(regions))
width = 0.25

# Grouped bar chart
plt.figure(figsize=(6, 4))
plt.bar(positions - width, product1, width, label='Product 1')
plt.bar(positions, product2, width, label='Product 2')
plt.bar(positions + width, product3, width, label='Product 3')
plt.xticks(positions, regions)
plt.xlabel('Region')
plt.ylabel('Sales')
plt.title('Grouped Bar Chart of Sales by Region')
plt.legend()
plt.show()

# Stacked bar chart
plt.figure(figsize=(6, 4))
plt.bar(positions, product1, label='Product 1')
plt.bar(positions, product2, bottom=product1, label='Product 2')
plt.bar(positions, product3, bottom=product1 + product2, label='Product 3')
plt.xticks(positions, regions)
plt.xlabel('Region')
plt.ylabel('Sales')
plt.title('Stacked Bar Chart of Sales by Region')
plt.legend()
plt.show()""",
        "powerbi": None,
    },
    3: {
        "title": "SET 3: OLAP Roll Up / Pivot + Histograms",
        "sql": f"""-- Setup (run once if not already created)
{SALES_SCHEMA_SQL}

-- 3(a) i. Roll Up -- total sales by item
SELECT item, total_sales
FROM sales_cube
WHERE item IS NOT NULL AND location IS NULL AND time IS NULL
ORDER BY item;
-- Expected: Laptop = 6200.00; Phone = 2100.00; Tablet = 1550.00.

-- 3(a) ii. Pivot -- item and location against June and July sales
SELECT item, location,
    SUM(CASE WHEN time BETWEEN DATE '2024-06-01' AND DATE '2024-06-30'
        THEN sales_amount ELSE 0 END) AS sales_june,
    SUM(CASE WHEN time BETWEEN DATE '2024-07-01' AND DATE '2024-07-31'
        THEN sales_amount ELSE 0 END) AS sales_july
FROM sales
GROUP BY item, location
ORDER BY item, location;""",
        "python": """import matplotlib.pyplot as plt
import numpy as np

np.random.seed(0)
scores = np.random.normal(loc=75, scale=10, size=100)

# Single-variable histogram
plt.figure(figsize=(6, 4))
plt.hist(scores, bins=8, edgecolor='black')
plt.title('Histogram of Test Scores (Single Variable)')
plt.xlabel('Test Scores')
plt.ylabel('Frequency')
plt.tight_layout()
plt.show()

# Multiple-variable histogram
np.random.seed(0)
maths = np.random.normal(loc=75, scale=10, size=100)
science = np.random.normal(loc=65, scale=12, size=100)

plt.figure(figsize=(6, 4))
plt.hist(maths, bins=8, alpha=0.6, edgecolor='black', label='Maths')
plt.hist(science, bins=8, alpha=0.6, edgecolor='black', label='Science')
plt.title('Histogram of Test Scores (Multiple Variables)')
plt.xlabel('Test Scores')
plt.ylabel('Frequency')
plt.legend()
plt.tight_layout()
plt.show()""",
        "powerbi": None,
    },
    4: {
        "title": "SET 4: SQL Inner / Left Joins + Density Plots",
        "sql": f"""-- Setup (run once)
{DEPT_EMP_SCHEMA_SQL}

-- 4(a) i. Inner Join -- employees with their department
SELECT e.emp_name, d.dept_name
FROM employee e
INNER JOIN department d ON e.dept_id = d.dept_id
ORDER BY e.emp_id;
-- Expected: Ravi-Sales, Sita-IT, Kiran-HR, Anu-IT, Mohan-Sales.

-- 4(a) ii. Left Join -- all employees, department if available
SELECT e.emp_name, d.dept_name
FROM employee e
LEFT JOIN department d ON e.dept_id = d.dept_id
ORDER BY e.emp_id;
-- Latha is included with a NULL department.""",
        "python": """import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

np.random.seed(0)
scores = np.random.normal(loc=75, scale=10, size=100)

# Single variable
plt.figure(figsize=(6, 4))
sns.kdeplot(scores, fill=True)
plt.title('Density Plot of Test Scores (Single Variable)')
plt.xlabel('Test Scores')
plt.ylabel('Density')
plt.tight_layout()
plt.show()

# Multiple variables
np.random.seed(0)
maths = np.random.normal(loc=75, scale=10, size=100)
science = np.random.normal(loc=65, scale=12, size=100)

plt.figure(figsize=(6, 4))
sns.kdeplot(maths, fill=True, label='Maths')
sns.kdeplot(science, fill=True, label='Science')
plt.title('Density Plot of Test Scores (Multiple Variables)')
plt.xlabel('Test Scores')
plt.ylabel('Density')
plt.legend()
plt.tight_layout()
plt.show()""",
        "powerbi": None,
    },
    5: {
        "title": "SET 5: SQL Right / Full Joins + ECDF Plot",
        "sql": """-- Uses department and employee tables from Set 4

-- 5(a) i. Right Join -- all departments, employees if available
SELECT e.emp_name, d.dept_name
FROM employee e
RIGHT JOIN department d ON e.dept_id = d.dept_id
ORDER BY d.dept_id, e.emp_id;
-- Finance appears with a NULL employee.

-- 5(a) ii. Full Join -- all employees and all departments
SELECT e.emp_name, d.dept_name
FROM employee e
FULL JOIN department d ON e.dept_id = d.dept_id
ORDER BY d.dept_id, e.emp_id;
-- Includes unmatched employee Latha and unmatched department Finance.""",
        "python": """import numpy as np
import matplotlib.pyplot as plt

np.random.seed(0)
data = np.random.normal(0, 1, 100)
x = np.sort(data)
y = np.arange(1, len(x) + 1) / len(x)

plt.figure(figsize=(6, 4))
plt.step(x, y, where='post')
plt.xlabel('Data Values')
plt.ylabel('ECDF')
plt.title('Empirical Cumulative Distribution Function (ECDF)')
plt.grid(True)
plt.show()""",
        "powerbi": None,
    },
    6: {
        "title": "SET 6: SQL Subqueries + Q-Q Plot",
        "sql": """-- Uses department and employee tables from Set 4

-- 6(a) i. Employees earning more than the average salary
SELECT emp_name, salary
FROM employee
WHERE salary > (SELECT AVG(salary) FROM employee)
ORDER BY emp_id;

-- 6(a) ii. Subquery with IN -- employees in IT
SELECT emp_name, salary
FROM employee
WHERE dept_id IN (
    SELECT dept_id FROM department WHERE dept_name = 'IT'
)
ORDER BY emp_id;

-- 6(a) iii. NOT EXISTS -- departments having no employees
SELECT d.dept_name
FROM department d
WHERE NOT EXISTS (
    SELECT 1 FROM employee e WHERE e.dept_id = d.dept_id
);
-- Expected: Finance.

-- 6(a) iv. Correlated subquery -- employees earning more than their department average
SELECT e.emp_name, e.salary, e.dept_id
FROM employee e
WHERE e.dept_id IS NOT NULL
  AND e.salary > (
      SELECT AVG(e2.salary)
      FROM employee e2
      WHERE e2.dept_id = e.dept_id
  )
ORDER BY e.emp_id;
-- Expected: Ravi (50000) and Anu (70000).""",
        "python": """import numpy as np
import matplotlib.pyplot as plt

np.random.seed(0)
data1 = np.random.normal(0, 1, 1000)
data2 = np.random.normal(1, 1.5, 1000)

q1 = np.sort(data1)
q2 = np.sort(data2)

plt.figure(figsize=(6, 4))
plt.scatter(q1, q2, s=10)
lims = [min(q1.min(), q2.min()), max(q1.max(), q2.max())]
plt.plot(lims, lims, 'r--', label='y = x (same distribution)')
plt.xlabel('Quantiles of Dataset 1')
plt.ylabel('Quantiles of Dataset 2')
plt.title('Q-Q Plot to Compare Two Datasets')
plt.legend()
plt.show()""",
        "powerbi": None,
    },
    7: {
        "title": "SET 7: Star Schema OLAP Roll Up / Pivot + Scatter Plot",
        "sql": f"""-- Setup (run once; reused by Sets 8 and 9)
{STAR_SCHEMA_SQL}

-- 7(a) i. Roll Up -- total sales by product category
SELECT category, total_sales
FROM sales_cube_star
WHERE category IS NOT NULL AND item_name IS NULL
  AND state IS NULL AND city IS NULL AND month IS NULL
ORDER BY category;
-- Expected: Accessories = 600.00; Electronics = 6850.00.

-- 7(a) ii. Pivot -- sales by item and month
SELECT item_name,
    SUM(CASE WHEN month = 'June' THEN total_sales ELSE 0 END) AS june,
    SUM(CASE WHEN month = 'July' THEN total_sales ELSE 0 END) AS july,
    SUM(CASE WHEN month = 'August' THEN total_sales ELSE 0 END) AS august
FROM sales_cube_star
WHERE item_name IS NOT NULL AND month IS NOT NULL
  AND category IS NULL AND state IS NULL AND city IS NULL
GROUP BY item_name
ORDER BY item_name;""",
        "python": """import matplotlib.pyplot as plt
import numpy as np

np.random.seed(0)
x = np.random.normal(loc=50, scale=10, size=100)
y = np.random.normal(loc=60, scale=15, size=100)

plt.figure(figsize=(6, 4))
plt.scatter(x, y, alpha=0.7, edgecolor='black')
plt.title('Scatter Plot of Sample Data')
plt.xlabel('X Values')
plt.ylabel('Y Values')
plt.tight_layout()
plt.show()""",
        "powerbi": None,
    },
    8: {
        "title": "SET 8: Star Schema OLAP Slice / Pivot + Power BI Visualization",
        "sql": """-- Uses star-schema tables and sales_cube_star from Set 7

-- 8(a) i. Slice -- sales in June
SELECT item_name, city, total_sales
FROM sales_cube_star
WHERE month = 'June'
  AND item_name IS NOT NULL AND city IS NOT NULL
  AND category IS NULL AND state IS NULL
ORDER BY item_name, city;
-- Expected: Laptop-CityA-1000; Laptop-CityB-1500; Phone-CityA-500; Tablet-CityA-750.

-- 8(a) ii. Pivot -- sales by item and month
SELECT item_name,
    SUM(CASE WHEN month = 'June' THEN total_sales ELSE 0 END) AS june,
    SUM(CASE WHEN month = 'July' THEN total_sales ELSE 0 END) AS july,
    SUM(CASE WHEN month = 'August' THEN total_sales ELSE 0 END) AS august
FROM sales_cube_star
WHERE item_name IS NOT NULL AND month IS NOT NULL
  AND category IS NULL AND state IS NULL AND city IS NULL
GROUP BY item_name
ORDER BY item_name;""",
        "python": None,
        "powerbi": """8(b) Power BI -- sales data visualization using predefined fields
Fields: OrderID, OrderDate, Region, Category, Product, Quantity, UnitPrice, UnitCost, Sales (Quantity * UnitPrice)

1. Open Power BI Desktop -> Home -> Get data -> Text/CSV, select sales_data.csv, then Load.
2. Clustered column chart: Region -> X-axis; Sales -> Y-axis (Sum).
3. Pie chart: Category -> Legend; Sales -> Values.
4. Line chart: OrderDate (Month level) -> X-axis; Sales -> Y-axis.
5. Card visual: Sales -> Fields to show total sales.
6. Slicer visual: Region -> Field, so the report can be filtered by region.

Record output:
- Total Sales = 29,900
- East = 10,000; North = 4,400; South = 4,400; West = 11,100
- Category totals: Electronics = 23,400; Furniture = 6,500""",
    },
    9: {
        "title": "SET 9: Star Schema OLAP Roll Up / Dice + Power BI DAX Analysis",
        "sql": """-- Uses star-schema tables and sales_cube_star from Set 7

-- 9(a) i. Roll Up -- total sales by product category
SELECT category, total_sales
FROM sales_cube_star
WHERE category IS NOT NULL AND item_name IS NULL
  AND state IS NULL AND city IS NULL AND month IS NULL
ORDER BY category;

-- 9(a) ii. Dice -- Laptop and Phone in CityA and CityB for June
SELECT item_name, city, total_sales
FROM sales_cube_star
WHERE item_name IN ('Laptop', 'Phone')
  AND city IN ('CityA', 'CityB')
  AND month = 'June'
  AND category IS NULL AND state IS NULL
ORDER BY item_name, city;
-- Expected: Laptop-CityA-1000; Laptop-CityB-1500; Phone-CityA-500.""",
        "python": None,
        "powerbi": """9(b) Power BI -- sales calculation and percentage analysis
Load sales_data.csv. In Power BI: Modeling -> New column / New measure.

Calculated columns:
  Total Cost = Sales[Quantity] * Sales[UnitCost]
  Profit = Sales[Sales] - Sales[Total Cost]

DAX measures:
  Total Sales = SUM(Sales[Sales])
  Total Profit = SUM(Sales[Profit])
  Profit Margin % = DIVIDE([Total Profit], [Total Sales]) * 100
  Sales % of Total = DIVIDE([Total Sales], CALCULATE([Total Sales], ALL(Sales))) * 100

Visualization procedure:
1. Table visual: Region, Total Sales, Total Profit, Profit Margin %, Sales % of Total.
2. Card visuals: Total Sales and Total Profit.
3. Clustered bar chart: Region on axis, Sales % of Total as value.

Record output:
- Total Sales = 29,900; Total Profit = 8,050; overall Profit Margin = 26.92%
- Regional Sales % of Total: East 33.44%, North 14.72%, South 14.72%, West 37.12%""",
    },
}


def list_sets():
    """Print available DVA set numbers and titles."""
    for num, info in DVA_SETS.items():
        print(f"{num}: {info['title']}")


def get_set(set_num):
    """Return the dictionary of reference answers for a given set number (1-9)."""
    if set_num not in DVA_SETS:
        raise ValueError(f"Unknown set {set_num}. Choose from 1 to 9.")
    return DVA_SETS[set_num]


def show_sql(set_num):
    """Print the SQL queries for the given set number (1-9)."""
    print(get_set(set_num)["sql"])


def show_python(set_num):
    """Print the Python code for the given set number (1-7)."""
    code = get_set(set_num)["python"]
    if code is None:
        print(f"Set {set_num} uses Power BI instead of Python. Call show_powerbi({set_num}).")
        return
    print(code)


def show_powerbi(set_num):
    """Print the Power BI steps and DAX formulas for the given set number (8-9)."""
    guide = get_set(set_num)["powerbi"]
    if guide is None:
        print(f"Set {set_num} has no Power BI section.")
        return
    print(guide)


def show_set(set_num):
    """Print the full SQL + Python/Power BI reference for a given set number (1-9)."""
    data = get_set(set_num)
    print(f"=== {data['title']} ===\n")
    print("--- SQL ---")
    print(data["sql"])
    if data["python"]:
        print("\n--- PYTHON ---")
        print(data["python"])
    if data["powerbi"]:
        print("\n--- POWER BI ---")
        print(data["powerbi"])
