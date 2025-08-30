#!/usr/bin/env python3
"""
Main Entry Point for Replit
Imports and runs the FastAPI application
"""
import os
import sys
import subprocess

def install_dependencies():
    """Install required packages if not available"""
    try:
        import fastapi
        import uvicorn
        print("✅ All dependencies are already installed!")
        return True
    except ImportError:
        print("📦 Installing required dependencies...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements_replit.txt"])
            print("✅ Dependencies installed successfully!")
            return True
        except subprocess.CalledProcessError:
            print("❌ Failed to install dependencies. Please check requirements_replit.txt")
            return False

def start_server():
    """Start the FastAPI server"""
    try:
        # Import after ensuring dependencies are installed
        import uvicorn
        from run import app
        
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
        
    except ImportError as e:
        print(f"❌ Import error: {e}")
        print("💡 Please ensure all dependencies are installed")
    except Exception as e:
        print(f"❌ Server error: {e}")
        print("💡 Check the logs for more details")

if __name__ == "__main__":
    print("🔧 Replit Environment Setup")
    print("=" * 40)
    
    # Install dependencies if needed
    if install_dependencies():
        print("\n🚀 Starting Server...")
        print("=" * 40)
        start_server()
    else:
        print("❌ Cannot start server without dependencies")
        sys.exit(1)
