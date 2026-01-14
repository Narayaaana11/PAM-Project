"""
Prediction Module

Handles real-time PAM prediction using trained models.
Combines clinical symptoms and MRI features for inference.
"""

import numpy as np
import joblib
from feature_extraction import MRIFeatureExtractor
import os


class PAMPredictor:
    """Real-time PAM prediction engine"""
    
    def __init__(self, model_path='models/best_model.pkl',
                 preprocessor_path='models/preprocessor.pkl',
                 optimizer_path='models/feature_optimizer.pkl'):
        """
        Initialize predictor with trained model and preprocessors
        
        Args:
            model_path: Path to trained model
            preprocessor_path: Path to data preprocessor
            optimizer_path: Path to feature optimizer
        """
        self.model_data = None
        self.preprocessor_data = None
        self.optimizer_data = None
        self.mri_extractor = None
        
        # Load all components
        self.load_components(model_path, preprocessor_path, optimizer_path)
    
    def load_components(self, model_path, preprocessor_path, optimizer_path):
        """Load all necessary components"""
        print("🔹 Loading prediction components...")
        
        # Load model
        if os.path.exists(model_path):
            self.model_data = joblib.load(model_path)
            print(f"   ✅ Model loaded: {self.model_data['model_name']}")
        else:
            raise FileNotFoundError(f"Model not found: {model_path}")
        
        # Load preprocessor
        if os.path.exists(preprocessor_path):
            self.preprocessor_data = joblib.load(preprocessor_path)
            print(f"   ✅ Preprocessor loaded")
        else:
            print(f"   ⚠️  Preprocessor not found, using default scaling")
        
        # Load feature optimizer
        if os.path.exists(optimizer_path):
            self.optimizer_data = joblib.load(optimizer_path)
            print(f"   ✅ Feature optimizer loaded: {self.optimizer_data['method']}")
        else:
            print(f"   ⚠️  Feature optimizer not found, skipping optimization")
        
        # Initialize MRI feature extractor (optional)
        # Commented out to avoid loading heavy model during API startup
        # self.mri_extractor = MRIFeatureExtractor()
    
    def preprocess_clinical_data(self, clinical_dict):
        """
        Preprocess clinical symptom data
        
        Args:
            clinical_dict: Dictionary with clinical features
            
        Returns:
            Preprocessed numpy array
        """
        # Expected features
        expected_features = [
            'age', 'gender', 'fever', 'headache_severity',
            'vomiting', 'neck_stiffness', 'seizures', 'freshwater_exposure',
            'csf_wbc', 'csf_glucose', 'csf_protein'
        ]
        
        # Extract values in correct order
        values = []
        for feat in expected_features:
            if feat not in clinical_dict:
                raise ValueError(f"Missing feature: {feat}")
            values.append(clinical_dict[feat])
        
        # Convert to numpy array
        X = np.array(values).reshape(1, -1)
        
        # Apply preprocessing if available
        if self.preprocessor_data:
            scaler = self.preprocessor_data['scaler']
            X = scaler.transform(X)
        
        return X
    
    def optimize_features(self, X):
        """
        Apply feature optimization
        
        Args:
            X: Feature array
            
        Returns:
            Optimized features
        """
        if not self.optimizer_data:
            return X
        
        method = self.optimizer_data['method']
        
        if method == 'pca':
            pca = self.optimizer_data['pca']
            return pca.transform(X)
        
        elif method == 'rfe':
            rfe = self.optimizer_data['rfe']
            return rfe.transform(X)
        
        elif method == 'chi2':
            selector = self.optimizer_data['chi2_selector']
            return selector.transform(np.abs(X))
        
        return X
    
    def predict_from_clinical_data(self, clinical_dict):
        """
        Predict PAM from clinical symptoms only
        
        Args:
            clinical_dict: Dictionary with clinical features
            
        Returns:
            Dictionary with prediction results
        """
        # Preprocess
        X = self.preprocess_clinical_data(clinical_dict)
        
        # Optimize features
        X_opt = self.optimize_features(X)
        
        # Predict
        model = self.model_data['model']
        prediction = model.predict(X_opt)[0]
        probability = model.predict_proba(X_opt)[0]
        
        return {
            'prediction': int(prediction),
            'prediction_label': 'PAM Detected' if prediction == 1 else 'No PAM',
            'confidence': float(probability[prediction]),
            'probability_pam': float(probability[1]),
            'probability_no_pam': float(probability[0]),
            'model_used': self.model_data['model_name']
        }
    
    def predict_with_mri(self, clinical_dict, mri_image):
        """
        Predict PAM combining clinical data and MRI image
        
        Args:
            clinical_dict: Dictionary with clinical features
            mri_image: MRI image (file path, bytes, or numpy array)
            
        Returns:
            Dictionary with prediction results
        """
        # Initialize MRI extractor if not already done
        if self.mri_extractor is None:
            try:
                self.mri_extractor = MRIFeatureExtractor()
            except ImportError as e:
                raise ImportError(
                    "TensorFlow is required for MRI analysis. "
                    "Install with: pip install tensorflow\n"
                    "For now, please use clinical-only predictions at /predict/clinical"
                ) from e
        
        # Extract clinical features
        clinical_features = self.preprocess_clinical_data(clinical_dict)
        
        # Extract MRI features
        mri_features = self.mri_extractor.extract_features(mri_image)
        mri_features = mri_features.reshape(1, -1)
        
        # Combine features
        X_combined = np.hstack([clinical_features, mri_features])
        
        # Optimize features
        X_opt = self.optimize_features(X_combined)
        
        # Predict
        model = self.model_data['model']
        prediction = model.predict(X_opt)[0]
        probability = model.predict_proba(X_opt)[0]
        
        return {
            'prediction': int(prediction),
            'prediction_label': 'PAM Detected' if prediction == 1 else 'No PAM',
            'confidence': float(probability[prediction]),
            'probability_pam': float(probability[1]),
            'probability_no_pam': float(probability[0]),
            'model_used': self.model_data['model_name'],
            'features_used': {
                'clinical': clinical_features.shape[1],
                'mri': mri_features.shape[1],
                'total': X_combined.shape[1]
            }
        }
    
    def get_model_info(self):
        """Get information about loaded model"""
        if not self.model_data:
            return {}
        
        return {
            'model_name': self.model_data['model_name'],
            'metrics': self.model_data['metrics'],
            'optimization_method': self.optimizer_data['method'] if self.optimizer_data else 'none'
        }


def main():
    """Test predictor"""
    print("=" * 70)
    print("🧪 Testing PAM Predictor")
    print("=" * 70)
    
    # Initialize predictor
    try:
        predictor = PAMPredictor()
    except FileNotFoundError as e:
        print(f"\n⚠️  {e}")
        print("Please run model_training.py first to generate trained model.")
        return
    
    # Test clinical-only prediction
    print("\n🔹 Test Case 1: Clinical Data Only")
    
    test_patient = {
        'age': 15,
        'gender': 1,  # Male
        'fever': 1,  # Yes
        'headache_severity': 5,  # Severe
        'vomiting': 1,  # Yes
        'neck_stiffness': 1,  # Yes
        'seizures': 1,  # Yes
        'freshwater_exposure': 1,  # Yes (swimming in lake)
        'csf_wbc': 500,  # Elevated
        'csf_glucose': 45,  # Low
        'csf_protein': 150  # High
    }
    
    result = predictor.predict_from_clinical_data(test_patient)
    
    print(f"\n📊 Prediction Results:")
    print(f"   Prediction: {result['prediction_label']}")
    print(f"   Confidence: {result['confidence']*100:.1f}%")
    print(f"   PAM Probability: {result['probability_pam']*100:.1f}%")
    print(f"   Model: {result['model_used']}")
    
    # Model info
    print("\n" + "=" * 70)
    print("🤖 Model Information")
    print("=" * 70)
    
    info = predictor.get_model_info()
    print(f"\nModel: {info['model_name']}")
    print(f"Optimization: {info['optimization_method'].upper()}")
    print(f"\nPerformance Metrics:")
    for metric, value in info['metrics'].items():
        print(f"   {metric.capitalize():<15}: {value:.4f}")
    
    print("\n✅ Predictor test complete!")


if __name__ == "__main__":
    main()
