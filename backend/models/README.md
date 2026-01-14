# Models Directory

This directory will contain trained machine learning models after running the training pipeline.

## Generated Files

After running `python ml/model_training.py`, the following files will be created:

- **best_model.pkl** - The best performing ML model (SVM, Random Forest, or XGBoost)
- **preprocessor.pkl** - Data preprocessing pipeline (scaler, imputer)
- **feature_optimizer.pkl** - Feature optimization transformer (PCA, RFE, or Chi-Square)

## File Sizes (Approximate)

- best_model.pkl: ~5-10 MB
- preprocessor.pkl: ~50-100 KB
- feature_optimizer.pkl: ~2-5 MB

## Usage

These files are automatically loaded by the FastAPI backend (`app.py`) for real-time predictions.

## Note

These files are excluded from version control (.gitignore) as they are generated artifacts.
Run the training pipeline to create them.
