# 🚀 Quick Start Guide - PAM Prediction System

## Prerequisites

- Python 3.8 or higher
- Node.js 16 or higher
- npm or yarn

## 📦 Installation

### Step 1: Backend Setup

```bash
# Navigate to backend directory
cd backend

# Create virtual environment (recommended)
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Install Python dependencies
pip install -r requirements.txt
```

### Step 2: Generate Data and Train Models

```bash
# Still in backend directory
python ml/data_generator.py
python ml/model_training.py
```

This will:

- Generate 2000 synthetic clinical samples
- Train SVM, Random Forest, and XGBoost models
- Apply feature optimization (PCA, RFE, Chi-Square)
- Save best model to `models/best_model.pkl`
- Generate performance visualizations in `results/`

Expected output:

```
✅ Dataset generated successfully!
✅ Training Pipeline Complete!
🎯 Best Model: SVM
🎯 Optimization Method: PCA
```

### Step 3: Start Backend API

```bash
# Still in backend directory
python app.py
```

Backend will start at: `http://localhost:8000`

API Documentation: `http://localhost:8000/docs`

### Step 4: Frontend Setup

Open a **NEW terminal** window:

```bash
# Navigate to frontend directory
cd frontend

# Install Node dependencies
npm install

# Start React development server
npm run dev
```

Frontend will start at: `http://localhost:3000`

Browser should open automatically!

## 🧪 Testing the System

### Option 1: Use Web Interface

1. Open `http://localhost:3000`
2. Click "Start Diagnosis"
3. Fill in clinical symptoms (or click "Fill Sample Data")
4. Upload MRI image (optional) or predict without MRI
5. View prediction results

### Option 2: Test API Directly

#### Health Check

```bash
curl http://localhost:8000/health
```

#### Clinical-Only Prediction

```bash
curl -X POST http://localhost:8000/predict/clinical \
  -H "Content-Type: application/json" \
  -d '{
    "age": 15,
    "gender": 1,
    "fever": 1,
    "headache_severity": 5,
    "vomiting": 1,
    "neck_stiffness": 1,
    "seizures": 1,
    "freshwater_exposure": 1,
    "csf_wbc": 500,
    "csf_glucose": 45,
    "csf_protein": 150
  }'
```

## 📊 Expected Performance

| Model          | Accuracy | F1-Score | ROC-AUC |
| -------------- | -------- | -------- | ------- |
| SVM (with PCA) | ~91%     | ~90%     | ~94%    |
| Random Forest  | ~88%     | ~86%     | ~92%    |
| XGBoost        | ~90%     | ~89%     | ~93%    |

## 🐛 Troubleshooting

### Backend Issues

**Problem:** `ModuleNotFoundError`

```bash
# Make sure virtual environment is activated
pip install -r requirements.txt
```

**Problem:** `FileNotFoundError: Model not found`

```bash
# Train models first
python ml/data_generator.py
python ml/model_training.py
```

**Problem:** `Port 8000 already in use`

```bash
# Change port in app.py (line at bottom):
uvicorn.run("app:app", host="0.0.0.0", port=8001, reload=True)
```

### Frontend Issues

**Problem:** `ECONNREFUSED` connecting to backend

- Make sure backend is running on `http://localhost:8000`
- Check CORS settings in `backend/app.py`

**Problem:** `npm install` fails

```bash
# Clear cache and retry
npm cache clean --force
rm -rf node_modules package-lock.json
npm install
```

**Problem:** Port 3000 already in use

```bash
# Vite will automatically use next available port (3001, 3002, etc.)
```

## 📁 Project Structure

```
sarsawathi/
├── backend/
│   ├── app.py                 # FastAPI server
│   ├── requirements.txt       # Python dependencies
│   ├── ml/                    # ML pipeline
│   │   ├── data_generator.py
│   │   ├── preprocessing.py
│   │   ├── feature_extraction.py
│   │   ├── feature_optimization.py
│   │   ├── model_training.py
│   │   └── predictor.py
│   ├── models/                # Trained models (generated)
│   ├── data/                  # Datasets (generated)
│   └── results/               # Training results (generated)
│
├── frontend/
│   ├── src/
│   │   ├── App.jsx           # Main app component
│   │   ├── main.jsx          # Entry point
│   │   ├── components/       # React components
│   │   └── services/         # API client
│   ├── package.json
│   └── vite.config.js
│
└── README.md
```

## 🔐 Security Notes

- This is a **research prototype** - NOT for production use
- No authentication/authorization implemented
- No patient data encryption
- For educational purposes only

## 📝 Development Notes

### Adding New Features

**Backend:**

- Models: `backend/ml/model_training.py`
- API: `backend/app.py`

**Frontend:**

- Components: `frontend/src/components/`
- API calls: `frontend/src/services/api.js`

### Training with Different Parameters

Edit `backend/ml/model_training.py`:

```python
# Change model parameters
models = {
    'SVM': SVC(C=100, kernel='linear'),  # Modify here
    ...
}
```

Then retrain:

```bash
python ml/model_training.py
```

## 🎓 For Academic Presentation

**Key Points to Highlight:**

1. Multi-modal analysis (Clinical + MRI)
2. Feature optimization comparison (PCA vs RFE vs Chi-Square)
3. Multiple ML models with performance metrics
4. Full-stack implementation (React + FastAPI)
5. Real-world medical application

**Demo Flow:**

1. Show home page and explain PAM
2. Fill symptom form with high-risk case
3. Upload sample MRI (or skip)
4. Show prediction results with confidence scores
5. Discuss clinical recommendations

## 📧 Support

For issues or questions:

- Check `README.md` in project root
- Review API docs at `http://localhost:8000/docs`
- Check console logs for errors

---

**Made with ❤️ for medical AI research**
