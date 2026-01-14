"""
Model Training and Evaluation Module

Trains multiple ML models (SVM, Random Forest, XGBoost) and compares performance.
Includes comprehensive evaluation metrics and model selection.
"""

import numpy as np
import pandas as pd
from sklearn.svm import SVC
from sklearn.ensemble import RandomForestClassifier
from xgboost import XGBClassifier
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    roc_auc_score, classification_report, confusion_matrix
)
import joblib
import matplotlib.pyplot as plt
import seaborn as sns
import os


class PAMModelTrainer:
    """Train and evaluate multiple ML models for PAM prediction"""
    
    def __init__(self):
        self.models = {}
        self.results = {}
        self.best_model_name = None
        self.best_model = None
        
    def initialize_models(self):
        """Initialize all ML models with optimized hyperparameters"""
        self.models = {
            'SVM': SVC(
                kernel='rbf',
                C=10,
                gamma='scale',
                probability=True,
                random_state=42
            ),
            'RandomForest': RandomForestClassifier(
                n_estimators=200,
                max_depth=15,
                min_samples_split=5,
                min_samples_leaf=2,
                random_state=42,
                n_jobs=-1
            ),
            'XGBoost': XGBClassifier(
                n_estimators=150,
                max_depth=6,
                learning_rate=0.1,
                subsample=0.8,
                colsample_bytree=0.8,
                random_state=42,
                use_label_encoder=False,
                eval_metric='logloss'
            )
        }
        
        print("✅ Initialized models:")
        for name in self.models.keys():
            print(f"   - {name}")
    
    def train_single_model(self, name, model, X_train, y_train):
        """Train a single model"""
        print(f"\n🔹 Training {name}...")
        model.fit(X_train, y_train)
        print(f"   ✅ Training complete!")
        return model
    
    def evaluate_model(self, name, model, X_test, y_test):
        """Evaluate model performance"""
        # Predictions
        y_pred = model.predict(X_test)
        y_proba = model.predict_proba(X_test)[:, 1]
        
        # Calculate metrics
        metrics = {
            'accuracy': accuracy_score(y_test, y_pred),
            'precision': precision_score(y_test, y_pred, average='weighted', zero_division=0),
            'recall': recall_score(y_test, y_pred, average='weighted', zero_division=0),
            'f1_score': f1_score(y_test, y_pred, average='weighted', zero_division=0),
            'roc_auc': roc_auc_score(y_test, y_proba)
        }
        
        # Confusion matrix
        cm = confusion_matrix(y_test, y_pred)
        
        # Classification report
        report = classification_report(y_test, y_pred, output_dict=True, zero_division=0)
        
        return {
            'metrics': metrics,
            'predictions': y_pred,
            'probabilities': y_proba,
            'confusion_matrix': cm,
            'classification_report': report
        }
    
    def train_all_models(self, X_train, y_train, X_test, y_test):
        """Train and evaluate all models"""
        print("\n" + "=" * 70)
        print("🚀 Training All Models")
        print("=" * 70)
        
        self.initialize_models()
        
        for name, model in self.models.items():
            # Train model
            trained_model = self.train_single_model(name, model, X_train, y_train)
            
            # Evaluate model
            evaluation = self.evaluate_model(name, trained_model, X_test, y_test)
            
            # Store results
            self.results[name] = {
                'model': trained_model,
                'evaluation': evaluation
            }
            
            # Print metrics
            print(f"\n📊 {name} Performance:")
            for metric, value in evaluation['metrics'].items():
                print(f"   {metric.capitalize():<15}: {value:.4f}")
        
        # Select best model
        self._select_best_model()
    
    def _select_best_model(self):
        """Select the best performing model based on F1-score"""
        print("\n" + "=" * 70)
        print("🏆 Model Selection")
        print("=" * 70)
        
        # Compare models
        comparison = {}
        for name, result in self.results.items():
            comparison[name] = result['evaluation']['metrics']
        
        df_comparison = pd.DataFrame(comparison).T
        df_comparison = df_comparison.sort_values('f1_score', ascending=False)
        
        print("\n📊 Model Comparison:")
        print(df_comparison.to_string())
        
        # Select best
        self.best_model_name = df_comparison.index[0]
        self.best_model = self.results[self.best_model_name]['model']
        
        print(f"\n🥇 Best Model: {self.best_model_name}")
        print(f"   F1-Score: {df_comparison.loc[self.best_model_name, 'f1_score']:.4f}")
        print(f"   Accuracy: {df_comparison.loc[self.best_model_name, 'accuracy']:.4f}")
        print(f"   ROC-AUC: {df_comparison.loc[self.best_model_name, 'roc_auc']:.4f}")
        
        return df_comparison
    
    def plot_confusion_matrices(self, save_path='results'):
        """Plot confusion matrices for all models"""
        os.makedirs(save_path, exist_ok=True)
        
        n_models = len(self.results)
        fig, axes = plt.subplots(1, n_models, figsize=(5*n_models, 4))
        
        if n_models == 1:
            axes = [axes]
        
        for idx, (name, result) in enumerate(self.results.items()):
            cm = result['evaluation']['confusion_matrix']
            
            sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', ax=axes[idx],
                       xticklabels=['No PAM', 'PAM'],
                       yticklabels=['No PAM', 'PAM'])
            axes[idx].set_title(f'{name}\nConfusion Matrix')
            axes[idx].set_ylabel('True Label')
            axes[idx].set_xlabel('Predicted Label')
        
        plt.tight_layout()
        filepath = os.path.join(save_path, 'confusion_matrices.png')
        plt.savefig(filepath, dpi=150, bbox_inches='tight')
        print(f"\n💾 Confusion matrices saved to: {filepath}")
        plt.close()
    
    def plot_model_comparison(self, save_path='results'):
        """Plot bar chart comparing all models"""
        os.makedirs(save_path, exist_ok=True)
        
        # Prepare data
        metrics = ['accuracy', 'precision', 'recall', 'f1_score', 'roc_auc']
        model_names = list(self.results.keys())
        
        data = {metric: [] for metric in metrics}
        
        for name in model_names:
            for metric in metrics:
                value = self.results[name]['evaluation']['metrics'][metric]
                data[metric].append(value)
        
        # Create plot
        fig, ax = plt.subplots(figsize=(12, 6))
        
        x = np.arange(len(model_names))
        width = 0.15
        
        for i, metric in enumerate(metrics):
            offset = width * i
            ax.bar(x + offset, data[metric], width, label=metric.upper())
        
        ax.set_xlabel('Models', fontsize=12, fontweight='bold')
        ax.set_ylabel('Score', fontsize=12, fontweight='bold')
        ax.set_title('PAM Prediction Model Comparison', fontsize=14, fontweight='bold')
        ax.set_xticks(x + width * 2)
        ax.set_xticklabels(model_names)
        ax.legend(loc='lower right')
        ax.grid(axis='y', alpha=0.3)
        ax.set_ylim([0, 1.1])
        
        plt.tight_layout()
        filepath = os.path.join(save_path, 'model_comparison.png')
        plt.savefig(filepath, dpi=150, bbox_inches='tight')
        print(f"💾 Model comparison chart saved to: {filepath}")
        plt.close()
    
    def save_best_model(self, filepath='models/best_model.pkl'):
        """Save the best performing model"""
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        
        model_data = {
            'model': self.best_model,
            'model_name': self.best_model_name,
            'metrics': self.results[self.best_model_name]['evaluation']['metrics'],
            'feature_importance': self._get_feature_importance()
        }
        
        joblib.dump(model_data, filepath)
        print(f"\n💾 Best model ({self.best_model_name}) saved to: {filepath}")
        
        return filepath
    
    def _get_feature_importance(self):
        """Get feature importance if available"""
        if hasattr(self.best_model, 'feature_importances_'):
            return self.best_model.feature_importances_
        elif hasattr(self.best_model, 'coef_'):
            return np.abs(self.best_model.coef_[0])
        else:
            return None
    
    def generate_summary_report(self, save_path='results/training_report.txt'):
        """Generate text summary report"""
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        
        with open(save_path, 'w') as f:
            f.write("=" * 70 + "\n")
            f.write("PAM PREDICTION MODEL TRAINING REPORT\n")
            f.write("=" * 70 + "\n\n")
            
            f.write(f"Best Model: {self.best_model_name}\n\n")
            
            f.write("Model Performance Metrics:\n")
            f.write("-" * 70 + "\n")
            
            for name, result in self.results.items():
                f.write(f"\n{name}:\n")
                metrics = result['evaluation']['metrics']
                for metric, value in metrics.items():
                    f.write(f"  {metric.capitalize():<15}: {value:.4f}\n")
            
            f.write("\n" + "=" * 70 + "\n")
            f.write(f"Report generated: {pd.Timestamp.now()}\n")
        
        print(f"📄 Training report saved to: {save_path}")


def main():
    """Main training pipeline"""
    from preprocessing import ClinicalDataPreprocessor
    from feature_optimization import FeatureOptimizer
    
    print("=" * 70)
    print("🧠 PAM Prediction Model Training Pipeline")
    print("=" * 70)
    
    # Step 1: Load and preprocess data
    print("\n📊 Step 1: Data Preprocessing")
    preprocessor = ClinicalDataPreprocessor()
    X_train, X_test, y_train, y_test = preprocessor.preprocess_pipeline()
    
    # Step 2: Feature optimization
    print("\n🔬 Step 2: Feature Optimization")
    optimizer = FeatureOptimizer()
    results, best_method = optimizer.compare_all_methods(
        X_train, y_train, X_test, y_test
    )
    
    # Apply best optimization
    if best_method == 'pca':
        X_train_opt, X_test_opt = optimizer.apply_pca(X_train, X_test)
    elif best_method == 'rfe':
        X_train_opt, X_test_opt = optimizer.apply_rfe(X_train, y_train, X_test)
    elif best_method == 'chi2':
        X_train_opt, X_test_opt = optimizer.apply_chi2_selection(X_train, y_train, X_test)
    else:
        X_train_opt, X_test_opt = X_train, X_test
    
    # Step 3: Model training
    print("\n🤖 Step 3: Model Training")
    trainer = PAMModelTrainer()
    trainer.train_all_models(X_train_opt, y_train, X_test_opt, y_test)
    
    # Step 4: Visualization
    print("\n📈 Step 4: Generating Visualizations")
    trainer.plot_confusion_matrices()
    trainer.plot_model_comparison()
    
    # Step 5: Save artifacts
    print("\n💾 Step 5: Saving Model Artifacts")
    trainer.save_best_model()
    optimizer.save_optimizer(method=best_method)
    preprocessor.save_preprocessor()
    trainer.generate_summary_report()
    
    print("\n" + "=" * 70)
    print("✅ Training Pipeline Complete!")
    print("=" * 70)
    print(f"\n🎯 Best Model: {trainer.best_model_name}")
    print(f"🎯 Optimization Method: {best_method.upper()}")
    print(f"\n📁 Artifacts saved in:")
    print("   - models/best_model.pkl")
    print("   - models/feature_optimizer.pkl")
    print("   - models/preprocessor.pkl")
    print("   - results/")


if __name__ == "__main__":
    main()
