# Credit Card Fraud Detection

An imbalanced binary-classification project using anonymized credit-card transactions.

## Notebooks
- [Original experiment](Credit%20Card%20Fraud%20Detection.ipynb): initial Logistic Regression, Random Forest, SMOTE, and anomaly-detection experiments.
- [Improved evaluation](Fraud_Detection_Imbalanced_Evaluation.ipynb): stratified holdout, SMOTE applied only during training, class-weighted Random Forest comparison, average precision, ROC-AUC, precision-recall curves, validation threshold selection, and final holdout evaluation.

## Dataset
Download the anonymized Credit Card Fraud Detection dataset and place `creditcard.csv` beside the improved notebook.

## Run
Open the improved notebook in Jupyter or Colab and run its cells in order.

## Evaluation and limitations
Accuracy alone is misleading for rare-event detection. Review precision and recall together and choose thresholds based on investigation capacity and the cost of missed fraud. The example threshold maximizes validation F1; it is not a production policy. This project is educational and is not a deployed fraud prevention service. Results are calculated at runtime.
