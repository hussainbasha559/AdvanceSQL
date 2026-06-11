

import mysql.connector
import pandas as pd
import numpy as np

# ── Step 1: Connect to MySQL ──────────────────────────────
conn = mysql.connector.connect(
    host="localhost",
    user="root",             
    password="Your_password", 
    database="ecommerce"     
)
cursor = conn.cursor()
print("MySQL Connected!")

# ── Step 2: Read CSV ──────────────────────────────────────
df = pd.read_csv(r"C:\BCLF\AdvanceSQL_Day_13\ecommerce_orders.csv")
print(f" CSV Loaded! Total rows: {len(df)}")

# ── Step 3: Create Table ──────────────────────────────────
cursor.execute("DROP TABLE IF EXISTS orders;")

cursor.execute("""
    CREATE TABLE orders (
        order_id        VARCHAR(20),
        customer_id     VARCHAR(20),
        customer_age    FLOAT,
        customer_gender VARCHAR(10),
        city            VARCHAR(50),
        order_date      DATE,
        product         VARCHAR(50),
        category        VARCHAR(50),
        quantity        INT,
        unit_price      FLOAT,
        discount_pct    FLOAT,
        discount_amount FLOAT,
        revenue         FLOAT,
        payment_method  VARCHAR(30),
        order_status    VARCHAR(20)
    );
""")
print(" Table created!")

# ── Step 4: Insert CSV rows into MySQL ────────────────────
df = df.where(pd.notnull(df), None)  # handle NaN → NULL

insert_query = """
    INSERT INTO orders VALUES (
        %s, %s, %s, %s, %s, %s, %s, %s,
        %s, %s, %s, %s, %s, %s, %s
    )
"""

for _, row in df.iterrows():
    clean_row = tuple(None if (v is np.nan or v != v) else v for v in row)
    cursor.execute(insert_query, clean_row)


conn.commit()
print(f"{len(df)} rows inserted into MySQL successfully!")
print(" Now open ecommerce.sql and run your queries!")

cursor.close()
conn.close()