# 🧠 PAM Early Prediction System

**A Feature-Optimized Machine Learning Approach for Early Prediction of Brain-Eating Amoeba Disease (PAM)**

## 📋 Project Overview

This is a full-stack AI application that predicts Primary Amoebic Meningoencephalitis (PAM) using machine learning by combining clinical symptoms and MRI brain scan features.

### Key Features

- ✅ Multi-modal data analysis (Clinical + MRI)
- ✅ Feature optimization (PCA, RFE, Chi-Square)
- ✅ Multiple ML models (SVM, Random Forest, XGBoost)
- ✅ React.js frontend with modern UI
- ✅ FastAPI backend with real-time prediction
- ✅ Performance metrics visualization

## 🏗️ Architecture

```
┌─────────────────┐         ┌──────────────────┐         ┌─────────────────┐
│   React.js      │  HTTP   │   FastAPI        │   ML    │   Trained       │
│   Frontend      │────────▶│   Backend        │────────▶│   Models        │
│   (Port 3000)   │         │   (Port 8000)    │         │   (pkl files)   │
└─────────────────┘         └──────────────────┘         └─────────────────┘
```

## 📂 Project Structure

```
sarsawathi/
│
├── backend/                    # Python ML Backend
│   ├── app.py                 # FastAPI application
│   ├── requirements.txt       # Python dependencies
│   │
│   ├── models/                # Trained models
│   │   └── best_model.pkl
│   │
│   ├── ml/                    # ML Pipeline
│   │   ├── data_generator.py # Synthetic data creation
│   │   ├── preprocessing.py  # Data preprocessing
│   │   ├── feature_extraction.py # MRI & clinical features
│   │   ├── feature_optimization.py # PCA, RFE, Chi-Square
│   │   ├── model_training.py # Model training & evaluation
│   │   └── predictor.py      # Inference engine
│   │
│   └── data/                  # Generated datasets
│       └── clinical_data.csv
│
├── frontend/                  # React.js Frontend
│   ├── package.json
│   ├── public/
│   └── src/
│       ├── App.jsx
│       ├── components/
│       │   ├── Home.jsx
│       │   ├── SymptomForm.jsx
│       │   ├── MRIUpload.jsx
│       │   └── PredictionDashboard.jsx
│       ├── services/
│       │   └── api.js
│       └── styles/
│           └── App.css
│
└── README.md
```

## 🚀 Quick Start

### Backend Setup

```bash
cd backend
pip install -r requirements.txt

# Generate synthetic data and train model
python ml/data_generator.py
python ml/model_training.py

# Start FastAPI server
python app.py
```

Backend will run at: `http://localhost:8000`

### Frontend Setup

```bash
cd frontend
npm install

# Start React development server
npm start
```

Frontend will run at: `http://localhost:3000`

## 🧪 API Endpoints

### Health Check

```bash
GET http://localhost:8000/health
```

### Prediction

```bash
POST http://localhost:8000/predict
Content-Type: multipart/form-data

Form Data:
- mri_image: <file>
- symptoms: JSON string with clinical features
```

### Model Metrics

```bash
GET http://localhost:8000/metrics
```

## 📊 ML Pipeline

### 1. Data Preprocessing

- Missing value imputation
- Feature encoding
- Normalization

### 2. Feature Extraction

- **Clinical**: Direct symptom features
- **MRI**: ResNet50 CNN feature extractor

### 3. Feature Optimization

- Principal Component Analysis (PCA)
- Recursive Feature Elimination (RFE)
- Chi-Square selection

### 4. Model Training

- Support Vector Machine (SVM)
- Random Forest
- XGBoost

### 5. Evaluation Metrics

- Accuracy
- Precision
- Recall
- F1-Score
- ROC-AUC

## 🎯 Input Features

### Clinical Symptoms (11 features)

1. Age (numeric)
2. Gender (0/1)
3. Fever (Yes=1 / No=0)
4. Headache Severity (1-5)
5. Vomiting (Yes=1 / No=0)
6. Neck Stiffness (Yes=1 / No=0)
7. Seizures (Yes=1 / No=0)
8. Freshwater Exposure (Yes=1 / No=0)
9. CSF WBC Count (numeric)
10. CSF Glucose (mg/dL)
11. CSF Protein (mg/dL)

### MRI Image

- T1-weighted brain MRI
- Accepted formats: JPG, PNG
- Auto-resized to 224×224

## 📈 Expected Performance

| Model               | Accuracy | Precision | Recall  | F1-Score | ROC-AUC |
| ------------------- | -------- | --------- | ------- | -------- | ------- |
| SVM (Before Opt)    | 82%      | 79%       | 81%     | 80%      | 85%     |
| **SVM (After PCA)** | **91%**  | **89%**   | **92%** | **90%**  | **94%** |
| Random Forest       | 88%      | 86%       | 87%     | 86%      | 92%     |
| XGBoost             | 90%      | 88%       | 90%     | 89%      | 93%     |

## ⚠️ Medical Disclaimer

**This is a research prototype and educational project.**

❌ NOT intended for clinical diagnosis  
❌ NOT a replacement for medical professionals  
❌ NOT validated on real patient data

Always consult qualified healthcare providers for medical decisions.

## 🔮 Future Enhancements

- [ ] Real-time hospital integration
- [ ] Explainable AI (SHAP values)
- [ ] Mobile health app
- [ ] Multi-class brain infection detection
- [ ] Model retraining pipeline
- [ ] User authentication

## 👨‍💻 Tech Stack

**Backend**

- Python 3.8+
- FastAPI
- scikit-learn
- TensorFlow/Keras
- OpenCV
- pandas, numpy

**Frontend**

- React.js 18
- Axios
- Tailwind CSS
- Recharts (for visualization)

## 📝 License

MIT License - Academic/Research Use

## 👥 Contributors

Final Year Project - [Your Name]

---

**Made with ❤️ for advancing medical AI research**
