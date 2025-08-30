# 🚀 Deployment Guide: Replit Backend + Vercel Frontend

This guide covers deploying your ecommerce pipeline with a **Replit-optimized backend** and **Vercel-optimized frontend**.

## 📋 Prerequisites

- [Replit](https://replit.com) account
- [Vercel](https://vercel.com) account
- [GitHub](https://github.com) account (recommended)
- Node.js 18+ (for local frontend development)

## 🔧 Backend Deployment on Replit

### Step 1: Create Replit Project

1. **Go to [Replit](https://replit.com)**
2. **Click "Create Repl"**
3. **Choose "Import from GitHub"** (if you have a repo) or **"Python"**
4. **Name your project**: `ecommerce-pipeline-backend`

### Step 2: Upload Backend Files

Upload these files to your Replit project:
- `run.py` - Main FastAPI application
- `replit_start.py` - Replit startup script
- `requirements_replit.txt` - Python dependencies
- `.replit` - Replit configuration
- `backend_config.py` - Backend configuration

### Step 3: Configure Environment

1. **In Replit, go to "Tools" → "Secrets"**
2. **Add these environment variables**:
   ```
   ENVIRONMENT=production
   DEBUG=false
   SECRET_KEY=your-super-secret-key-here
   DATABASE_URL=sqlite:///./replit_data.db
   ```

### Step 4: Install Dependencies

1. **Click "Run"** in Replit
2. **Wait for dependencies to install** (first run takes longer)
3. **Check the console** for successful installation

### Step 5: Start the Server

1. **The server will start automatically** via `replit_start.py`
2. **Note your Replit URL**: `https://your-repl-name.your-username.replit.co`
3. **API will be available at**: `https://your-repl-name.your-username.replit.co`

### Step 6: Test Your API

Visit these endpoints to verify deployment:
- **Health Check**: `/health`
- **API Docs**: `/docs`
- **Root**: `/`
- **Orders**: `/orders`
- **Dashboard Metrics**: `/dashboard-metrics`

## 🌐 Frontend Deployment on Vercel

### Step 1: Prepare Frontend

1. **Navigate to frontend directory**:
   ```bash
   cd frontend
   ```

2. **Update API URL** in `vercel.json`:
   ```json
   "REACT_APP_API_URL": "https://your-actual-replit-url.replit.co"
   ```

3. **Build locally** (optional):
   ```bash
   npm run build
   ```

### Step 2: Deploy to Vercel

#### Option A: Vercel CLI (Recommended)

1. **Install Vercel CLI**:
   ```bash
   npm i -g vercel
   ```

2. **Login to Vercel**:
   ```bash
   vercel login
   ```

3. **Deploy from frontend directory**:
   ```bash
   cd frontend
   vercel --prod
   ```

#### Option B: Vercel Dashboard

1. **Go to [Vercel Dashboard](https://vercel.com/dashboard)**
2. **Click "New Project"**
3. **Import your GitHub repository**
4. **Configure build settings**:
   - **Framework Preset**: Create React App
   - **Build Command**: `npm run build`
   - **Output Directory**: `build`
   - **Install Command**: `npm install`

### Step 3: Configure Environment Variables

1. **In Vercel project settings, go to "Environment Variables"**
2. **Add these variables**:
   ```
   REACT_APP_API_URL=https://your-replit-backend.replit.co
   REACT_APP_ENVIRONMENT=production
   ```

### Step 4: Deploy

1. **Click "Deploy"**
2. **Wait for build and deployment**
3. **Your frontend will be live** at the provided Vercel URL

## 🔗 Connect Frontend to Backend

### Update API Configuration

1. **In your frontend code, update the API base URL**:
   ```javascript
   const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';
   ```

2. **Update CORS settings** in your Replit backend if needed

### Test Integration

1. **Visit your Vercel frontend**
2. **Check browser console** for API calls
3. **Verify data is loading** from Replit backend

## 🚀 Production Optimizations

### Backend (Replit)

1. **Enable Replit's built-in database** for persistent storage
2. **Set up monitoring** with Replit's built-in tools
3. **Configure auto-scaling** if needed
4. **Set up proper logging** and error handling

### Frontend (Vercel)

1. **Enable Vercel Analytics** for performance monitoring
2. **Configure custom domains** if needed
3. **Set up preview deployments** for testing
4. **Enable edge functions** for better performance

## 🔍 Troubleshooting

### Common Backend Issues

1. **Port conflicts**: Check `.replit` configuration
2. **Dependency issues**: Verify `requirements_replit.txt`
3. **CORS errors**: Check CORS configuration in `backend_config.py`
4. **Environment variables**: Verify Replit secrets

### Common Frontend Issues

1. **Build failures**: Check Node.js version and dependencies
2. **API connection**: Verify `REACT_APP_API_URL` in Vercel
3. **CORS issues**: Ensure backend allows Vercel domain
4. **Environment variables**: Check Vercel environment configuration

## 📊 Monitoring & Maintenance

### Backend Monitoring

- **Replit Console**: Monitor logs and performance
- **Health Endpoint**: `/health` for uptime monitoring
- **API Documentation**: `/docs` for endpoint testing

### Frontend Monitoring

- **Vercel Analytics**: Performance and user metrics
- **Build Logs**: Monitor deployment success
- **Error Tracking**: Set up error monitoring

## 🔐 Security Considerations

1. **Change default SECRET_KEY** in production
2. **Configure proper CORS origins**
3. **Enable HTTPS** (automatic on both platforms)
4. **Set up authentication** if needed
5. **Regular dependency updates**

## 📈 Scaling

### Backend Scaling

- **Replit**: Automatic scaling based on usage
- **Database**: Consider external database for high traffic
- **Caching**: Implement Redis for performance

### Frontend Scaling

- **Vercel**: Automatic global CDN distribution
- **Edge Functions**: For dynamic content
- **Image Optimization**: Automatic with Vercel

## 🎯 Next Steps

1. **Set up CI/CD pipeline** with GitHub Actions
2. **Implement monitoring** and alerting
3. **Add authentication** and user management
4. **Set up backup** and recovery procedures
5. **Performance optimization** and testing

---

## 📞 Support

- **Replit Issues**: Check Replit documentation and community
- **Vercel Issues**: Vercel support and documentation
- **API Issues**: Check FastAPI documentation
- **Frontend Issues**: React and Vercel troubleshooting guides

---

**Happy Deploying! 🚀✨**

