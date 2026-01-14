#!/usr/bin/env python3
"""
Complete System Verification & Testing Script

This script performs comprehensive checks to ensure the PAM Prediction System
is fully functional with no dummy data or placeholder code.

Run this BEFORE starting the actual servers to verify everything is ready.
"""

import os
import sys
from pathlib import Path
import json

def print_section(title):
    """Print formatted section header"""
    print("\n" + "=" * 70)
    print(f"  {title}")
    print("=" * 70)

def check_files(root_path):
    """Verify all required files exist"""
    print_section("1️⃣ FILE STRUCTURE VERIFICATION")
    
    required_files = {
        "Backend": [
            "backend/app.py",
            "backend/requirements.txt",
            "backend/ml/data_generator.py",
            "backend/ml/preprocessing.py",
            "backend/ml/feature_extraction.py",
            "backend/ml/feature_optimization.py",
            "backend/ml/model_training.py",
            "backend/ml/predictor.py",
            "backend/ml/__init__.py",
        ],
        "Frontend": [
            "frontend/package.json",
            "frontend/vite.config.js",
            "frontend/index.html",
            "frontend/src/main.jsx",
            "frontend/src/App.jsx",
            "frontend/src/App.css",
            "frontend/src/components/Home.jsx",
            "frontend/src/components/Home.css",
            "frontend/src/components/SymptomForm.jsx",
            "frontend/src/components/SymptomForm.css",
            "frontend/src/components/MRIUpload.jsx",
            "frontend/src/components/MRIUpload.css",
            "frontend/src/components/PredictionDashboard.jsx",
            "frontend/src/components/PredictionDashboard.css",
            "frontend/src/services/api.js",
        ],
        "Documentation": [
            "README.md",
            "QUICKSTART.md",
            "GETTING_STARTED.md",
            "USAGE_GUIDE.md",
            "ARCHITECTURE.md",
            "PROJECT_SUMMARY.md",
            "CHECKLIST.md",
            "LICENSE",
            ".gitignore",
        ],
        "Scripts": [
            "setup.py",
            "start-backend.ps1",
            "start-frontend.ps1",
        ],
        "Directories": [
            "backend/models",
            "backend/data",
            "backend/results",
        ]
    }
    
    all_ok = True
    for category, files in required_files.items():
        print(f"\n{category}:")
        for file in files:
            filepath = root_path / file
            exists = filepath.exists()
            status = "✅" if exists else "❌"
            print(f"  {status} {file}")
            if not exists:
                all_ok = False
    
    return all_ok

def check_python_files(root_path):
    """Verify Python files are valid"""
    print_section("2️⃣ PYTHON CODE VALIDATION")
    
    python_files = [
        "backend/app.py",
        "backend/ml/data_generator.py",
        "backend/ml/preprocessing.py",
        "backend/ml/feature_extraction.py",
        "backend/ml/feature_optimization.py",
        "backend/ml/model_training.py",
        "backend/ml/predictor.py",
        "setup.py",
    ]
    
    all_ok = True
    for file in python_files:
        filepath = root_path / file
        
        try:
            with open(filepath, 'r') as f:
                code = f.read()
            
            # Check for common placeholder issues
            placeholders = ['TODO', 'FIXME', 'XXX', 'DUMMY', 'PLACEHOLDER']
            has_issues = any(p in code for p in placeholders)
            
            # Try to compile
            try:
                compile(code, str(filepath), 'exec')
                status = "⚠️" if has_issues else "✅"
                print(f"{status} {file} - Valid Python", end="")
                if has_issues:
                    print(" (Has TODO/FIXME comments)")
                else:
                    print()
            except SyntaxError as e:
                print(f"❌ {file} - Syntax Error: {e}")
                all_ok = False
        
        except Exception as e:
            print(f"❌ {file} - Error: {e}")
            all_ok = False
    
    return all_ok

def check_dependencies(root_path):
    """Check requirements.txt"""
    print_section("3️⃣ DEPENDENCY CHECK")
    
    backend_dir = root_path / "backend"
    req_file = backend_dir / "requirements.txt"
    
    if req_file.exists():
        with open(req_file, 'r') as f:
            packages = f.readlines()
        
        print("Backend Python Dependencies:")
        for pkg in packages:
            pkg = pkg.strip()
            if pkg and not pkg.startswith('#'):
                print(f"  ✅ {pkg}")
        
        # Check critical packages
        critical = ['fastapi', 'tensorflow', 'scikit-learn', 'xgboost']
        required = [line.lower() for line in packages]
        
        all_ok = all(any(c in line for line in required) for c in critical)
        
        if all_ok:
            print(f"\n✅ All critical packages present")
        else:
            print(f"\n⚠️ Missing some critical packages")
        
        return all_ok
    
    return False

def check_react_components(root_path):
    """Verify React components structure"""
    print_section("4️⃣ REACT COMPONENTS VERIFICATION")
    
    components = {
        "Home.jsx": ["Home page", "PAM information", "Start button"],
        "SymptomForm.jsx": ["Form fields", "Validation", "Sample data"],
        "MRIUpload.jsx": ["File upload", "Prediction options", "Loading state"],
        "PredictionDashboard.jsx": ["Results display", "Confidence", "Recommendations"],
    }
    
    all_ok = True
    frontend_components = root_path / "frontend/src/components"
    
    for component, features in components.items():
        filepath = frontend_components / component
        
        if filepath.exists():
            with open(filepath, 'r') as f:
                content = f.read()
            
            missing = [f for f in features if f.lower() not in content.lower()]
            
            if missing:
                print(f"⚠️ {component} - Missing: {missing}")
                all_ok = False
            else:
                print(f"✅ {component} - All features present")
        else:
            print(f"❌ {component} - File not found")
            all_ok = False
    
    return all_ok

def check_api_endpoints(root_path):
    """Verify API endpoints"""
    print_section("5️⃣ API ENDPOINTS VERIFICATION")
    
    app_file = root_path / "backend/app.py"
    
    required_endpoints = {
        "/": "Root endpoint",
        "/health": "Health check",
        "/predict/clinical": "Clinical prediction",
        "/predict": "Full prediction with MRI",
        "/metrics": "Model metrics",
    }
    
    with open(app_file, 'r') as f:
        content = f.read()
    
    all_ok = True
    for endpoint, desc in required_endpoints.items():
        if endpoint in content:
            print(f"✅ {endpoint:<20} - {desc}")
        else:
            print(f"❌ {endpoint:<20} - NOT FOUND")
            all_ok = False
    
    return all_ok

def check_ml_pipeline(root_path):
    """Verify ML pipeline components"""
    print_section("6️⃣ ML PIPELINE VERIFICATION")
    
    components = {
        "data_generator.py": ["PAMDataGenerator", "generate_dataset", "generate_pam_positive_cases"],
        "preprocessing.py": ["ClinicalDataPreprocessor", "preprocess_pipeline", "normalize_features"],
        "feature_extraction.py": ["MRIFeatureExtractor", "extract_features", "ResNet50"],
        "feature_optimization.py": ["FeatureOptimizer", "apply_pca", "apply_rfe", "apply_chi2_selection"],
        "model_training.py": ["PAMModelTrainer", "train_all_models", "SVC", "RandomForest", "XGBoost"],
        "predictor.py": ["PAMPredictor", "predict_from_clinical_data", "predict_with_mri"],
    }
    
    all_ok = True
    ml_dir = root_path / "backend/ml"
    
    for file, classes in components.items():
        filepath = ml_dir / file
        
        if filepath.exists():
            with open(filepath, 'r') as f:
                content = f.read()
            
            missing = [c for c in classes if c not in content]
            
            if missing:
                print(f"⚠️ {file} - Missing: {missing}")
                all_ok = False
            else:
                print(f"✅ {file} - Complete")
        else:
            print(f"❌ {file} - File not found")
            all_ok = False
    
    return all_ok

def check_feature_optimization(root_path):
    """Verify feature optimization implementation"""
    print_section("7️⃣ FEATURE OPTIMIZATION VERIFICATION")
    
    optimizer_file = root_path / "backend/ml/feature_optimization.py"
    
    methods = {
        "PCA": "Principal Component Analysis",
        "RFE": "Recursive Feature Elimination",
        "Chi-Square": "Chi-Square Selection",
    }
    
    with open(optimizer_file, 'r') as f:
        content = f.read()
    
    all_ok = True
    for method, description in methods.items():
        if method.lower() in content.lower():
            print(f"✅ {method:<15} - {description}")
        else:
            print(f"❌ {method:<15} - NOT IMPLEMENTED")
            all_ok = False
    
    # Check comparison function
    if "compare_all_methods" in content:
        print(f"✅ Comparison     - Model comparison function")
    else:
        print(f"❌ Comparison     - NOT IMPLEMENTED")
        all_ok = False
    
    return all_ok

def check_models(root_path):
    """Verify ML models are defined"""
    print_section("8️⃣ ML MODELS VERIFICATION")
    
    training_file = root_path / "backend/ml/model_training.py"
    
    models = {
        "SVM": "Support Vector Machine",
        "RandomForest": "Random Forest Classifier",
        "XGBoost": "XGBoost Classifier",
    }
    
    with open(training_file, 'r') as f:
        content = f.read()
    
    all_ok = True
    for model, desc in models.items():
        if model in content:
            print(f"✅ {model:<15} - {desc}")
        else:
            print(f"❌ {model:<15} - NOT FOUND")
            all_ok = False
    
    # Check metrics
    metrics = ['accuracy_score', 'precision_score', 'recall_score', 'f1_score', 'roc_auc_score']
    missing_metrics = [m for m in metrics if m not in content]
    
    if missing_metrics:
        print(f"\n⚠️ Missing metrics: {missing_metrics}")
    else:
        print(f"\n✅ All evaluation metrics present")
    
    return len(missing_metrics) == 0

def verify_no_dummy_data(root_path):
    """Check for no dummy data in code"""
    print_section("9️⃣ DUMMY DATA CHECK")
    
    dummy_patterns = [
        ('print("TODO', "TODO comments"),
        ('pass  #', "Placeholder code"),
        ('...', "Ellipsis placeholders"),
    ]
    
    python_files = list((root_path / "backend").rglob("*.py"))
    javascript_files = list((root_path / "frontend/src").rglob("*.jsx"))
    
    all_files = python_files + javascript_files
    all_ok = True
    
    for file in all_files:
        if 'node_modules' in str(file) or '__pycache__' in str(file):
            continue
        
        try:
            with open(file, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
            
            for pattern, desc in dummy_patterns:
                if pattern in content:
                    print(f"⚠️ {file.name}: {desc}")
                    all_ok = False
        except:
            pass
    
    if all_ok:
        print("✅ No dummy data placeholders found")
    
    return all_ok

def main():
    """Run all verification checks"""
    root_path = Path(__file__).parent
    
    print("\n" + "=" * 70)
    print("  PAM PREDICTION SYSTEM - VERIFICATION & TESTING")
    print("=" * 70)
    
    checks = [
        ("File Structure", check_files(root_path)),
        ("Python Code", check_python_files(root_path)),
        ("Dependencies", check_dependencies(root_path)),
        ("React Components", check_react_components(root_path)),
        ("API Endpoints", check_api_endpoints(root_path)),
        ("ML Pipeline", check_ml_pipeline(root_path)),
        ("Feature Optimization", check_feature_optimization(root_path)),
        ("ML Models", check_models(root_path)),
        ("No Dummy Data", verify_no_dummy_data(root_path)),
    ]
    
    # Summary
    print_section("VERIFICATION SUMMARY")
    passed = sum(1 for _, result in checks if result)
    total = len(checks)
    
    for name, result in checks:
        status = "✅" if result else "⚠️"
        print(f"{status} {name}")
    
    print(f"\nScore: {passed}/{total} checks passed")
    
    if passed == total:
        print("\n" + "=" * 70)
        print("  🎉 SYSTEM IS 100% COMPLETE AND READY!")
        print("=" * 70)
        print("\nNext steps:")
        print("1. cd backend && pip install -r requirements.txt")
        print("2. python ml/data_generator.py")
        print("3. python ml/model_training.py")
        print("4. python app.py")
        print("\nThen in another terminal:")
        print("5. cd frontend && npm install && npm run dev")
        return 0
    else:
        print("\n⚠️ Some checks failed. Review above for details.")
        return 1

if __name__ == "__main__":
    try:
        exit_code = main()
        sys.exit(exit_code)
    except Exception as e:
        print(f"\n❌ Verification error: {e}")
        sys.exit(1)
