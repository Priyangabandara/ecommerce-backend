#!/usr/bin/env python3
"""
Main Entry Point for Replit
Imports and runs the FastAPI application
"""
import os
import uvicorn
from run import app

if __name__ == "__main__":
    # Get port from Replit environment or default to 8000
    port = int(os.environ.get("PORT", 8000))
    
    print("🚀 Starting Ecommerce Pipeline API Server...")
    print(f"📍 Server will run on port {port}")
    print("✅ Ready for frontend integration!")
    
    # Run with uvicorn for optimal performance
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=port,
        reload=False,  # Disable reload for production
        log_level="info"
    )
