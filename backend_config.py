#!/usr/bin/env python3
"""
Backend Configuration for Replit Deployment
Environment-specific settings and optimizations
"""
import os
from typing import Dict, Any

class BackendConfig:
    """Configuration class for backend settings"""
    
    def __init__(self):
        self.environment = os.environ.get('ENVIRONMENT', 'development')
        self.is_replit = 'REPL_ID' in os.environ
        self.debug = os.environ.get('DEBUG', 'false').lower() == 'true'
        
    @property
    def database_url(self) -> str:
        """Get database URL based on environment"""
        if self.is_replit:
            # Use Replit's built-in database or external service
            return os.environ.get('DATABASE_URL', 'sqlite:///./replit_data.db')
        else:
            return os.environ.get('DATABASE_URL', 'sqlite:///./local_data.db')
    
    @property
    def redis_url(self) -> str:
        """Get Redis URL for caching"""
        if self.is_replit:
            return os.environ.get('REDIS_URL', 'redis://localhost:6379')
        else:
            return os.environ.get('REDIS_URL', 'redis://localhost:6379')
    
    @property
    def cors_origins(self) -> list:
        """Get CORS origins based on environment"""
        if self.is_replit:
            return [
                "https://*.repl.co",
                "https://*.replit.dev",
                "http://localhost:3000",
                "http://localhost:5173"
            ]
        else:
            return ["*"]
    
    @property
    def api_settings(self) -> Dict[str, Any]:
        """Get API settings"""
        return {
            "title": "Ecommerce Pipeline API",
            "description": "High-performance backend for data engineering pipeline",
            "version": "1.0.0",
            "debug": self.debug,
            "docs_url": "/docs" if self.debug else None,
            "redoc_url": "/redoc" if self.debug else None,
            "openapi_url": "/openapi.json" if self.debug else None
        }
    
    @property
    def server_settings(self) -> Dict[str, Any]:
        """Get server settings"""
        return {
            "host": "0.0.0.0",
            "port": int(os.environ.get('PORT', 8000)),
            "reload": self.debug and not self.is_replit,
            "log_level": "debug" if self.debug else "info",
            "access_log": self.debug
        }
    
    @property
    def security_settings(self) -> Dict[str, Any]:
        """Get security settings"""
        return {
            "secret_key": os.environ.get('SECRET_KEY', 'your-secret-key-change-in-production'),
            "algorithm": "HS256",
            "access_token_expire_minutes": 30,
            "cors_allow_credentials": True,
            "cors_allow_methods": ["*"],
            "cors_allow_headers": ["*"]
        }
    
    def get_logging_config(self) -> Dict[str, Any]:
        """Get logging configuration"""
        return {
            "version": 1,
            "disable_existing_loggers": False,
            "formatters": {
                "default": {
                    "format": "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
                }
            },
            "handlers": {
                "default": {
                    "formatter": "default",
                    "class": "logging.StreamHandler",
                    "stream": "ext://sys.stdout"
                }
            },
            "root": {
                "level": "DEBUG" if self.debug else "INFO",
                "handlers": ["default"]
            }
        }

# Global configuration instance
config = BackendConfig()

# Export configuration
__all__ = ['BackendConfig', 'config']
