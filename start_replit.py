#!/usr/bin/env python3
"""
Replit-Specific Startup Script
Handles dependency installation and server startup
"""
import os
import sys
import subprocess
import time

def check_python_version():
    """Check Python version compatibility"""
    version = sys.version_info
    print(f"🐍 Python Version: {version.major}.{version.minor}.{version.micro}")
    
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ Python 3.8+ required")
        return False
    
    print("✅ Python version is compatible")
    return True

def install_dependencies():
    """Install required packages"""
    print("📦 Installing dependencies...")
    
    # Try simple requirements first
    requirements_files = ["requirements_simple.txt", "requirements_replit.txt"]
    
    for req_file in requirements_files:
        if os.path.exists(req_file):
            print(f"📋 Using {req_file}")
            try:
                result = subprocess.run([
                    sys.executable, "-m", "pip", "install", "-r", req_file
                ], capture_output=True, text=True)
                
                if result.returncode == 0:
                    print(f"✅ Dependencies installed from {req_file}!")
                    return True
                else:
                    print(f"⚠️  Installation from {req_file} failed: {result.stderr}")
                    continue
                    
            except Exception as e:
                print(f"⚠️  Installation error with {req_file}: {e}")
                continue
    
    print("❌ All installation attempts failed")
    return False

def verify_dependencies():
    """Verify all required packages are available"""
    required_packages = ['fastapi', 'uvicorn', 'pydantic']
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package)
            print(f"✅ {package} is available")
        except ImportError:
            missing_packages.append(package)
            print(f"❌ {package} is missing")
    
    return len(missing_packages) == 0

def start_fastapi_server():
    """Start the FastAPI server"""
    try:
        import uvicorn
        from run import app
        
        # Get port from Replit environment
        port = int(os.environ.get("PORT", 8000))
        
        print(f"🚀 Starting FastAPI server on port {port}")
        print("🔗 API will be available at:")
        print(f"   - Local: http://localhost:{port}")
        print(f"   - Replit: https://{os.environ.get('REPL_SLUG', 'your-repl')}.{os.environ.get('REPL_OWNER', 'user')}.replit.co")
        print("📚 API Documentation: /docs")
        print("🔍 Health Check: /health")
        
        # Start server
        uvicorn.run(
            app,
            host="0.0.0.0",
            port=port,
            reload=False,
            log_level="info"
        )
        
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False
    except Exception as e:
        print(f"❌ Server error: {e}")
        return False

def main():
    """Main startup function"""
    print("🔧 Replit Environment Setup")
    print("=" * 50)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Install dependencies
    if not install_dependencies():
        print("❌ Cannot proceed without dependencies")
        sys.exit(1)
    
    # Verify dependencies
    if not verify_dependencies():
        print("❌ Some dependencies are still missing")
        sys.exit(1)
    
    print("\n🚀 Starting Server...")
    print("=" * 50)
    
    # Start the server
    if not start_fastapi_server():
        sys.exit(1)

if __name__ == "__main__":
    main()
