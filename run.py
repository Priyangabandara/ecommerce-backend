#!/usr/bin/env python3
"""
Replit-Optimized FastAPI Server
High-performance backend for ecommerce pipeline
"""
import os
import json
import random
from datetime import datetime, timedelta
from typing import List, Dict, Any
from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel
import uvicorn

# Initialize FastAPI app
app = FastAPI(
    title="Ecommerce Pipeline API",
    description="High-performance backend for data engineering pipeline",
    version="1.0.0"
)

# CORS middleware for frontend integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Data models
class Order(BaseModel):
    id: int
    customer: str
    amount: float
    product: str
    timestamp: str

class Product(BaseModel):
    id: int
    name: str
    price: float
    category: str

class DashboardMetrics(BaseModel):
    total_revenue: float
    total_orders: int
    total_customers: int
    avg_order_value: float
    system_health: float
    data_quality: float
    processing_efficiency: float
    timestamp: str

# Sample data
data = {
    "orders": [
        {"id": 1, "customer": "John Smith", "amount": 1200.50, "product": "Laptop", "timestamp": "2024-01-15T10:30:00Z"},
        {"id": 2, "customer": "Emma Wilson", "amount": 800.25, "product": "Phone", "timestamp": "2024-01-15T11:15:00Z"},
        {"id": 3, "customer": "Mike Johnson", "amount": 150.75, "product": "Headphones", "timestamp": "2024-01-15T12:00:00Z"},
        {"id": 4, "customer": "Sarah Davis", "amount": 2500.00, "product": "Gaming PC", "timestamp": "2024-01-15T13:45:00Z"},
        {"id": 5, "customer": "Alex Brown", "amount": 95.99, "product": "Mouse", "timestamp": "2024-01-15T14:20:00Z"}
    ],
    "products": [
        {"id": 1, "name": "Laptop", "price": 1200.50, "category": "Computers"},
        {"id": 2, "name": "Phone", "price": 800.25, "category": "Mobile"},
        {"id": 3, "name": "Headphones", "price": 150.75, "category": "Audio"},
        {"id": 4, "name": "Gaming PC", "price": 2500.00, "category": "Computers"},
        {"id": 5, "name": "Mouse", "price": 95.99, "category": "Accessories"}
    ]
}

@app.get("/")
async def root():
    """Root endpoint with API information"""
    return {
        "message": "Ecommerce Pipeline API",
        "version": "1.0.0",
        "status": "running",
        "timestamp": datetime.now().isoformat(),
        "endpoints": [
            "/health",
            "/orders",
            "/products", 
            "/aggregates",
            "/dashboard-metrics",
            "/real-time-data"
        ]
    }

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "uptime": "running"
    }

@app.get("/orders", response_model=List[Order])
async def get_orders():
    """Get all orders"""
    return data["orders"]

@app.get("/products", response_model=List[Product])
async def get_products():
    """Get all products"""
    return data["products"]

@app.get("/aggregates")
async def get_aggregates():
    """Get aggregated data"""
    orders = data["orders"]
    total_revenue = sum(order["amount"] for order in orders)
    total_orders = len(orders)
    unique_customers = len(set(order["customer"] for order in orders))
    avg_order_value = total_revenue / total_orders if total_orders > 0 else 0
    
    return {
        "total_revenue": round(total_revenue, 2),
        "total_orders": total_orders,
        "total_customers": unique_customers,
        "avg_order_value": round(avg_order_value, 2),
        "timestamp": datetime.now().isoformat()
    }

@app.get("/dashboard-metrics", response_model=DashboardMetrics)
async def get_dashboard_metrics():
    """Get comprehensive dashboard metrics"""
    orders = data["orders"]
    total_revenue = sum(order["amount"] for order in orders)
    total_orders = len(orders)
    unique_customers = len(set(order["customer"] for order in orders))
    avg_order_value = total_revenue / total_orders if total_orders > 0 else 0
    
    # Simulate real-time metrics
    system_health = round(85 + random.random() * 15, 1)
    data_quality = round(80 + random.random() * 15, 1)
    processing_efficiency = round(75 + random.random() * 20, 1)
    
    return DashboardMetrics(
        total_revenue=round(total_revenue, 2),
        total_orders=total_orders,
        total_customers=unique_customers,
        avg_order_value=round(avg_order_value, 2),
        system_health=system_health,
        data_quality=data_quality,
        processing_efficiency=processing_efficiency,
        timestamp=datetime.now().isoformat()
    )

@app.get("/real-time-data")
async def get_real_time_data():
    """Get real-time streaming data for charts"""
    # Simulate real-time metrics
    metrics = {
        "system_uptime": [85 + random.random() * 10 for _ in range(6)],
        "data_quality": [78 + random.random() * 10 for _ in range(6)],
        "processing_efficiency": [82 + random.random() * 10 for _ in range(6)],
        "business_impact": [75 + random.random() * 10 for _ in range(6)],
        "pipeline_health": round(85 + random.random() * 15, 1),
        "data_quality_score": round(80 + random.random() * 15, 1),
        "timestamp": datetime.now().isoformat()
    }
    return metrics

@app.get("/orders/{order_id}")
async def get_order(order_id: int):
    """Get specific order by ID"""
    for order in data["orders"]:
        if order["id"] == order_id:
            return order
    raise HTTPException(status_code=404, detail="Order not found")

@app.get("/products/{product_id}")
async def get_product(product_id: int):
    """Get specific product by ID"""
    for product in data["products"]:
        if product["id"] == product_id:
            return product
    raise HTTPException(status_code=404, detail="Product not found")

if __name__ == "__main__":
    # Get port from Replit environment or default to 8000
    port = int(os.environ.get("PORT", 8000))
    
    print("🚀 Starting Replit-Optimized FastAPI Server...")
    print(f"📍 Server will run on port {port}")
    print("✅ Ready for frontend integration!")
    
    # Run with uvicorn for optimal performance
    uvicorn.run(
        "run:app",
        host="0.0.0.0",
        port=port,
        reload=False,  # Disable reload for production
        log_level="info"
    )

