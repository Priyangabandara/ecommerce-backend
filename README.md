# 🐍 E-commerce Pipeline Backend

## 🚀 Deploy to Replit

This is the **backend repository** for the E-commerce Data Pipeline, designed to be deployed on Replit.

## 📁 Repository Structure

```
ecommerce-backend/
├── main.py                 # 🐍 FastAPI Entry Point
├── requirements.txt        # 📦 Python Dependencies
├── .replit                # ⚙️ Replit Configuration
├── replit.nix            # 🔧 Replit Environment
├── .python-version       # 🐍 Python Version
└── README.md             # 📖 This File
```

## 🎯 Quick Deploy to Replit

### 1. Create Replit Project
- Go to [Replit](https://replit.com)
- Click "Create Repl"
- Choose "Python" template
- Name: `ecommerce-pipeline-backend`

### 2. Upload Files
- Upload all files from this repository
- Ensure `main.py` is in the root directory

### 3. Run Backend
- Click "Run" button
- Backend will start automatically
- Server runs on port 8000

## 🌐 API Endpoints

```
GET /                    # API Information
GET /api/test           # Test endpoint
GET /health             # Health check
GET /orders             # Get orders
GET /products           # Get products
GET /aggregates         # Get aggregates
GET /dashboard-metrics  # Dashboard data
GET /real-time-data     # Real-time metrics
```

## 🔧 Requirements Met

- ✅ **Code starts from main.py**
- ✅ **Includes requirements.txt**
- ✅ **Runs with host=0.0.0.0**
- ✅ **Runs on port=8000**
- ✅ **Uses standard FastAPI libraries**
- ✅ **Returns JSON at /api/test**
- ✅ **No OS-specific dependencies**

## 📱 Frontend Integration

The frontend will be deployed separately on Vercel and will connect to this Replit backend.

## 🚀 Production URL

Once deployed, your backend will be available at:
```
https://your-repl-name.your-username.replit.co
```

---

**🎉 Ready for Replit deployment!**
