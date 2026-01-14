#!/usr/bin/env python3
"""Quick verification - Check all critical files exist and system is ready"""

import os
from pathlib import Path

def check_file(path):
    return Path(path).exists()

def main():
    root = Path(__file__).parent
    os.chdir(root)
    
    print("\n" + "="*60)
    print("  PAM SYSTEM - QUICK VERIFICATION")
    print("="*60 + "\n")
    
    checks = {
        "Backend Setup": [
            "backend/app.py",
            "backend/requirements.txt",
            "backend/ml/__init__.py",
        ],
        "Backend ML Pipeline": [
            "backend/ml/data_generator.py",
            "backend/ml/preprocessing.py",
            "backend/ml/feature_extraction.py",
            "backend/ml/feature_optimization.py",
            "backend/ml/model_training.py",
            "backend/ml/predictor.py",
        ],
        "Frontend": [
            "frontend/package.json",
            "frontend/vite.config.js",
            "frontend/src/main.jsx",
            "frontend/src/App.jsx",
        ],
        "Frontend Components": [
            "frontend/src/components/Home.jsx",
            "frontend/src/components/SymptomForm.jsx",
            "frontend/src/components/MRIUpload.jsx",
            "frontend/src/components/PredictionDashboard.jsx",
        ],
        "Frontend Services": [
            "frontend/src/services/api.js",
        ],
    }
    
    total_ok = True
    for category, files in checks.items():
        print(f"✅ {category}:")
        for file in files:
            exists = check_file(file)
            status = "  ✓" if exists else "  ✗"
            print(f"{status} {file}")
            if not exists:
                total_ok = False
    
    print("\n" + "="*60)
    if total_ok:
        print("  ✅ ALL SYSTEMS READY!")
        print("="*60)
        print("\n🚀 NEXT STEPS (Run these in terminal):\n")
        print("1️⃣  cd backend")
        print("    pip install -r requirements.txt\n")
        print("2️⃣  python ml/data_generator.py")
        print("    (Creates synthetic PAM dataset: ~2000 samples)\n")
        print("3️⃣  python ml/model_training.py")
        print("    (Trains SVM, Random Forest, XGBoost: ~40 seconds)\n")
        print("4️⃣  python app.py")
        print("    (Starts FastAPI server on http://localhost:8000)\n")
        print("5️⃣  In another terminal:")
        print("    cd frontend")
        print("    npm install")
        print("    npm run dev")
        print("    (Starts React dev server on http://localhost:3000)\n")
        print("6️⃣  Open http://localhost:3000 in browser")
        print("    Click 'Start Diagnosis' → Fill Sample Data → Get Results!\n")
        print("="*60)
    else:
        print("  ❌ SOME FILES MISSING")
        print("="*60)
    
    return 0 if total_ok else 1

if __name__ == "__main__":
    exit(main())
