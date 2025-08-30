#!/usr/bin/env python3
"""
Status script to show the current state of the e-commerce pipeline
"""
import requests
import os
import time
from datetime import datetime

def check_backend():
    """Check if backend is running"""
    try:
        response = requests.get("http://localhost:8000/health", timeout=5)
        if response.status_code == 200:
            data = response.json()
            return True, f"✅ Running (Orders: {data['orders_count']})"
        else:
            return False, f"❌ Error: {response.status_code}"
    except requests.exceptions.ConnectionError:
        return False, "❌ Not running"
    except Exception as e:
        return False, f"❌ Error: {str(e)}"

def check_frontend():
    """Check if frontend is running"""
    try:
        response = requests.get("http://localhost:3000", timeout=5)
        if response.status_code == 200:
            return True, "✅ Running"
        else:
            return False, f"❌ Error: {response.status_code}"
    except requests.exceptions.ConnectionError:
        return False, "❌ Not running"
    except Exception as e:
        return False, f"❌ Error: {str(e)}"

def check_database():
    """Check database status"""
    try:
        import duckdb
        db_path = "data/ecommerce.duckdb"
        if os.path.exists(db_path):
            conn = duckdb.connect(db_path)
            orders_count = conn.execute("SELECT COUNT(*) FROM orders_fact").fetchone()[0]
            conn.close()
            return True, f"✅ Available ({orders_count} orders)"
        else:
            return False, "❌ Database file not found"
    except Exception as e:
        return False, f"❌ Error: {str(e)}"

def check_raw_data():
    """Check raw data files"""
    files = [
        "data/raw/orders_raw.csv",
        "data/raw/customers_raw.csv", 
        "data/raw/products_raw.csv"
    ]
    
    all_exist = True
    total_size = 0
    
    for file_path in files:
        if os.path.exists(file_path):
            size = os.path.getsize(file_path)
            total_size += size
        else:
            all_exist = False
    
    if all_exist:
        return True, f"✅ Available ({total_size} bytes total)"
    else:
        return False, "❌ Missing files"

def main():
    """Display pipeline status"""
    print("🚀 E-commerce Data Pipeline Status")
    print("=" * 50)
    print(f"📅 Checked at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()
    
    # Check components
    backend_ok, backend_status = check_backend()
    frontend_ok, frontend_status = check_frontend()
    db_ok, db_status = check_database()
    raw_ok, raw_status = check_raw_data()
    
    # Display status
    print("🔧 Component Status:")
    print(f"  Backend API:     {backend_status}")
    print(f"  Frontend:        {frontend_status}")
    print(f"  Database:        {db_status}")
    print(f"  Raw Data:        {raw_status}")
    print()
    
    # Summary
    all_ok = all([backend_ok, frontend_ok, db_ok, raw_ok])
    
    if all_ok:
        print("🎉 All components are running!")
        print()
        print("📍 Access URLs:")
        print("  Dashboard:      http://localhost:3000")
        print("  API:           http://localhost:8000")
        print("  API Docs:      http://localhost:8000/docs")
        print("  Health Check:  http://localhost:8000/health")
    else:
        print("⚠️ Some components are not running.")
        print()
        print("💡 To start components:")
        if not backend_ok:
            print("  Backend: python start_backend.py")
        if not frontend_ok:
            print("  Frontend: cd frontend && npm start")
        if not db_ok or not raw_ok:
            print("  Data: python scripts/ingestion.py")
    
    print()
    print("=" * 50)

if __name__ == "__main__":
    main()
