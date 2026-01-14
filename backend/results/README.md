# Results Directory

This directory will contain training results and visualizations.

## Generated Files

After running `python ml/model_training.py`, the following files will be created:

### Visualizations

- **confusion_matrices.png** - Confusion matrices for all models (SVM, RF, XGBoost)
- **model_comparison.png** - Bar chart comparing model performance

### Reports

- **training_report.txt** - Text summary of model performance and metrics

## Example Output

### Confusion Matrices

Shows true positives, true negatives, false positives, and false negatives for each model.

### Model Comparison Chart

Compares models across 5 metrics:

- Accuracy
- Precision
- Recall
- F1-Score
- ROC-AUC

### Training Report

Contains detailed metrics for each model including:

- Accuracy, Precision, Recall, F1-Score
- ROC-AUC score
- Best model selection
- Timestamp

## Viewing Results

These files are automatically generated during training. View them to:

- Understand model performance
- Compare different algorithms
- Identify best model
- Include in research paper/presentation

## Note

These files are excluded from version control (.gitignore) as they are generated artifacts.
