# E-commerce Data Pipeline

A fully automated, free e-commerce data pipeline that fetches fake orders, processes them, and provides real-time analytics through a modern web dashboard.

## 🚀 Features

- **Data Ingestion**: Fetches 500 fake orders from RandomUser API
- **Data Enrichment**: Adds products, quantities, amounts, and order dates
- **Data Storage**: Uses DuckDB as a local data warehouse
- **API Backend**: FastAPI with RESTful endpoints
- **Real-time Dashboard**: React + Tailwind + Plotly with auto-refresh
- **Automation**: Prefect scheduling for data pipeline
- **Audit Trail**: Raw CSV snapshots for data lineage

## 📁 Project Structure

```
ecommerce_pipeline/
├── data/
│   ├── raw/                    # Raw CSV snapshots
│   │   ├── orders_raw.csv
│   │   ├── customers_raw.csv
│   │   └── products_raw.csv
│   └── ecommerce.duckdb        # DuckDB data warehouse
├── scripts/
│   ├── ingestion.py            # Data ingestion and processing
│   └── automation.py           # Prefect automation
├── backend/
│   └── api.py                  # FastAPI backend
├── frontend/
│   ├── src/
│   │   ├── components/         # React chart components
│   │   ├── App.jsx            # Main dashboard
│   │   └── api.js             # API service
│   └── package.json
├── start_backend.py            # Backend startup script
├── start_frontend.py           # Frontend startup script
└── requirements.txt
```

## 🛠️ Installation

### Prerequisites

- Python 3.8+
- Node.js 16+
- npm or yarn

### 1. Clone and Setup

```bash
# Navigate to project directory
cd ecommerce_pipeline

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install Python dependencies
pip install -r requirements.txt
```

### 2. Setup Frontend

```bash
# Navigate to frontend directory
cd frontend

# Install Node.js dependencies
npm install

# Return to project root
cd ..
```

## 🚀 Quick Start

### 1. Run Data Ingestion

```bash
# Generate initial data
python scripts/ingestion.py
```

### 2. Start Backend API

```bash
# Start FastAPI server
python start_backend.py
```

The API will be available at:
- **API**: http://localhost:8000
- **Documentation**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health

### 3. Start Frontend Dashboard

```bash
# In a new terminal, start React development server
python start_frontend.py
```

The dashboard will be available at:
- **Dashboard**: http://localhost:3000

## 📊 API Endpoints

### GET /orders
Get latest orders with customer and product information.

**Parameters:**
- `limit` (int, optional): Number of orders to return (default: 50)
- `offset` (int, optional): Number of orders to skip (default: 0)

**Response:**
```json
{
  "orders": [
    {
      "OrderID": 1,
      "OrderDate": "2025-08-28",
      "CustomerName": "John Doe",
      "ProductName": "Laptop",
      "Category": "Electronics",
      "Quantity": 2,
      "Amount_USD": 1500.00
    }
  ],
  "total_count": 1,
  "limit": 50,
  "offset": 0
}
```

### GET /aggregates
Get aggregated metrics and analytics.

**Response:**
```json
{
  "summary": {
    "total_revenue": 125000.00,
    "total_orders": 500,
    "avg_order_value": 250.00
  },
  "top_products": [...],
  "category_breakdown": [...],
  "revenue_over_time": [...],
  "top_customers": [...]
}
```

### GET /health
Health check endpoint.

## 📈 Dashboard Features

- **Real-time Metrics**: Total revenue, orders, and average order value
- **Revenue Trends**: 30-day revenue visualization
- **Product Analytics**: Top products by revenue
- **Category Breakdown**: Revenue distribution by category
- **Latest Orders**: Real-time order table
- **Auto-refresh**: Updates every 30 seconds

## 🔄 Automation

### Using Prefect (Recommended)

```bash
# Run pipeline manually
python scripts/automation.py

# Start Prefect server (optional)
prefect server start

# Deploy flow for scheduling
prefect deployment build scripts/automation.py:ecommerce_pipeline -n "hourly-pipeline"
prefect deployment apply ecommerce_pipeline-deployment.yaml
```

### Using Cron (Alternative)

Add to your crontab:
```bash
# Run every hour
0 * * * * cd /path/to/ecommerce_pipeline && python scripts/ingestion.py
```

## 🗄️ Database Schema

### orders_fact
- OrderID (Primary Key)
- CustomerID (Foreign Key)
- ProductID (Foreign Key)
- Quantity
- Amount_USD
- OrderDate

### customers_dim
- CustomerID (Primary Key)
- CustomerName

### products_dim
- ProductID (Primary Key)
- ProductName
- Category

## 🔧 Configuration

### Environment Variables

Create a `.env` file for custom configuration:
```env
# API Configuration
API_HOST=0.0.0.0
API_PORT=8000

# Database Configuration
DB_PATH=data/ecommerce.duckdb

# Frontend Configuration
REACT_APP_API_URL=http://localhost:8000
```

## 🧪 Testing

### Test API Endpoints

```bash
# Test health endpoint
curl http://localhost:8000/health

# Test orders endpoint
curl http://localhost:8000/orders?limit=5

# Test aggregates endpoint
curl http://localhost:8000/aggregates
```

### Test Frontend

```bash
# Run frontend tests
cd frontend
npm test
```

## 📝 Data Sources

- **RandomUser API**: https://randomuser.me/api/ (Free)
- **Product Data**: Generated locally with realistic categories
- **Order Data**: Enriched with random quantities and amounts

## 🔒 Security

- CORS enabled for localhost development
- No sensitive data stored
- All APIs are read-only
- Local DuckDB database

## 🚨 Troubleshooting

### Common Issues

1. **Port already in use**
   ```bash
   # Kill process on port 8000
   lsof -ti:8000 | xargs kill -9
   ```

2. **Frontend not connecting to backend**
   - Ensure backend is running on http://localhost:8000
   - Check CORS settings in `backend/api.py`

3. **Database not found**
   ```bash
   # Run ingestion to create database
   python scripts/ingestion.py
   ```

4. **Node modules missing**
   ```bash
   cd frontend
   npm install
   ```

## 📈 Performance

- **Data Processing**: ~500 orders in <5 seconds
- **API Response**: <100ms for most queries
- **Dashboard Load**: <2 seconds initial load
- **Auto-refresh**: 30-second intervals

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- RandomUser API for fake user data
- DuckDB for fast analytical database
- FastAPI for modern Python web framework
- React + Plotly for interactive visualizations
- Tailwind CSS for beautiful styling
