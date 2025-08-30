#!/usr/bin/env python3
"""
Startup script for the FastAPI backend server
Compatible with Replit deployment
"""
import uvicorn
import os
import sys

# Add the current directory to the path for Replit compatibility
sys.path.append(os.path.dirname(__file__))

if __name__ == "__main__":
    print("🚀 Starting E-commerce Data Pipeline Backend...")
    print("📍 API will be available at: http://localhost:8000")
    print("📊 API Documentation at: http://localhost:8000/docs")
    print("🔍 Health check at: http://localhost:8000/health")
    print("\nPress Ctrl+C to stop the server\n")
    
    # For Replit, use the direct module path
    uvicorn.run(
        "backend.api:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
