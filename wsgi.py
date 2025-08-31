#!/usr/bin/env python3
"""
WSGI entry point for PythonAnywhere
This file allows PythonAnywhere to serve your FastAPI application
"""

from main import app

# For WSGI compatibility, we need to expose the ASGI app
# PythonAnywhere will handle the ASGI to WSGI conversion
application = app
