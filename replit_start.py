#!/usr/bin/env python3
"""
Replit-specific startup script for FastAPI backend
"""
import uvicorn
import sys
import os

# Add current directory to Python path
sys.path.append(os.path.dirname(__file__))

# Import the FastAPI app directly
from backend.api import app

if __name__ == "__main__":
    print("🚀 Starting E-commerce Data Pipeline Backend on Replit...")
    print("📍 API will be available at: http://localhost:8000")
    print("📊 API Documentation at: http://localhost:8000/docs")
    
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000,
        log_level="info"
    )
