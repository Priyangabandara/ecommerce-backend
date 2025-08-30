#!/usr/bin/env python3
"""
Replit Startup Script
Ensures proper environment setup and FastAPI compatibility
"""
import os
import sys
import subprocess
import time

def check_dependencies():
    """Check if required packages are installed"""
    required_packages = [
        'fastapi',
        'uvicorn',
        'pandas',
        'pydantic'
    ]
    
    missing_packages = []
    for package in required_packages:
        try:
            __import__(package)
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        print(f"❌ Missing packages: {', '.join(missing_packages)}")
        print("📦 Installing required packages...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements_replit.txt"])
            print("✅ Packages installed successfully!")
        except subprocess.CalledProcessError:
            print("❌ Failed to install packages. Please check requirements_replit.txt")
            return False
    else:
        print("✅ All required packages are installed!")
    
    return True

def setup_environment():
    """Setup Replit environment variables"""
    # Set default port for Replit
    if 'PORT' not in os.environ:
        os.environ['PORT'] = '8000'
    
    # Set Python path
    repl_home = os.environ.get('REPL_HOME', '.')
    python_path = os.environ.get('PYTHONPATH', '')
    os.environ['PYTHONPATH'] = f"{python_path}:{repl_home}"
    
    print(f"🌍 Environment setup complete!")
    print(f"📍 Port: {os.environ['PORT']}")
    print(f"🐍 Python path: {os.environ['PYTHONPATH']}")

def start_server():
    """Start the FastAPI server"""
    print("🚀 Starting Ecommerce Pipeline API Server...")
    print("⚡ Optimized for Replit deployment")
    
    try:
        # Import and run the main application
        from run import app
        import uvicorn
        
        port = int(os.environ.get("PORT", 8000))
        
        print(f"📍 Server starting on port {port}")
        print("🔗 API will be available at:")
        print(f"   - Local: http://localhost:{port}")
        print(f"   - Replit: https://{os.environ.get('REPL_SLUG', 'your-repl')}.{os.environ.get('REPL_OWNER', 'user')}.repl.co")
        print("📚 API Documentation: /docs")
        print("🔍 Health Check: /health")
        
        # Start the server
        uvicorn.run(
            app,
            host="0.0.0.0",
            port=port,
            reload=False,
            log_level="info"
        )
        
    except ImportError as e:
        print(f"❌ Import error: {e}")
        print("💡 Make sure all dependencies are installed")
    except Exception as e:
        print(f"❌ Server error: {e}")
        print("💡 Check the logs for more details")

if __name__ == "__main__":
    print("🔧 Replit Environment Setup")
    print("=" * 40)
    
    # Check and install dependencies
    if not check_dependencies():
        sys.exit(1)
    
    # Setup environment
    setup_environment()
    
    print("\n🚀 Starting Server...")
    print("=" * 40)
    
    # Start the server
    start_server()

