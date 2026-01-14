"""
Data Preprocessing Module

Handles missing values, encoding, normalization, and train-test splitting
for PAM clinical data.
"""

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.impute import SimpleImputer
import joblib


class ClinicalDataPreprocessor:
    """Preprocess clinical symptom data for ML models"""
    
    def __init__(self):
        self.scaler = StandardScaler()
        self.imputer = SimpleImputer(strategy='median')
        self.feature_names = None
        
    def load_data(self, filepath='data/clinical_data.csv'):
        """Load clinical data from CSV"""
        df = pd.read_csv(filepath)
        print(f"✅ Loaded {len(df)} samples from {filepath}")
        return df
    
    def split_features_target(self, df):
        """Separate features and target variable"""
        X = df.drop('pam_label', axis=1)
        y = df['pam_label']
        self.feature_names = X.columns.tolist()
        
        print(f"🔹 Features shape: {X.shape}")
        print(f"🔹 Target distribution:")
        print(f"   PAM-negative (0): {(y == 0).sum()}")
        print(f"   PAM-positive (1): {(y == 1).sum()}")
        
        return X, y
    
    def handle_missing_values(self, X):
        """Impute missing values using median strategy"""
        n_missing = X.isnull().sum().sum()
        if n_missing > 0:
            print(f"⚠️  Found {n_missing} missing values, imputing with median...")
            X_imputed = pd.DataFrame(
                self.imputer.fit_transform(X),
                columns=X.columns
            )
            return X_imputed
        else:
            print("✅ No missing values found")
            return X
    
    def normalize_features(self, X_train, X_test=None):
        """Normalize features using StandardScaler"""
        print("🔹 Normalizing features...")
        
        # Fit on training data
        X_train_scaled = self.scaler.fit_transform(X_train)
        
        # Transform test data if provided
        if X_test is not None:
            X_test_scaled = self.scaler.transform(X_test)
            return X_train_scaled, X_test_scaled
        
        return X_train_scaled
    
    def create_train_test_split(self, X, y, test_size=0.2, random_state=42):
        """Split data into training and testing sets"""
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, 
            test_size=test_size, 
            random_state=random_state,
            stratify=y  # Maintain class distribution
        )
        
        print(f"\n📊 Data Split:")
        print(f"   Training samples: {len(X_train)}")
        print(f"   Testing samples: {len(X_test)}")
        print(f"   Train PAM ratio: {y_train.mean()*100:.1f}%")
        print(f"   Test PAM ratio: {y_test.mean()*100:.1f}%")
        
        return X_train, X_test, y_train, y_test
    
    def preprocess_pipeline(self, filepath='data/clinical_data.csv'):
        """
        Complete preprocessing pipeline
        
        Returns:
            X_train, X_test, y_train, y_test (all normalized and ready for ML)
        """
        print("\n" + "=" * 70)
        print("🔄 Starting Preprocessing Pipeline")
        print("=" * 70)
        
        # Step 1: Load data
        df = self.load_data(filepath)
        
        # Step 2: Split features and target
        X, y = self.split_features_target(df)
        
        # Step 3: Handle missing values
        X = self.handle_missing_values(X)
        
        # Step 4: Train-test split
        X_train, X_test, y_train, y_test = self.create_train_test_split(X, y)
        
        # Step 5: Normalize
        X_train_scaled, X_test_scaled = self.normalize_features(X_train, X_test)
        
        print("\n✅ Preprocessing complete!")
        print("=" * 70)
        
        return X_train_scaled, X_test_scaled, y_train, y_test
    
    def save_preprocessor(self, filepath='models/preprocessor.pkl'):
        """Save scaler and imputer for later use"""
        import os
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        
        preprocessor_data = {
            'scaler': self.scaler,
            'imputer': self.imputer,
            'feature_names': self.feature_names
        }
        joblib.dump(preprocessor_data, filepath)
        print(f"💾 Preprocessor saved to: {filepath}")
    
    @staticmethod
    def load_preprocessor(filepath='models/preprocessor.pkl'):
        """Load saved preprocessor"""
        preprocessor_data = joblib.load(filepath)
        
        preprocessor = ClinicalDataPreprocessor()
        preprocessor.scaler = preprocessor_data['scaler']
        preprocessor.imputer = preprocessor_data['imputer']
        preprocessor.feature_names = preprocessor_data['feature_names']
        
        print(f"✅ Preprocessor loaded from: {filepath}")
        return preprocessor


def main():
    """Test preprocessing pipeline"""
    preprocessor = ClinicalDataPreprocessor()
    X_train, X_test, y_train, y_test = preprocessor.preprocess_pipeline()
    
    print(f"\n📋 Preprocessed Data Summary:")
    print(f"   X_train shape: {X_train.shape}")
    print(f"   X_test shape: {X_test.shape}")
    print(f"   Features: {preprocessor.feature_names}")
    
    # Save preprocessor
    preprocessor.save_preprocessor()


if __name__ == "__main__":
    main()
