#!/usr/bin/env python3
"""
E-commerce Data Pipeline Backend - Replit Compatible
Single file deployment - no imports, no dependencies
"""
import json
import random
from datetime import datetime, timedelta
from http.server import HTTPServer, BaseHTTPRequestHandler
import urllib.parse

# Mock data generation
def generate_mock_data():
    products = [
        {"id": 1, "name": "Laptop", "category": "Electronics", "price": 1200},
        {"id": 2, "name": "Smartphone", "category": "Electronics", "price": 800},
        {"id": 3, "name": "Headphones", "category": "Electronics", "price": 150},
        {"id": 4, "name": "Coffee Maker", "category": "Home & Garden", "price": 200},
        {"id": 5, "name": "Running Shoes", "category": "Sports", "price": 120}
    ]
    
    customers = ["John Smith", "Emma Johnson", "Michael Brown", "Sarah Davis", "David Wilson"]
    
    orders = []
    for i, customer in enumerate(customers):
        customer_id = i + 1
        num_orders = random.randint(1, 3)
        for j in range(num_orders):
            product = random.choice(products)
            quantity = random.randint(1, 5)
            amount = product["price"] * quantity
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

class EcommerceAPI(BaseHTTPRequestHandler):
    def do_GET(self):
        # Global variables for data modification
        global orders_data, products_data, customers_data
        
        # Parse URL and query parameters
        parsed_path = urllib.parse.urlparse(self.path)
        path = parsed_path.path
        query_params = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
        
        # Set CORS headers
        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()
        
        # Route handling
        if path == '/':
            response = {
                "message": "E-commerce Data Pipeline API",
                "version": "1.0.0",
                "status": "Running on Replit",
                "timestamp": datetime.now().isoformat()
            }
        elif path == '/health':
            response = {
                "status": "healthy",
                "timestamp": datetime.now().isoformat(),
                "orders_count": len(orders_data),
                "products_count": len(products_data),
                "customers_count": len(customers_data)
            }
        elif path == '/orders':
            limit = int(query_params.get('limit', [50])[0])
            offset = int(query_params.get('offset', [0])[0])
            end = offset + limit
            response = orders_data[offset:end]
        elif path == '/products':
            response = products_data
        elif path == '/customers':
            response = customers_data
        elif path == '/aggregates':
            total_revenue = sum(order["Amount_USD"] for order in orders_data)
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
            
            response = {
                "summary": {
                    "total_orders": len(orders_data),
                    "total_revenue": round(total_revenue, 2),
                    "total_customers": len(customers_data),
                    "total_products": len(products_data)
                },
                "performance": performance_metrics,
                "data_generated_at": datetime.now().isoformat(),
                "deployment": "Replit"
            }
        elif path == '/refresh':
            orders_data, products_data, customers_data = generate_mock_data()
            response = {"message": "Data refreshed successfully", "timestamp": datetime.now().isoformat()}
        else:
            response = {"error": "Endpoint not found", "path": path}
        
        # Send response
        self.wfile.write(json.dumps(response, indent=2).encode())
    
    def do_OPTIONS(self):
        # Handle CORS preflight
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()

def run_server():
    print("🚀 Starting E-commerce Data Pipeline Backend on Replit...")
    print("📍 API will be available at: http://localhost:8000")
    print("📊 Available endpoints:")
    print("   - GET / - API information")
    print("   - GET /health - Health check")
    print("   - GET /orders - Get orders data")
    print("   - GET /products - Get products data")
    print("   - GET /customers - Get customers data")
    print("   - GET /aggregates - Get analytics data")
    print("   - GET /refresh - Refresh mock data")
    print("\n🔍 Health check at: http://localhost:8000/health")
    
    server_address = ('', 8000)
    httpd = HTTPServer(server_address, EcommerceAPI)
    print("✅ Server started successfully!")
    httpd.serve_forever()

if __name__ == "__main__":
    run_server()
