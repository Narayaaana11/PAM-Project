"""
Feature Optimization Module

Implements multiple feature selection/reduction techniques:
1. Principal Component Analysis (PCA)
2. Recursive Feature Elimination (RFE)
3. Chi-Square feature selection

Compares performance before and after optimization.
"""

import numpy as np
import pandas as pd
from sklearn.decomposition import PCA
from sklearn.feature_selection import RFE, SelectKBest, chi2, f_classif
from sklearn.ensemble import RandomForestClassifier
import joblib


class FeatureOptimizer:
    """Optimize features using various dimensionality reduction techniques"""
    
    def __init__(self):
        self.pca = None
        self.rfe = None
        self.chi2_selector = None
        self.optimization_method = None
        self.feature_names = None
        
    def apply_pca(self, X_train, X_test=None, variance_threshold=0.95):
        """
        Apply Principal Component Analysis
        
        Args:
            X_train: Training features
            X_test: Testing features (optional)
            variance_threshold: Cumulative variance to preserve (default 95%)
            
        Returns:
            Transformed features
        """
        print(f"\n🔹 Applying PCA (preserving {variance_threshold*100}% variance)...")
        
        self.pca = PCA(n_components=variance_threshold, random_state=42)
        X_train_pca = self.pca.fit_transform(X_train)
        
        n_components = self.pca.n_components_
        explained_variance = self.pca.explained_variance_ratio_.sum()
        
        print(f"   ✅ Reduced from {X_train.shape[1]} to {n_components} features")
        print(f"   ✅ Explained variance: {explained_variance*100:.2f}%")
        
        if X_test is not None:
            X_test_pca = self.pca.transform(X_test)
            return X_train_pca, X_test_pca
        
        return X_train_pca
    
    def apply_rfe(self, X_train, y_train, X_test=None, n_features=20):
        """
        Apply Recursive Feature Elimination
        
        Args:
            X_train: Training features
            y_train: Training labels
            X_test: Testing features (optional)
            n_features: Number of features to select
            
        Returns:
            Transformed features
        """
        print(f"\n🔹 Applying RFE (selecting top {n_features} features)...")
        
        # Use Random Forest as the estimator
        estimator = RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=-1)
        
        self.rfe = RFE(estimator=estimator, n_features_to_select=n_features, step=1)
        X_train_rfe = self.rfe.fit_transform(X_train, y_train)
        
        selected_features = self.rfe.support_
        feature_ranking = self.rfe.ranking_
        
        print(f"   ✅ Selected {selected_features.sum()} features")
        print(f"   ✅ Feature ranking computed")
        
        if X_test is not None:
            X_test_rfe = self.rfe.transform(X_test)
            return X_train_rfe, X_test_rfe
        
        return X_train_rfe
    
    def apply_chi2_selection(self, X_train, y_train, X_test=None, k=15):
        """
        Apply Chi-Square feature selection
        
        Args:
            X_train: Training features (must be non-negative)
            y_train: Training labels
            X_test: Testing features (optional)
            k: Number of top features to select
            
        Returns:
            Transformed features
        """
        print(f"\n🔹 Applying Chi-Square selection (top {k} features)...")
        
        # Ensure all values are non-negative for chi2
        X_train_nonneg = np.abs(X_train)
        
        self.chi2_selector = SelectKBest(score_func=chi2, k=k)
        X_train_chi2 = self.chi2_selector.fit_transform(X_train_nonneg, y_train)
        
        scores = self.chi2_selector.scores_
        selected_indices = self.chi2_selector.get_support(indices=True)
        
        print(f"   ✅ Selected {len(selected_indices)} features")
        print(f"   ✅ Top feature indices: {selected_indices[:5]}")
        
        if X_test is not None:
            X_test_nonneg = np.abs(X_test)
            X_test_chi2 = self.chi2_selector.transform(X_test_nonneg)
            return X_train_chi2, X_test_chi2
        
        return X_train_chi2
    
    def compare_all_methods(self, X_train, y_train, X_test, y_test, 
                           model=None, feature_names=None):
        """
        Compare all feature optimization methods
        
        Args:
            X_train, y_train: Training data
            X_test, y_test: Testing data
            model: ML model to evaluate (default: Random Forest)
            feature_names: Original feature names
            
        Returns:
            Dictionary with comparison results
        """
        from sklearn.ensemble import RandomForestClassifier
        from sklearn.metrics import accuracy_score, f1_score
        
        if model is None:
            model = RandomForestClassifier(n_estimators=100, random_state=42)
        
        self.feature_names = feature_names
        results = {}
        
        print("\n" + "=" * 70)
        print("🔬 Comparing Feature Optimization Methods")
        print("=" * 70)
        
        # 1. Baseline (no optimization)
        print("\n1️⃣ Baseline (No Optimization)")
        print(f"   Features: {X_train.shape[1]}")
        model.fit(X_train, y_train)
        y_pred = model.predict(X_test)
        
        results['baseline'] = {
            'n_features': X_train.shape[1],
            'accuracy': accuracy_score(y_test, y_pred),
            'f1_score': f1_score(y_test, y_pred, average='weighted')
        }
        print(f"   Accuracy: {results['baseline']['accuracy']:.4f}")
        print(f"   F1-Score: {results['baseline']['f1_score']:.4f}")
        
        # 2. PCA
        print("\n2️⃣ PCA Optimization")
        X_train_pca, X_test_pca = self.apply_pca(X_train, X_test, variance_threshold=0.95)
        model.fit(X_train_pca, y_train)
        y_pred_pca = model.predict(X_test_pca)
        
        results['pca'] = {
            'n_features': X_train_pca.shape[1],
            'accuracy': accuracy_score(y_test, y_pred_pca),
            'f1_score': f1_score(y_test, y_pred_pca, average='weighted')
        }
        print(f"   Accuracy: {results['pca']['accuracy']:.4f}")
        print(f"   F1-Score: {results['pca']['f1_score']:.4f}")
        
        # 3. RFE
        print("\n3️⃣ RFE Optimization")
        n_rfe_features = min(20, X_train.shape[1] - 1)
        X_train_rfe, X_test_rfe = self.apply_rfe(X_train, y_train, X_test, 
                                                   n_features=n_rfe_features)
        model.fit(X_train_rfe, y_train)
        y_pred_rfe = model.predict(X_test_rfe)
        
        results['rfe'] = {
            'n_features': X_train_rfe.shape[1],
            'accuracy': accuracy_score(y_test, y_pred_rfe),
            'f1_score': f1_score(y_test, y_pred_rfe, average='weighted')
        }
        print(f"   Accuracy: {results['rfe']['accuracy']:.4f}")
        print(f"   F1-Score: {results['rfe']['f1_score']:.4f}")
        
        # 4. Chi-Square
        print("\n4️⃣ Chi-Square Selection")
        k_chi2 = min(15, X_train.shape[1] - 1)
        X_train_chi2, X_test_chi2 = self.apply_chi2_selection(X_train, y_train, X_test, k=k_chi2)
        model.fit(X_train_chi2, y_train)
        y_pred_chi2 = model.predict(X_test_chi2)
        
        results['chi2'] = {
            'n_features': X_train_chi2.shape[1],
            'accuracy': accuracy_score(y_test, y_pred_chi2),
            'f1_score': f1_score(y_test, y_pred_chi2, average='weighted')
        }
        print(f"   Accuracy: {results['chi2']['accuracy']:.4f}")
        print(f"   F1-Score: {results['chi2']['f1_score']:.4f}")
        
        # Summary
        print("\n" + "=" * 70)
        print("📊 Comparison Summary")
        print("=" * 70)
        
        df_results = pd.DataFrame(results).T
        df_results = df_results.sort_values('accuracy', ascending=False)
        
        print(df_results.to_string())
        
        # Determine best method
        best_method = df_results.index[0]
        improvement = (df_results.loc[best_method, 'accuracy'] - 
                      results['baseline']['accuracy']) * 100
        
        print(f"\n🏆 Best Method: {best_method.upper()}")
        print(f"   Accuracy Improvement: +{improvement:.2f}%")
        
        return results, best_method
    
    def save_optimizer(self, method='pca', filepath='models/feature_optimizer.pkl'):
        """Save the feature optimizer"""
        import os
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        
        optimizer_data = {
            'method': method,
            'pca': self.pca,
            'rfe': self.rfe,
            'chi2_selector': self.chi2_selector,
            'feature_names': self.feature_names
        }
        
        joblib.dump(optimizer_data, filepath)
        print(f"\n💾 Feature optimizer ({method}) saved to: {filepath}")
    
    @staticmethod
    def load_optimizer(filepath='models/feature_optimizer.pkl'):
        """Load saved feature optimizer"""
        optimizer_data = joblib.load(filepath)
        
        optimizer = FeatureOptimizer()
        optimizer.optimization_method = optimizer_data['method']
        optimizer.pca = optimizer_data['pca']
        optimizer.rfe = optimizer_data['rfe']
        optimizer.chi2_selector = optimizer_data['chi2_selector']
        optimizer.feature_names = optimizer_data['feature_names']
        
        print(f"✅ Feature optimizer loaded: {optimizer.optimization_method}")
        return optimizer
    
    def transform(self, X, method=None):
        """Transform features using the selected method"""
        if method is None:
            method = self.optimization_method
        
        if method == 'pca':
            return self.pca.transform(X)
        elif method == 'rfe':
            return self.rfe.transform(X)
        elif method == 'chi2':
            return self.chi2_selector.transform(np.abs(X))
        else:
            return X  # No transformation


def main():
    """Test feature optimization"""
    from preprocessing import ClinicalDataPreprocessor
    
    print("=" * 70)
    print("🧪 Testing Feature Optimization")
    print("=" * 70)
    
    # Load preprocessed data
    preprocessor = ClinicalDataPreprocessor()
    X_train, X_test, y_train, y_test = preprocessor.preprocess_pipeline()
    
    # Initialize optimizer
    optimizer = FeatureOptimizer()
    
    # Compare all methods
    results, best_method = optimizer.compare_all_methods(
        X_train, y_train, X_test, y_test,
        feature_names=preprocessor.feature_names
    )
    
    # Save the best optimizer
    optimizer.save_optimizer(method=best_method)
    
    print("\n✅ Feature optimization test complete!")


if __name__ == "__main__":
    main()
