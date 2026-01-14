"""
PAM Prediction System - Machine Learning Pipeline

This package contains all machine learning components for PAM early prediction.

Modules:
- data_generator: Synthetic PAM clinical data generation
- preprocessing: Data cleaning and normalization
- feature_extraction: MRI and clinical feature extraction
- feature_optimization: PCA, RFE, Chi-Square optimization
- model_training: SVM, Random Forest, XGBoost training
- predictor: Real-time prediction engine
"""

__version__ = "1.0.0"
__author__ = "PAM Prediction Team"

# Package imports for easier access
from .data_generator import PAMDataGenerator
from .preprocessing import ClinicalDataPreprocessor
from .feature_extraction import MRIFeatureExtractor, CombinedFeatureExtractor
from .feature_optimization import FeatureOptimizer
from .model_training import PAMModelTrainer
from .predictor import PAMPredictor

__all__ = [
    'PAMDataGenerator',
    'ClinicalDataPreprocessor',
    'MRIFeatureExtractor',
    'CombinedFeatureExtractor',
    'FeatureOptimizer',
    'PAMModelTrainer',
    'PAMPredictor',
]
