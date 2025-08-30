#!/usr/bin/env python3
"""
Ultra-Simple Server Runner
No frameworks, no detection, just pure Python
"""
import json
import random
from datetime import datetime, timedelta
from http.server import HTTPServer, BaseHTTPRequestHandler
import urllib.parse

# Simple data
data = {
    "orders": [
        {"id": 1, "customer": "John", "amount": 1200, "product": "Laptop"},
        {"id": 2, "customer": "Emma", "amount": 800, "product": "Phone"},
        {"id": 3, "customer": "Mike", "amount": 150, "product": "Headphones"}
    ],
    "products": [
        {"id": 1, "name": "Laptop", "price": 1200},
        {"id": 2, "name": "Phone", "price": 800},
        {"id": 3, "name": "Headphones", "price": 150}
    ]
}

class SimpleHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        
        path = self.path
        
        if path == '/':
            response = {"message": "Simple API", "time": datetime.now().isoformat()}
        elif path == '/health':
            response = {"status": "ok", "time": datetime.now().isoformat()}
        elif path == '/orders':
            response = data["orders"]
        elif path == '/products':
            response = data["products"]
        elif path == '/aggregates':
            total = sum(order["amount"] for order in data["orders"])
            response = {
                "total_revenue": total,
                "total_orders": len(data["orders"]),
                "time": datetime.now().isoformat()
            }
        else:
            response = {"error": "Not found"}
        
        self.wfile.write(json.dumps(response).encode())
    
    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, OPTIONS')
        self.end_headers()

print("🚀 Starting Ultra-Simple Server...")
print("📍 Will run on port 8000")

server = HTTPServer(('', 8000), SimpleHandler)
print("✅ Server ready!")
server.serve_forever()
