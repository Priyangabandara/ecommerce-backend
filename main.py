#!/usr/bin/env python3
"""
Main Entry Point for Replit
FastAPI backend server for ecommerce pipeline
"""
import os
import json
import random
from datetime import datetime, timedelta
from typing import List, Dict, Any
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel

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
            "/api/test",
            "/orders",
            "/products", 
            "/aggregates",
            "/dashboard-metrics",
            "/real-time-data"
        ]
    }

@app.get("/api/test")
async def test_endpoint():
    """Test endpoint as requested for Replit compliance"""
    return {
        "message": "API is working correctly!",
        "status": "success",
        "timestamp": datetime.now().isoformat(),
        "data": {
            "test_value": "Hello from Replit!",
            "random_number": random.randint(1, 100),
            "server_info": "FastAPI on Replit"
        }
    }

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "uptime": "running"
    }

@app.get("/orders")
async def get_orders():
    """Get all orders"""
    return {"orders": data["orders"]}

@app.get("/products")
async def get_products():
    """Get all products"""
    return {"products": data["products"]}

@app.get("/aggregates")
async def get_aggregates():
    """Get aggregated data"""
    total_revenue = sum(order["amount"] for order in data["orders"])
    total_orders = len(data["orders"])
    avg_order_value = total_revenue / total_orders if total_orders > 0 else 0
    
    return {
        "total_revenue": round(total_revenue, 2),
        "total_orders": total_orders,
        "avg_order_value": round(avg_order_value, 2),
        "timestamp": datetime.now().isoformat()
    }

@app.get("/dashboard-metrics")
async def get_dashboard_metrics():
    """Get dashboard metrics for frontend"""
    total_revenue = sum(order["amount"] for order in data["orders"])
    total_orders = len(data["orders"])
    avg_order_value = total_revenue / total_orders if total_orders > 0 else 0
    
    return DashboardMetrics(
        total_revenue=round(total_revenue, 2),
        total_orders=total_orders,
        total_customers=len(set(order["customer"] for order in data["orders"])),
        avg_order_value=round(avg_order_value, 2),
        system_health=random.uniform(85, 99),
        data_quality=random.uniform(90, 100),
        processing_efficiency=random.uniform(80, 95),
        timestamp=datetime.now().isoformat()
    )

@app.get("/real-time-data")
async def get_real_time_data():
    """Get real-time streaming data"""
    return {
        "orders_processed": random.randint(100, 1000),
        "data_velocity": random.randint(1000, 5000),
        "system_latency": random.uniform(5, 20),
        "error_rate": random.uniform(0.1, 2.0),
        "timestamp": datetime.now().isoformat()
    }

if __name__ == "__main__":
    import uvicorn
    
    # Get port from environment or default to 8000
    port = int(os.environ.get("PORT", 8000))
    
    print("🚀 Starting Ecommerce Pipeline API Server...")
    print(f"📍 Server will run on port {port}")
    print("✅ Ready for frontend integration!")
    print("🌐 Compatible with PythonAnywhere deployment!")
    
    # Run with uvicorn for optimal performance
    uvicorn.run(
        app,
        host="127.0.0.1",  # PythonAnywhere compatible
        port=port,
        reload=False,  # Disable reload for production
        log_level="info"
    )
