# 🚀 E-commerce Data Pipeline Backend

## 📋 Overview
FastAPI-based backend service for the E-commerce Data Pipeline project. Provides RESTful API endpoints for data analytics and pipeline monitoring.

## 🛠️ Tech Stack
- **FastAPI** - Modern, fast web framework for building APIs
- **DuckDB** - In-process analytical database
- **Pandas** - Data manipulation and analysis
- **Uvicorn** - ASGI server for FastAPI

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- pip

### Installation
```bash
# Clone the repository
git clone https://github.com/Priyangabandara/dataB.git
cd dataB

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Running the Server
```bash
# Start the backend server
python start_backend.py
```

The API will be available at: http://localhost:8000

## 📊 API Endpoints

### Core Endpoints
- `GET /` - API information
- `GET /orders` - Get orders data
- `GET /aggregates` - Get aggregated analytics data
- `GET /health` - Health check

### API Documentation
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 🗄️ Database
- **DuckDB**: In-process analytical database
- **Data Source**: CSV files in the `data/` directory
- **Auto-generation**: Fresh data generation from RandomUser API

## 🔧 Configuration
- **Port**: 8000 (configurable in start_backend.py)
- **CORS**: Enabled for frontend integration
- **Auto-reload**: Development mode with file watching

## 📁 Project Structure
```
backend/
├── api.py              # Main FastAPI application
├── __pycache__/        # Python cache
└── package-lock.json   # Node.js dependencies (if any)

data/                   # Data files
├── ecommerce.duckdb    # DuckDB database
├── orders.csv          # Orders data
└── raw/                # Raw data files

requirements.txt        # Python dependencies
start_backend.py        # Server startup script
```

## 🌟 Features
- **Real-time Data**: Live data generation and updates
- **Performance Metrics**: Comprehensive pipeline monitoring
- **RESTful API**: Standard HTTP endpoints
- **CORS Support**: Frontend integration ready
- **Auto-refresh**: Configurable data refresh intervals

## 🔍 Monitoring
- **Health Checks**: `/health` endpoint
- **Performance Metrics**: Data quality, efficiency, uptime
- **Real-time Updates**: Live data streaming

## 📝 License
This project is part of the E-commerce Data Pipeline initiative.

