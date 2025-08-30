from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import duckdb
import pandas as pd
from typing import List, Dict, Any
import os
import requests
import random
from datetime import datetime, timedelta

app = FastAPI(title="E-commerce Data Pipeline API", version="1.0.0")

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Database connection
def get_db_connection():
    db_path = os.path.join("data", "ecommerce.duckdb")
    if not os.path.exists(db_path):
        raise HTTPException(status_code=500, detail="Database not found. Please run ingestion first.")
    return duckdb.connect(db_path)

def generate_fresh_data():
    """Generate fresh data by calling RandomUser API and processing it"""
    try:
        # Fetch fresh users from RandomUser API
        response = requests.get("https://randomuser.me/api/?results=50&nat=us")
        response.raise_for_status()
        users_data = response.json()["results"]
        
        # Product catalog
        products = [
            {"id": 1, "name": "Laptop", "category": "Electronics", "price": 1200},
            {"id": 2, "name": "Smartphone", "category": "Electronics", "price": 800},
            {"id": 3, "name": "Headphones", "category": "Electronics", "price": 150},
            {"id": 4, "name": "Coffee Maker", "category": "Home & Garden", "price": 200},
            {"id": 5, "name": "Running Shoes", "category": "Sports", "price": 120},
            {"id": 6, "name": "Yoga Mat", "category": "Sports", "price": 50},
            {"id": 7, "name": "Novel", "category": "Books", "price": 25},
            {"id": 8, "name": "Backpack", "category": "Fashion", "price": 80},
            {"id": 9, "name": "Watch", "category": "Fashion", "price": 300},
            {"id": 10, "name": "Gaming Console", "category": "Electronics", "price": 500}
        ]
        
        # Generate fresh orders
        orders = []
        customers = []
        
        for i, user in enumerate(users_data):
            customer_id = i + 1
            customer_name = f"{user['name']['first']} {user['name']['last']}"
            customers.append({
                "CustomerID": customer_id,
                "CustomerName": customer_name
            })
            
            # Generate 1-3 orders per customer
            num_orders = random.randint(1, 3)
            for j in range(num_orders):
                product = random.choice(products)
                quantity = random.randint(1, 5)
                amount = product["price"] * quantity
                
                # Random date within last 90 days
                days_ago = random.randint(0, 90)
                order_date = (datetime.now() - timedelta(days=days_ago)).strftime("%Y-%m-%d")
                
                orders.append({
                    "OrderID": len(orders) + 1,
                    "CustomerID": customer_id,
                    "ProductID": product["id"],
                    "Quantity": quantity,
                    "Amount_USD": amount,
                    "OrderDate": order_date
                })
        
        # Create DataFrames
        customers_df = pd.DataFrame(customers)
        products_df = pd.DataFrame(products)
        orders_df = pd.DataFrame(orders)
        
        return customers_df, products_df, orders_df
        
    except Exception as e:
        print(f"Error generating fresh data: {e}")
        return None, None, None

@app.get("/")
async def root():
    return {"message": "E-commerce Data Pipeline API", "version": "1.0.0"}

@app.get("/orders")
async def get_orders(limit: int = 50, offset: int = 0):
    """Get latest orders with customer and product information"""
    try:
        # Generate fresh data
        customers_df, products_df, orders_df = generate_fresh_data()
        
        if customers_df is None:
            raise HTTPException(status_code=500, detail="Failed to generate fresh data")
        
        # Create temporary database connection for fresh data
        conn = duckdb.connect(":memory:")
        
        # Create tables with fresh data
        conn.execute("CREATE TABLE customers_dim AS SELECT * FROM customers_df")
        conn.execute("CREATE TABLE products_dim AS SELECT * FROM products_df")
        conn.execute("CREATE TABLE orders_fact AS SELECT * FROM orders_df")
        
        query = """
        SELECT 
            o.OrderID,
            o.OrderDate,
            c.CustomerName,
            p.name as ProductName,
            p.category as Category,
            o.Quantity,
            o.Amount_USD
        FROM orders_fact o
        JOIN customers_dim c ON o.CustomerID = c.CustomerID
        JOIN products_dim p ON o.ProductID = p.id
        ORDER BY o.OrderDate DESC, o.OrderID DESC
        LIMIT ? OFFSET ?
        """
        
        result = conn.execute(query, [limit, offset]).fetchdf()
        conn.close()
        
        return {
            "orders": result.to_dict('records'),
            "total_count": len(result),
            "limit": limit,
            "offset": offset,
            "data_generated_at": datetime.now().isoformat()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")

@app.get("/aggregates")
async def get_aggregates():
    """Get aggregated metrics and analytics"""
    try:
        # Generate fresh data
        customers_df, products_df, orders_df = generate_fresh_data()
        
        if customers_df is None:
            raise HTTPException(status_code=500, detail="Failed to generate fresh data")
        
        # Create temporary database connection for fresh data
        conn = duckdb.connect(":memory:")
        
        # Create tables with fresh data
        conn.execute("CREATE TABLE customers_dim AS SELECT * FROM customers_df")
        conn.execute("CREATE TABLE products_dim AS SELECT * FROM products_df")
        conn.execute("CREATE TABLE orders_fact AS SELECT * FROM orders_df")
        
        # Total revenue
        total_revenue = conn.execute("""
            SELECT SUM(Amount_USD) as total_revenue 
            FROM orders_fact
        """).fetchone()[0]
        
        # Total orders
        total_orders = conn.execute("""
            SELECT COUNT(*) as total_orders 
            FROM orders_fact
        """).fetchone()[0]
        
        # Top products by revenue
        top_products = conn.execute("""
            SELECT 
                p.name as ProductName,
                p.category as Category,
                SUM(o.Amount_USD) as total_revenue,
                COUNT(*) as order_count
            FROM orders_fact o
            JOIN products_dim p ON o.ProductID = p.id
            GROUP BY p.id, p.name, p.category
            ORDER BY total_revenue DESC
            LIMIT 10
        """).fetchdf()
        
        # Category breakdown
        category_breakdown = conn.execute("""
            SELECT 
                p.category as Category,
                SUM(o.Amount_USD) as total_revenue,
                COUNT(*) as order_count,
                AVG(o.Amount_USD) as avg_order_value
            FROM orders_fact o
            JOIN products_dim p ON o.ProductID = p.id
            GROUP BY p.category
            ORDER BY total_revenue DESC
        """).fetchdf()
        
        # Revenue over time (last 30 days)
        revenue_over_time = conn.execute("""
            SELECT 
                o.OrderDate as date,
                SUM(o.Amount_USD) as daily_revenue,
                COUNT(*) as daily_orders
            FROM orders_fact o
            WHERE CAST(o.OrderDate AS DATE) >= CURRENT_DATE - INTERVAL 30 DAY
            GROUP BY o.OrderDate
            ORDER BY date DESC
        """).fetchdf()
        
        # Top customers
        top_customers = conn.execute("""
            SELECT 
                c.CustomerName,
                SUM(o.Amount_USD) as total_spent,
                COUNT(*) as order_count
            FROM orders_fact o
            JOIN customers_dim c ON o.CustomerID = c.CustomerID
            GROUP BY c.CustomerID, c.CustomerName
            ORDER BY total_spent DESC
            LIMIT 10
        """).fetchdf()
        
        conn.close()
        
        return {
            "summary": {
                "total_revenue": float(total_revenue) if total_revenue else 0,
                "total_orders": total_orders,
                "avg_order_value": float(total_revenue / total_orders) if total_orders > 0 else 0
            },
            "top_products": top_products.to_dict('records'),
            "category_breakdown": category_breakdown.to_dict('records'),
            "revenue_over_time": revenue_over_time.to_dict('records'),
            "top_customers": top_customers.to_dict('records'),
            "data_generated_at": datetime.now().isoformat()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    try:
        # Test with fresh data generation
        customers_df, products_df, orders_df = generate_fresh_data()
        if customers_df is not None:
            return {
                "status": "healthy", 
                "orders_count": len(orders_df) if orders_df is not None else 0,
                "data_generated_at": datetime.now().isoformat()
            }
        else:
            return {"status": "unhealthy", "error": "Failed to generate fresh data"}
    except Exception as e:
        return {"status": "unhealthy", "error": str(e)}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
