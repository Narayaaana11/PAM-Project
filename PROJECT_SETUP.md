# 🚀 PAM Project - Complete Setup Guide

**A Comprehensive Installation and Setup Guide for the PAM Early Prediction System**

---

## 📋 Table of Contents

1. [Prerequisites](#prerequisites)
2. [System Requirements](#system-requirements)
3. [Installation Steps](#installation-steps)
4. [Backend Setup](#backend-setup)
5. [Frontend Setup](#frontend-setup)
6. [Running the Application](#running-the-application)
7. [Verification & Testing](#verification--testing)
8. [Troubleshooting](#troubleshooting)
9. [Project Structure](#project-structure)
10. [Configuration](#configuration)

---

## 📦 Prerequisites

### Required Software

#### 1. **Python** (Version 3.8 or higher)
- **Download**: https://www.python.org/downloads/
- **Installation**:
  - Windows: Download installer and check "Add Python to PATH"
  - macOS: `brew install python3`
  - Linux: `sudo apt-get install python3 python3-pip`
- **Verify**: 
  ```bash
  python --version
  # Should show: Python 3.8.x or higher
  ```

#### 2. **Node.js** (Version 16 or higher)
- **Download**: https://nodejs.org/
- **Recommended**: Download LTS version
- **Verify**:
  ```bash
  node --version
  # Should show: v16.x.x or higher
  
  npm --version
  # Should show: 8.x.x or higher
  ```

#### 3. **Git** (Latest version)
- **Download**: https://git-scm.com/downloads
- **Verify**:
  ```bash
  git --version
  # Should show: git version 2.x.x
  ```

### Optional but Recommended

- **Visual Studio Code**: https://code.visualstudio.com/
- **Postman**: For API testing - https://www.postman.com/
- **Python Extension**: For VS Code
- **Git Bash**: For Windows users

---

## 💻 System Requirements

### Minimum Requirements

| Component | Requirement |
|-----------|-------------|
| OS | Windows 10/11, macOS 10.14+, Ubuntu 18.04+ |
| RAM | 8 GB |
| Storage | 2 GB free space |
| Processor | Dual-core 2.0 GHz |
| Internet | Required for initial setup |

### Recommended Requirements

| Component | Requirement |
|-----------|-------------|
| RAM | 16 GB |
| Storage | 5 GB free space |
| Processor | Quad-core 2.5 GHz+ |
| GPU | NVIDIA GPU for faster ML training (optional) |

---

## 🎯 Installation Steps

### Step 1: Clone the Repository

```bash
# Using HTTPS
git clone https://github.com/Narayaaana11/PAM-Project.git

# OR using SSH (if configured)
git clone git@github.com:Narayaaana11/PAM-Project.git

# Navigate to project directory
cd PAM-Project
```

### Step 2: Verify Project Structure

```bash
# List files to ensure all directories are present
dir  # Windows
ls   # macOS/Linux

# You should see:
# - backend/
# - frontend/
# - README.md
# - PROJECT_SETUP.md
# - setup.py
# - etc.
```

---

## 🐍 Backend Setup

### Step 1: Navigate to Backend Directory

```bash
cd backend
```

### Step 2: Create Virtual Environment

#### Windows (PowerShell)

```powershell
# Create virtual environment
python -m venv .venv

# Activate virtual environment
.\.venv\Scripts\Activate.ps1

# If you get execution policy error, run:
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

#### Windows (Command Prompt)

```cmd
# Create virtual environment
python -m venv .venv

# Activate virtual environment
.venv\Scripts\activate.bat
```

#### macOS/Linux

```bash
# Create virtual environment
python3 -m venv .venv

# Activate virtual environment
source .venv/bin/activate
```

**Verification**: Your terminal should show `(.venv)` prefix

### Step 3: Upgrade pip

```bash
python -m pip install --upgrade pip
```

### Step 4: Install Python Dependencies

```bash
# Install all required packages
pip install -r requirements.txt

# This will install:
# - Flask / FastAPI
# - scikit-learn
# - pandas, numpy
# - TensorFlow
# - OpenCV
# - XGBoost
# - and other dependencies
```

**Note**: Installation may take 5-15 minutes depending on your internet speed.

### Step 5: Generate Training Data

```bash
# Generate synthetic clinical data
python ml/data_generator.py

# Expected output:
# ✓ Generated 1000 samples
# ✓ Saved to ml/data/clinical_data.csv
```

### Step 6: Train ML Models

```bash
# Train and optimize models
python ml/model_training.py

# This process will:
# 1. Load and preprocess data
# 2. Extract features
# 3. Apply feature optimization (PCA, RFE, Chi-Square)
# 4. Train multiple models (SVM, Random Forest, XGBoost)
# 5. Evaluate and save best model
# 
# Expected duration: 2-5 minutes
```

**Expected Output**:
```
Training models...
✓ Data loaded: 1000 samples
✓ Features extracted: 2048 features
✓ Feature optimization applied
✓ SVM Accuracy: 91.2%
✓ Random Forest Accuracy: 88.5%
✓ XGBoost Accuracy: 90.1%
✓ Best model saved: ml/models/best_model.pkl
```

### Step 7: Verify Model Files

```bash
# Check if models are created
dir ml\models\       # Windows
ls ml/models/        # macOS/Linux

# You should see:
# - best_model.pkl
# - preprocessor.pkl
# - feature_optimizer.pkl
```

---

## ⚛️ Frontend Setup

### Step 1: Open New Terminal

**Important**: Keep the backend terminal open and open a new terminal for frontend.

### Step 2: Navigate to Frontend Directory

```bash
# From project root
cd frontend
```

### Step 3: Install Node Dependencies

```bash
# Install all npm packages
npm install

# OR using yarn
yarn install

# This will install:
# - React
# - React Router
# - Axios
# - Tailwind CSS
# - Vite
# - and other dependencies
```

**Note**: Installation may take 2-5 minutes.

### Step 4: Verify Installation

```bash
# Check node_modules directory exists
dir node_modules     # Windows
ls node_modules      # macOS/Linux
```

---

## ▶️ Running the Application

### Method 1: Using PowerShell Scripts (Windows)

#### Terminal 1 - Backend

```powershell
# From project root
.\start-backend.ps1
```

#### Terminal 2 - Frontend

```powershell
# From project root
.\start-frontend.ps1
```

### Method 2: Manual Startup

#### Terminal 1 - Backend

```bash
# Navigate to backend
cd backend

# Activate virtual environment
# Windows PowerShell:
.\.venv\Scripts\Activate.ps1
# macOS/Linux:
source .venv/bin/activate

# Start backend server
python app.py
```

**Expected Output**:
```
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://127.0.0.1:8000
```

#### Terminal 2 - Frontend

```bash
# Navigate to frontend
cd frontend

# Start development server
npm run dev

# OR
npm start
```

**Expected Output**:
```
VITE v4.x.x  ready in XXX ms

  ➜  Local:   http://localhost:3000/
  ➜  Network: use --host to expose
```

### Method 3: Using Setup Script

```bash
# From project root
python setup.py
```

---

## ✅ Verification & Testing

### Step 1: Check Backend Health

**Using Browser:**
```
http://localhost:8000/health
```

**Using curl:**
```bash
curl http://localhost:8000/health
```

**Expected Response:**
```json
{
  "status": "healthy",
  "model_loaded": true,
  "timestamp": "2026-01-14T12:00:00"
}
```

### Step 2: Check Frontend

**Open Browser:**
```
http://localhost:3000
```

You should see the PAM homepage with:
- Navigation menu
- Welcome message
- "Start Prediction" button

### Step 3: Test Prediction API

**Using Postman or curl:**

```bash
curl -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d '{
    "age": 25,
    "gender": 1,
    "fever": 1,
    "headache_severity": 4,
    "vomiting": 1,
    "neck_stiffness": 1,
    "seizures": 0,
    "freshwater_exposure": 1,
    "csf_wbc": 2500,
    "csf_glucose": 30,
    "csf_protein": 120
  }'
```

**Expected Response:**
```json
{
  "prediction": "Positive",
  "confidence": 0.89,
  "risk_level": "High"
}
```

### Step 4: Run Verification Script

```bash
# From project root
python verify_system.py
```

**Expected Output:**
```
🔍 System Verification Report
================================
✓ Backend: Running on port 8000
✓ Frontend: Running on port 3000
✓ ML Models: Loaded successfully
✓ API: Responding correctly
✓ Database: Connected

All systems operational! 🎉
```

---

## 🔧 Troubleshooting

### Backend Issues

#### 1. Port 8000 Already in Use

**Error:**
```
OSError: [Errno 48] Address already in use
```

**Solution:**
```bash
# Find process using port 8000
# Windows:
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# macOS/Linux:
lsof -ti:8000 | xargs kill -9

# OR use different port in app.py:
uvicorn.run(app, host="0.0.0.0", port=8001)
```

#### 2. Module Not Found Error

**Error:**
```
ModuleNotFoundError: No module named 'sklearn'
```

**Solution:**
```bash
# Ensure virtual environment is activated
# Then reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

#### 3. TensorFlow Installation Issues

**Windows:**
```bash
pip install tensorflow-cpu
```

**macOS (M1/M2):**
```bash
pip install tensorflow-macos
pip install tensorflow-metal
```

#### 4. Model Files Missing

**Error:**
```
FileNotFoundError: ml/models/best_model.pkl
```

**Solution:**
```bash
# Retrain models
python ml/data_generator.py
python ml/model_training.py
```

### Frontend Issues

#### 1. Port 3000 Already in Use

**Error:**
```
Port 3000 is already in use
```

**Solution:**
```bash
# Use different port
PORT=3001 npm run dev

# OR kill process on port 3000
# Windows:
netstat -ano | findstr :3000
taskkill /PID <PID> /F

# macOS/Linux:
lsof -ti:3000 | xargs kill -9
```

#### 2. npm Install Fails

**Error:**
```
npm ERR! code EACCES
```

**Solution:**
```bash
# Clear npm cache
npm cache clean --force

# Delete node_modules and package-lock.json
rm -rf node_modules package-lock.json

# Reinstall
npm install
```

#### 3. CORS Errors

**Error:**
```
Access to XMLHttpRequest blocked by CORS policy
```

**Solution:**
Update `backend/app.py`:
```python
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

#### 4. React Build Errors

**Solution:**
```bash
# Update React and dependencies
npm update

# Clear cache
rm -rf node_modules/.cache
```

### General Issues

#### 1. Python Version Mismatch

```bash
# Check Python version
python --version

# Use specific version
python3.9 -m venv .venv
```

#### 2. Permission Denied (Windows)

```powershell
# Run PowerShell as Administrator
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

#### 3. Git Clone Issues

```bash
# If HTTPS fails, try SSH
git clone git@github.com:Narayaaana11/PAM-Project.git

# OR download ZIP
# Visit: https://github.com/Narayaaana11/PAM-Project
# Click "Code" -> "Download ZIP"
```

---

## 📁 Project Structure

```
PAM-Project/
│
├── backend/                           # Python Backend
│   ├── .venv/                        # Virtual environment (auto-generated)
│   ├── app.py                        # FastAPI main application
│   ├── requirements.txt              # Python dependencies
│   │
│   ├── ml/                           # Machine Learning Pipeline
│   │   ├── __init__.py
│   │   ├── data_generator.py        # Synthetic data generation
│   │   ├── preprocessing.py         # Data preprocessing
│   │   ├── feature_extraction.py    # Feature engineering
│   │   ├── feature_optimization.py  # PCA, RFE, Chi-Square
│   │   ├── model_training.py        # Model training
│   │   ├── predictor.py             # Inference engine
│   │   │
│   │   ├── data/                    # Generated datasets
│   │   │   └── clinical_data.csv
│   │   │
│   │   ├── models/                  # Trained models
│   │   │   ├── best_model.pkl
│   │   │   ├── preprocessor.pkl
│   │   │   └── feature_optimizer.pkl
│   │   │
│   │   └── results/                 # Training results
│   │       ├── training_report.txt
│   │       ├── confusion_matrices.png
│   │       └── model_comparison.png
│   │
│   └── data/                        # Additional data files
│
├── frontend/                         # React Frontend
│   ├── node_modules/                # npm packages (auto-generated)
│   ├── public/                      # Static files
│   ├── package.json                 # npm dependencies
│   ├── package-lock.json
│   ├── vite.config.js              # Vite configuration
│   │
│   └── src/                         # Source code
│       ├── main.jsx                 # Entry point
│       ├── App.jsx                  # Main component
│       ├── App.css                  # Global styles
│       │
│       ├── components/              # React components
│       │   ├── Home.jsx
│       │   ├── Home.css
│       │   ├── SymptomForm.jsx
│       │   ├── SymptomForm.css
│       │   ├── MRIUpload.jsx
│       │   ├── MRIUpload.css
│       │   ├── PredictionDashboard.jsx
│       │   └── PredictionDashboard.css
│       │
│       └── services/                # API services
│           └── api.js               # Axios API calls
│
├── .gitignore                       # Git ignore rules
├── README.md                        # Main documentation
├── PROJECT_SETUP.md                 # This file
├── ARCHITECTURE.md                  # System architecture
├── USAGE_GUIDE.md                   # User guide
├── LICENSE                          # MIT License
├── setup.py                         # Automated setup script
├── verify_system.py                 # System verification
├── quick_verify.py                  # Quick health check
├── start-backend.ps1               # Windows backend starter
└── start-frontend.ps1              # Windows frontend starter
```

---

## ⚙️ Configuration

### Backend Configuration

**File**: `backend/app.py`

```python
# Server Configuration
HOST = "0.0.0.0"
PORT = 8000

# CORS Settings
ALLOWED_ORIGINS = [
    "http://localhost:3000",
    "http://127.0.0.1:3000"
]

# ML Model Paths
MODEL_PATH = "ml/models/best_model.pkl"
PREPROCESSOR_PATH = "ml/models/preprocessor.pkl"
OPTIMIZER_PATH = "ml/models/feature_optimizer.pkl"

# Upload Settings
UPLOAD_FOLDER = "uploads"
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg'}
```

### Frontend Configuration

**File**: `frontend/src/services/api.js`

```javascript
// API Base URL
const API_BASE_URL = "http://localhost:8000";

// Endpoints
export const ENDPOINTS = {
  HEALTH: '/health',
  PREDICT: '/predict',
  METRICS: '/metrics'
};

// Timeout
const TIMEOUT = 30000; // 30 seconds
```

### Environment Variables

Create `.env` files for sensitive configuration:

**backend/.env**
```env
DEBUG=True
SECRET_KEY=your-secret-key-here
DATABASE_URL=sqlite:///./pam.db
ML_MODEL_PATH=ml/models/best_model.pkl
```

**frontend/.env**
```env
VITE_API_URL=http://localhost:8000
VITE_APP_TITLE=PAM Prediction System
```

---

## 🎓 Development Workflow

### 1. Daily Development

```bash
# Start coding session
cd PAM-Project

# Backend terminal
cd backend
.\.venv\Scripts\Activate.ps1  # Windows
python app.py

# Frontend terminal
cd frontend
npm run dev

# Make changes and test
# Git commit when done
git add .
git commit -m "Your changes"
git push origin main
```

### 2. Adding New Features

```bash
# Create feature branch
git checkout -b feature/new-feature

# Make changes
# Test thoroughly

# Commit and push
git add .
git commit -m "Add new feature"
git push origin feature/new-feature

# Create pull request on GitHub
```

### 3. Updating Dependencies

**Backend:**
```bash
pip list --outdated
pip install --upgrade package-name
pip freeze > requirements.txt
```

**Frontend:**
```bash
npm outdated
npm update
```

---

## 📚 Additional Resources

### Documentation

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [React Documentation](https://react.dev/)
- [scikit-learn Guide](https://scikit-learn.org/stable/)
- [TensorFlow Tutorials](https://www.tensorflow.org/tutorials)

### Video Tutorials

- Setting up Python virtual environments
- React development basics
- Machine Learning with scikit-learn
- RESTful API development

### Community & Support

- GitHub Issues: https://github.com/Narayaaana11/PAM-Project/issues
- Stack Overflow: Tag with `pam-prediction`
- Project Wiki: https://github.com/Narayaaana11/PAM-Project/wiki

---

## 🔐 Security Notes

1. **Never commit** `.env` files
2. **Never commit** trained models to git (use Git LFS for large files)
3. **Always use** virtual environments
4. **Keep dependencies** up to date
5. **Use HTTPS** in production
6. **Implement authentication** before deployment

---

## 🚀 Deployment

### Production Checklist

- [ ] Update CORS settings for production domain
- [ ] Set DEBUG=False in backend
- [ ] Use production database (PostgreSQL/MySQL)
- [ ] Enable HTTPS/SSL
- [ ] Set up environment variables
- [ ] Configure logging
- [ ] Add authentication
- [ ] Set up monitoring
- [ ] Create backup strategy
- [ ] Load test API endpoints

### Deployment Options

- **Backend**: Heroku, AWS EC2, Google Cloud Run, DigitalOcean
- **Frontend**: Vercel, Netlify, GitHub Pages, AWS S3
- **Database**: AWS RDS, MongoDB Atlas, PostgreSQL

---

## 📞 Getting Help

If you encounter issues not covered in this guide:

1. Check the [Troubleshooting](#troubleshooting) section
2. Search existing [GitHub Issues](https://github.com/Narayaaana11/PAM-Project/issues)
3. Create a new issue with:
   - Your OS and versions
   - Error messages
   - Steps to reproduce
   - Screenshots if applicable

---

## ✅ Setup Completion Checklist

Before starting development, ensure:

- [ ] Python 3.8+ installed
- [ ] Node.js 16+ installed
- [ ] Git installed
- [ ] Repository cloned
- [ ] Backend virtual environment created
- [ ] Backend dependencies installed
- [ ] Training data generated
- [ ] ML models trained
- [ ] Frontend dependencies installed
- [ ] Backend running on port 8000
- [ ] Frontend running on port 3000
- [ ] Health check passes
- [ ] Test prediction works
- [ ] No errors in console

---

## 🎉 Congratulations!

You've successfully set up the PAM Early Prediction System!

**Next Steps:**
1. Read [USAGE_GUIDE.md](USAGE_GUIDE.md) for user instructions
2. Review [ARCHITECTURE.md](ARCHITECTURE.md) for system design
3. Start developing and testing features
4. Contribute to the project!

**Happy Coding! 🚀**

---

*Last Updated: January 14, 2026*
*Version: 1.0.0*
