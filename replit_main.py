#!/usr/bin/env python3
"""
Standalone Replit FastAPI Backend
No external imports - everything is self-contained
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
from typing import List, Dict, Any
import random
from datetime import datetime, timedelta
import uvicorn

# Create FastAPI app
app = FastAPI(title="E-commerce Data Pipeline API", version="1.0.0")

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins for Replit
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mock data generation for Replit (no database dependency)
def generate_mock_data():
    """Generate mock data for Replit deployment"""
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
    
    # Generate mock orders
    orders = []
    customers = [
        "John Smith", "Emma Johnson", "Michael Brown", "Sarah Davis", "David Wilson",
        "Lisa Anderson", "James Taylor", "Jennifer Martinez", "Robert Garcia", "Amanda Rodriguez"
    ]
    
    for i, customer in enumerate(customers):
        customer_id = i + 1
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
                "CustomerName": customer,
                "ProductID": product["id"],
                "ProductName": product["name"],
                "Category": product["category"],
                "Quantity": quantity,
                "Amount_USD": amount,
                "OrderDate": order_date
            })
    
    return orders, products, customers

# Generate initial data
orders_data, products_data, customers_data = generate_mock_data()

@app.get("/")
async def root():
    return {
        "message": "E-commerce Data Pipeline API", 
        "version": "1.0.0",
        "status": "Running on Replit",
        "timestamp": datetime.now().isoformat()
    }

@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "orders_count": len(orders_data),
        "products_count": len(products_data),
        "customers_count": len(customers_data)
    }

@app.get("/orders")
async def get_orders(limit: int = 50, offset: int = 0):
    """Get mock orders data"""
    end = offset + limit
    return orders_data[offset:end]

@app.get("/products")
async def get_products():
    """Get mock products data"""
    return products_data

@app.get("/customers")
async def get_customers():
    """Get mock customers data"""
    return customers_data

@app.get("/aggregates")
async def get_aggregates():
    """Get aggregated analytics data"""
    total_revenue = sum(order["Amount_USD"] for order in orders_data)
    total_orders = len(orders_data)
    total_customers = len(customers_data)
    total_products = len(products_data)
    
    # Generate performance metrics
    performance_metrics = {
        "data_quality": random.uniform(85, 98),
        "processing_efficiency": random.uniform(80, 95),
        "system_uptime": random.uniform(95, 99.9),
        "pipeline_health": random.uniform(88, 96),
        "business_impact": random.uniform(82, 92),
        "cost_efficiency": random.uniform(78, 90),
        "innovation_score": random.uniform(75, 88),
        "throughput": random.randint(8000, 15000),
        "latency": random.randint(20, 60),
        "error_rate": random.uniform(0.1, 2.0),
        "data_velocity": random.randint(10000, 20000)
    }
    
    return {
        "summary": {
            "total_orders": total_orders,
            "total_revenue": round(total_revenue, 2),
            "total_customers": total_customers,
            "total_products": total_products
        },
        "performance": performance_metrics,
        "data_generated_at": datetime.now().isoformat(),
        "deployment": "Replit"
    }

@app.get("/refresh")
async def refresh_data():
    """Refresh mock data"""
    global orders_data, products_data, customers_data
    orders_data, products_data, customers_data = generate_mock_data()
    return {"message": "Data refreshed successfully", "timestamp": datetime.now().isoformat()}

if __name__ == "__main__":
    print("🚀 Starting E-commerce Data Pipeline Backend on Replit...")
    print("📍 API will be available at: http://localhost:8000")
    print("📊 API Documentation at: http://localhost:8000/docs")
    print("🔍 Health check at: http://localhost:8000/health")
    
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000,
        log_level="info"
    )

