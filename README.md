# Credit Card Fraud Detection

An imbalanced binary-classification project using anonymized credit-card transactions. The objective is to identify suspicious transactions while understanding the trade-off between catching fraud and creating false alarms.

## Notebooks

- [Original notebook](Credit%20Card%20Fraud%20Detection.ipynb): initial experiments with Logistic Regression, Random Forest, SMOTE, and Isolation Forest.
- [Improved evaluation notebook](Fraud_Detection_Imbalanced_Evaluation.ipynb): leakage-aware train/test workflow, SMOTE confined to training, class-weighted Random Forest comparison, precision-recall analysis, validation-based threshold selection, and final holdout evaluation.

## Improved workflow

1. Load `creditcard.csv` and inspect class balance.
2. Split the data using stratification before any resampling.
3. Standardize time and amount features for Logistic Regression.
4. Apply SMOTE only within the training pipeline.
5. Compare Logistic Regression + SMOTE with a class-weighted Random Forest.
6. Report average precision, ROC-AUC, precision, recall, and F1.
7. Select a demonstration threshold on a validation subset and evaluate once on the untouched test set.

## Dataset

Download the anonymized Credit Card Fraud Detection dataset (commonly distributed as `creditcard.csv`) and place it beside the notebook. The dataset is not included here.

## Run

Open `Fraud_Detection_Imbalanced_Evaluation.ipynb` in Jupyter or Colab and run the installation cell followed by all remaining cells.

## Tools

Python, pandas, NumPy, Matplotlib, Seaborn, scikit-learn, imbalanced-learn.

## Notes

Accuracy alone is misleading for rare-event detection. Review precision and recall together and choose thresholds based on investigation capacity and the cost of missed fraud. The example threshold maximizes validation F1; it is not a production policy. This project is educational, not a deployed fraud detection service.
