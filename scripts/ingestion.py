import pandas as pd
import requests
import os
import random
from datetime import datetime, timedelta
import duckdb

# --- 0. Create folders ---
os.makedirs("data/raw", exist_ok=True)
os.makedirs("data", exist_ok=True)

# --- 1. Fetch fake customers ---
num_orders = 500
print(f"Fetching {num_orders} fake orders from API...")
resp = requests.get(f"https://randomuser.me/api/?results={num_orders}")
if resp.status_code == 200:
    users = resp.json()["results"]
else:
    raise Exception("❌ Failed to fetch fake orders from API")

# --- 2. Define products and categories ---
products = [
    {"ProductID": 1, "ProductName": "Laptop", "Category": "Electronics"},
    {"ProductID": 2, "ProductName": "Smartphone", "Category": "Electronics"},
    {"ProductID": 3, "ProductName": "Headphones", "Category": "Electronics"},
    {"ProductID": 4, "ProductName": "T-Shirt", "Category": "Clothing"},
    {"ProductID": 5, "ProductName": "Jeans", "Category": "Clothing"},
    {"ProductID": 6, "ProductName": "Coffee Maker", "Category": "Home"},
    {"ProductID": 7, "ProductName": "Blender", "Category": "Home"},
    {"ProductID": 8, "ProductName": "Notebook", "Category": "Stationery"},
    {"ProductID": 9, "ProductName": "Pen Set", "Category": "Stationery"},
]

products_df = pd.DataFrame(products)

# --- 3. Generate orders and customers ---
orders = []
customers = []

for i, u in enumerate(users, 1):
    product = random.choice(products)
    quantity = random.randint(1, 5)
    amount = round(random.uniform(50, 2000) * quantity, 2)
    order_date = datetime.now() - timedelta(days=random.randint(0, 90))

    orders.append({
        "OrderID": i,
        "CustomerID": i,  # 1:1 for simplicity
        "ProductID": product["ProductID"],
        "Quantity": quantity,
        "Amount_USD": amount,
        "OrderDate": order_date.strftime("%Y-%m-%d")
    })

    customers.append({
        "CustomerID": i,
        "CustomerName": u["name"]["first"] + " " + u["name"]["last"]
    })

orders_df = pd.DataFrame(orders)
customers_df = pd.DataFrame(customers)

# --- 4. Save raw CSVs ---
orders_df.to_csv("data/raw/orders_raw.csv", index=False)
customers_df.to_csv("data/raw/customers_raw.csv", index=False)
products_df.to_csv("data/raw/products_raw.csv", index=False)
print("✅ Raw CSV snapshots saved.")

# --- 5. Save into DuckDB ---
conn = duckdb.connect("data/ecommerce.duckdb")

# Create dimension tables
conn.execute("CREATE OR REPLACE TABLE products_dim AS SELECT * FROM products_df")
conn.execute("CREATE OR REPLACE TABLE customers_dim AS SELECT * FROM customers_df")

# Create fact table
conn.execute("CREATE OR REPLACE TABLE orders_fact AS SELECT * FROM orders_df")

print("✅ Orders, products, and customers saved into DuckDB 'ecommerce.duckdb'.")

# --- 6. Quick SQL example ---
result = conn.execute("""
    SELECT c.CustomerName, p.ProductName, o.Quantity, o.Amount_USD, o.OrderDate
    FROM orders_fact o
    JOIN customers_dim c ON o.CustomerID = c.CustomerID
    JOIN products_dim p ON o.ProductID = p.ProductID
    ORDER BY o.Amount_USD DESC
    LIMIT 5
""").fetchdf()

print("\nTop 5 orders by amount:")
print(result)
