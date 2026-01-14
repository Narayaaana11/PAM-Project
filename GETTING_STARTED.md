# 🚀 Getting Started with PAM Prediction System

Welcome! This guide will help you get the PAM Early Prediction System running in minutes.

---

## ⚡ Super Quick Start (3 Steps)

### Step 1: Open Two Terminals

**Terminal 1 (Backend):**

```powershell
cd c:\Users\naray\OneDrive\Desktop\sarsawathi
.\start-backend.ps1
```

⏱️ Wait 2-3 minutes for training to complete

**Terminal 2 (Frontend):**

```powershell
cd c:\Users\naray\OneDrive\Desktop\sarsawathi
.\start-frontend.ps1
```

⏱️ Wait 30 seconds for npm install

### Step 2: Open Browser

Navigate to: `http://localhost:3000`

### Step 3: Test the System

1. Click **"Start Diagnosis"**
2. Click **"Fill Sample Data"**
3. Click **"Continue to MRI Upload"**
4. Click **"Predict without MRI"**
5. View results! 🎉

---

## 📋 Prerequisites

Before starting, ensure you have:

- ✅ **Python 3.8+** ([Download](https://www.python.org/downloads/))
- ✅ **Node.js 16+** ([Download](https://nodejs.org/))
- ✅ **15-20 GB free disk space**
- ✅ **Internet connection** (for package downloads)

### Check Your Versions

```powershell
python --version    # Should show 3.8 or higher
node --version      # Should show 16.0 or higher
npm --version       # Should show 7.0 or higher
```

---

## 📦 Detailed Installation

### Option 1: Automated Setup (Recommended)

Run the automated setup script:

```powershell
cd c:\Users\naray\OneDrive\Desktop\sarsawathi
python setup.py
```

This will:

1. Check Python version
2. Install all dependencies
3. Generate synthetic data
4. Train ML models
5. Verify installation

⏱️ **Time:** 3-5 minutes

### Option 2: Manual Setup

#### Backend Installation

```powershell
# Navigate to backend
cd c:\Users\naray\OneDrive\Desktop\sarsawathi\backend

# Install Python packages
pip install -r requirements.txt

# Generate training data
python ml/data_generator.py

# Train ML models
python ml/model_training.py
```

#### Frontend Installation

```powershell
# Navigate to frontend
cd c:\Users\naray\OneDrive\Desktop\sarsawathi\frontend

# Install Node packages
npm install
```

---

## 🎮 Running the Application

### Start Backend Server

```powershell
cd c:\Users\naray\OneDrive\Desktop\sarsawathi\backend
python app.py
```

You should see:

```
✅ Predictor initialized successfully!
🌐 API Server Ready!
INFO:     Uvicorn running on http://0.0.0.0:8000
```

**Backend is now running at:** `http://localhost:8000`

**API Documentation:** `http://localhost:8000/docs`

### Start Frontend Server

**Open a NEW terminal window:**

```powershell
cd c:\Users\naray\OneDrive\Desktop\sarsawathi\frontend
npm run dev
```

You should see:

```
  VITE v4.x.x  ready in xxx ms

  ➜  Local:   http://localhost:3000/
  ➜  press h to show help
```

**Frontend is now running at:** `http://localhost:3000`

Your browser should open automatically!

---

## 🧪 First Test Run

### Using the Web Interface

1. **Home Page**

   - Read about PAM disease
   - Click "Start Diagnosis"

2. **Symptom Form**

   - Option A: Fill manually
   - Option B: Click "Fill Sample Data" (recommended for first test)
   - Click "Continue to MRI Upload"

3. **MRI Upload**

   - Option A: Upload a brain MRI image
   - Option B: Click "Predict without MRI" (faster for first test)

4. **View Results**
   - See prediction: PAM Detected / No PAM
   - Check confidence score
   - Review probability breakdown
   - Read clinical recommendations

### Expected First Test Result

With sample data (high-risk case):

- **Prediction:** PAM Detected
- **Confidence:** ~90-95%
- **Model Used:** SVM
- **Status:** Red alert UI

---

## 🔍 Verifying Installation

### Backend Health Check

Open in browser or use curl:

```powershell
curl http://localhost:8000/health
```

Expected response:

```json
{
  "status": "healthy",
  "model_loaded": true,
  "model_info": {
    "model_name": "SVM",
    "metrics": {
      "accuracy": 0.91,
      "f1_score": 0.9
    }
  }
}
```

### Frontend Check

Navigate to: `http://localhost:3000`

You should see:

- ✅ Purple gradient header
- ✅ "PAM Early Prediction System" title
- ✅ "Start Diagnosis" button
- ✅ PAM disease information cards

---

## 🐛 Common Issues & Solutions

### Issue 1: "Python not found"

**Solution:**

```powershell
# Add Python to PATH or use full path
C:\Python39\python.exe --version
```

### Issue 2: "pip install fails"

**Solution:**

```powershell
# Upgrade pip
python -m pip install --upgrade pip

# Try again
pip install -r requirements.txt
```

### Issue 3: "Port 8000 already in use"

**Solution:**

```powershell
# Find and kill the process
netstat -ano | findstr :8000
taskkill /PID <PID_NUMBER> /F

# Or change port in app.py
```

### Issue 4: "npm install fails"

**Solution:**

```powershell
# Clear npm cache
npm cache clean --force

# Remove and reinstall
rm -r node_modules
rm package-lock.json
npm install
```

### Issue 5: "Model not found"

**Solution:**

```powershell
# Train models first
cd backend
python ml/data_generator.py
python ml/model_training.py
```

### Issue 6: "CORS error in browser"

**Solution:**

- Ensure backend is running
- Check backend URL in `frontend/src/services/api.js`
- Should be: `http://localhost:8000`

### Issue 7: "TensorFlow warning messages"

**Solution:**

- These are normal informational messages
- Can be ignored if prediction works
- To suppress: Set environment variable `TF_CPP_MIN_LOG_LEVEL=2`

---

## 📚 File Structure Overview

```
sarsawathi/
├── backend/              # Python backend
│   ├── app.py           # FastAPI server (START HERE)
│   ├── ml/              # ML pipeline
│   ├── models/          # Trained models (generated)
│   ├── data/            # Datasets (generated)
│   └── results/         # Visualizations (generated)
│
├── frontend/            # React frontend
│   ├── src/            # Source code
│   │   ├── App.jsx     # Main app
│   │   └── components/ # UI components
│   └── package.json    # Dependencies
│
├── start-backend.ps1   # Backend startup script
├── start-frontend.ps1  # Frontend startup script
├── setup.py            # Automated setup
│
├── README.md           # Main docs
├── QUICKSTART.md       # Quick setup
└── USAGE_GUIDE.md      # Complete manual
```

---

## 🎯 What to Do Next

### For Testing

1. ✅ Run first prediction with sample data
2. ✅ Try different symptom combinations
3. ✅ Upload a sample MRI image
4. ✅ Check API documentation at `/docs`

### For Development

1. ✅ Read `USAGE_GUIDE.md` for detailed API reference
2. ✅ Explore backend code in `backend/ml/`
3. ✅ Customize frontend in `frontend/src/components/`
4. ✅ Modify model parameters in `model_training.py`

### For Presentation

1. ✅ Review `PROJECT_SUMMARY.md`
2. ✅ Check `CHECKLIST.md` for presentation tips
3. ✅ Practice demo flow 2-3 times
4. ✅ Take screenshots of results

---

## 📞 Getting Help

### Documentation

- `README.md` - Project overview
- `QUICKSTART.md` - Quick setup (this file)
- `USAGE_GUIDE.md` - Complete usage manual
- `PROJECT_SUMMARY.md` - Implementation details
- `CHECKLIST.md` - Testing and presentation guide

### API Documentation

- Interactive docs: `http://localhost:8000/docs`
- Alternative docs: `http://localhost:8000/redoc`

### Console Logs

- Backend logs in Terminal 1
- Frontend logs in Terminal 2
- Browser console (F12) for frontend errors

---

## ✅ Success Indicators

You'll know it's working when:

1. ✅ Backend starts without errors
2. ✅ Frontend opens in browser
3. ✅ `/health` endpoint returns "healthy"
4. ✅ Sample prediction completes successfully
5. ✅ Results page shows confidence score

---

## 🎉 You're Ready!

If you've completed the installation and can run a prediction, **congratulations!**

You now have a fully functional AI-powered PAM prediction system.

### Next Steps:

- Explore different features
- Read the complete usage guide
- Prepare your presentation
- Practice your demo

**Happy predicting! 🧠**

---

**Questions or issues? Check the troubleshooting section above or review the full documentation.**
