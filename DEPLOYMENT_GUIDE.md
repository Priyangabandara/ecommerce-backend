# 🚀 Deployment Guide: Replit Backend + Vercel Frontend

## 📋 Project Structure (Cleaned)

```
ecommerce_pipeline/
├── main.py                 # 🐍 Replit Backend Entry Point
├── requirements.txt        # 📦 Python Dependencies
├── .replit                # ⚙️ Replit Configuration
├── replit.nix            # 🔧 Replit Environment
├── .python-version       # 🐍 Python Version
├── frontend/             # ⚛️ React Frontend
│   ├── src/
│   ├── package.json
│   └── vercel.json
├── data/                 # 📊 Data Files
├── scripts/              # 🔧 Utility Scripts
└── README.md             # 📖 Project Documentation
```

## 🎯 Deployment Overview

- **Backend**: Deploy to Replit (FastAPI)
- **Frontend**: Deploy to Vercel (React)
- **Database**: Local data files (CSV/DuckDB)

## 🐍 Backend Deployment (Replit)

### 1. Replit Setup
- Create new Replit project
- Choose Python template
- Upload project files

### 2. Key Files for Replit
- ✅ `main.py` - Entry point (FastAPI app)
- ✅ `requirements.txt` - Dependencies
- ✅ `.replit` - Configuration
- ✅ `replit.nix` - Environment

### 3. Replit Requirements Met
- ✅ **Code starts from main.py** ✓
- ✅ **Includes requirements.txt** ✓
- ✅ **Runs with host=0.0.0.0** ✓
- ✅ **Runs on port=8000** ✓
- ✅ **Uses standard FastAPI libraries** ✓
- ✅ **Returns JSON at /api/test** ✓
- ✅ **No OS-specific dependencies** ✓

### 4. Backend Endpoints
```
GET /                    # API Info
GET /api/test           # Test endpoint
GET /health             # Health check
GET /orders             # Get orders
GET /products           # Get products
GET /aggregates         # Get aggregates
GET /dashboard-metrics  # Dashboard data
GET /real-time-data     # Real-time metrics
```

## ⚛️ Frontend Deployment (Vercel)

### 1. Vercel Setup
- Connect GitHub repository
- Choose React framework
- Configure build settings

### 2. Frontend Features
- ✅ **Mobile Responsive** - Tailwind CSS
- ✅ **Ultra-Compact KPI Cards** - Minimal height
- ✅ **Chart Priority** - Maximum chart space
- ✅ **Touch-Friendly** - Mobile optimized

### 3. Build Configuration
```json
{
  "buildCommand": "npm run build",
  "outputDirectory": "build",
  "installCommand": "npm install"
}
```

## 🔧 Local Development

### Backend
```bash
# Install dependencies
pip install -r requirements.txt

# Run backend
python main.py
```

### Frontend
```bash
cd frontend
npm install
npm start
```

## 🌐 Production URLs

### Backend (Replit)
```
https://your-replit-backend-url.replit.co
```

### Frontend (Vercel)
```
https://your-vercel-frontend-url.vercel.app
```

## 📱 Mobile Responsiveness Features

### 1. Responsive Design
- **Mobile-first approach**
- **Tailwind CSS utilities**
- **Progressive enhancement**

### 2. KPI Card Optimization
- **Ultra-compact height** (43% reduction)
- **Minimal padding/margins**
- **Touch-friendly targets**

### 3. Chart Priority
- **Maximum chart space**
- **Responsive chart sizing**
- **Mobile-optimized rendering**

## 🚀 Quick Deploy Commands

### Replit Backend
1. Upload files to Replit
2. Run: `python main.py`
3. Backend ready at port 8000

### Vercel Frontend
1. Push to GitHub
2. Connect Vercel
3. Deploy automatically

## ✅ Deployment Checklist

### Backend (Replit)
- [ ] `main.py` uploaded
- [ ] `requirements.txt` uploaded
- [ ] `.replit` configured
- [ ] Dependencies installed
- [ ] Server running on port 8000
- [ ] `/api/test` endpoint working

### Frontend (Vercel)
- [ ] Repository connected
- [ ] Build successful
- [ ] Mobile responsive
- [ ] API endpoints configured
- [ ] Charts rendering properly

## 🔍 Troubleshooting

### Common Issues
1. **Port conflicts** - Check Replit environment
2. **Dependencies** - Verify requirements.txt
3. **CORS errors** - Check frontend API URLs
4. **Build failures** - Check Node.js version

### Support
- Replit: Check console logs
- Vercel: Check build logs
- Frontend: Browser developer tools

---

**🎉 Your ecommerce pipeline is now ready for deployment!**

