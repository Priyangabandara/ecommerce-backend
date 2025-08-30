#!/usr/bin/env python3
"""
Test script to verify all components of the e-commerce pipeline
"""
import requests
import json
import time
import os

def test_backend_api():
    """Test the FastAPI backend endpoints"""
    print("🧪 Testing Backend API...")
    
    base_url = "http://localhost:8000"
    
    try:
        # Test health endpoint
        response = requests.get(f"{base_url}/health")
        if response.status_code == 200:
            health_data = response.json()
            print(f"✅ Health check passed: {health_data}")
        else:
            print(f"❌ Health check failed: {response.status_code}")
            return False
        
        # Test orders endpoint
        response = requests.get(f"{base_url}/orders?limit=5")
        if response.status_code == 200:
            orders_data = response.json()
            print(f"✅ Orders endpoint working: {len(orders_data['orders'])} orders returned")
        else:
            print(f"❌ Orders endpoint failed: {response.status_code}")
            return False
        
        # Test aggregates endpoint
        response = requests.get(f"{base_url}/aggregates")
        if response.status_code == 200:
            aggregates_data = response.json()
            print(f"✅ Aggregates endpoint working: Revenue ${aggregates_data['summary']['total_revenue']:,.2f}")
        else:
            print(f"❌ Aggregates endpoint failed: {response.status_code}")
            return False
        
        return True
        
    except requests.exceptions.ConnectionError:
        print("❌ Backend API not running. Please start the backend first.")
        return False
    except Exception as e:
        print(f"❌ Error testing backend: {e}")
        return False

def test_database():
    """Test the DuckDB database"""
    print("\n🗄️ Testing Database...")
    
    try:
        import duckdb
        
        # Check if database file exists
        db_path = "data/ecommerce.duckdb"
        if not os.path.exists(db_path):
            print("❌ Database file not found")
            return False
        
        # Connect and test queries
        conn = duckdb.connect(db_path)
        
        # Test orders table
        result = conn.execute("SELECT COUNT(*) FROM orders_fact").fetchone()[0]
        print(f"✅ Orders table: {result} records")
        
        # Test customers table
        result = conn.execute("SELECT COUNT(*) FROM customers_dim").fetchone()[0]
        print(f"✅ Customers table: {result} records")
        
        # Test products table
        result = conn.execute("SELECT COUNT(*) FROM products_dim").fetchone()[0]
        print(f"✅ Products table: {result} records")
        
        # Test join query
        result = conn.execute("""
            SELECT COUNT(*) 
            FROM orders_fact o 
            JOIN customers_dim c ON o.CustomerID = c.CustomerID 
            JOIN products_dim p ON o.ProductID = p.ProductID
        """).fetchone()[0]
        print(f"✅ Join query: {result} records")
        
        conn.close()
        return True
        
    except Exception as e:
        print(f"❌ Database test failed: {e}")
        return False

def test_raw_data():
    """Test raw CSV files"""
    print("\n📁 Testing Raw Data Files...")
    
    raw_files = [
        "data/raw/orders_raw.csv",
        "data/raw/customers_raw.csv", 
        "data/raw/products_raw.csv"
    ]
    
    for file_path in raw_files:
        if os.path.exists(file_path):
            size = os.path.getsize(file_path)
            print(f"✅ {file_path}: {size} bytes")
        else:
            print(f"❌ {file_path}: Not found")
            return False
    
    return True

def main():
    """Run all tests"""
    print("🚀 E-commerce Pipeline Test Suite")
    print("=" * 50)
    
    # Test raw data files
    raw_data_ok = test_raw_data()
    
    # Test database
    database_ok = test_database()
    
    # Test backend API
    backend_ok = test_backend_api()
    
    # Summary
    print("\n" + "=" * 50)
    print("📊 Test Results Summary:")
    print(f"Raw Data Files: {'✅ PASS' if raw_data_ok else '❌ FAIL'}")
    print(f"Database: {'✅ PASS' if database_ok else '❌ FAIL'}")
    print(f"Backend API: {'✅ PASS' if backend_ok else '❌ FAIL'}")
    
    if all([raw_data_ok, database_ok, backend_ok]):
        print("\n🎉 All tests passed! Pipeline is ready to use.")
        print("\nNext steps:")
        print("1. Start frontend: cd frontend && npm start")
        print("2. Open dashboard: http://localhost:3000")
        print("3. API docs: http://localhost:8000/docs")
    else:
        print("\n⚠️ Some tests failed. Please check the errors above.")
        if not backend_ok:
            print("💡 To start backend: python start_backend.py")

if __name__ == "__main__":
    main()
