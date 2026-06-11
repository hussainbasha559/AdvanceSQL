# Ecommerce SQL Assignment — Day 13

A hands-on SQL assignment using a real ecommerce dataset. The project covers importing CSV data into MySQL and running 10 SQL queries covering GROUP BY, HAVING, Subqueries, and Window Functions.

---

## Dataset

**File:** `ecommerce_orders.csv`  
**Rows:** 508  
**Columns:** 15



## Project Structure

```
AdvanceSQL_Day_13/
│
├── ecommerce_orders.csv       
├── import_csv_to_mysql.py      
├── ecommerce.sql     
└── README.md
```

---

## How to Run

### Step 1 — Install dependencies
```bash
pip install mysql-connector-python pandas
```

### Step 2 — Import CSV into MySQL
Update the connection details in `Assignment13.py`:
```python
host     = "localhost"
user     = "root"
password = "yourpassword"
database = "ecommerce"
```
Then run:
```bash
python import_csv_to_mysql.py
```

### Step 3 — Run SQL Queries
Open `ecommerce_questions.sql` in **VS Code**, install the **MySQL extension by cweijan**, connect to your database, then press `Ctrl + Enter` to run each query.

---

## SQL Questions Covered

| # | Question | Concepts Used |
|---|---|---|
| Q1 | Total number of orders | COUNT |
| Q2 | Total revenue | SUM |
| Q3 | All cancelled orders | WHERE |
| Q4 | City with highest revenue | GROUP BY, ORDER BY, LIMIT |
| Q5 | Average discount per category | AVG, GROUP BY |
| Q6 | Most ordered product | SUM, GROUP BY, LIMIT |
| Q7 | Orders above average revenue | Subquery |
| Q8 | Payment methods used > 80 times | HAVING |
| Q9 | Orders placed per year | YEAR(), GROUP BY |
| Q10 | Top 3 customers by revenue | GROUP BY, ORDER BY, LIMIT |

---

## Tools Used

- Python 3.13
- MySQL
- VS Code
- VS Code MySQL Extension (by cweijan)
- pandas
- mysql-connector-python