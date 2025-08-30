#!/usr/bin/env python3
"""
Startup script for the React frontend development server
"""
import subprocess
import os
import sys

def start_frontend():
    """Start the React development server"""
    frontend_dir = os.path.join(os.path.dirname(__file__), 'frontend')
    
    if not os.path.exists(frontend_dir):
        print("❌ Frontend directory not found!")
        return False
    
    print("🚀 Starting E-commerce Dashboard Frontend...")
    print("📍 Dashboard will be available at: http://localhost:3000")
    print("🔄 Auto-refresh enabled for development")
    print("\nPress Ctrl+C to stop the server\n")
    
    try:
        # Change to frontend directory and start the development server
        subprocess.run([
            "npm", "start"
        ], cwd=frontend_dir, check=True)
    except subprocess.CalledProcessError as e:
        print(f"❌ Error starting frontend: {e}")
        return False
    except KeyboardInterrupt:
        print("\n🛑 Frontend server stopped")
        return True
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return False

if __name__ == "__main__":
    start_frontend()
