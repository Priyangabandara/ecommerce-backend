#!/usr/bin/env python3
"""
Local Development Startup Script
For testing backend locally before Replit deployment
"""
import os
import sys
import uvicorn
from run import app

def setup_local_environment():
    """Setup local development environment"""
    # Set local environment variables
    os.environ['ENVIRONMENT'] = 'development'
    os.environ['DEBUG'] = 'true'
    os.environ['PORT'] = '8000'
    
    print("🔧 Local Development Environment Setup")
    print("=" * 50)
    print(f"🌍 Environment: {os.environ['ENVIRONMENT']}")
    print(f"🐛 Debug Mode: {os.environ['DEBUG']}")
    print(f"📍 Port: {os.environ['PORT']}")
    print("=" * 50)

def start_local_server():
    """Start the FastAPI server locally"""
    print("🚀 Starting Local Development Server...")
    print("📚 API Documentation: http://localhost:8000/docs")
    print("🔍 Health Check: http://localhost:8000/health")
    print("🏠 Root Endpoint: http://localhost:8000/")
    print("=" * 50)
    
    try:
        uvicorn.run(
            app,
            host="127.0.0.1",
            port=8000,
            reload=True,  # Enable reload for development
            log_level="debug",
            access_log=True
        )
    except KeyboardInterrupt:
        print("\n🛑 Server stopped by user")
    except Exception as e:
        print(f"❌ Server error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    setup_local_environment()
    start_local_server()
