# Credit Card Fraud Detection

An imbalanced binary-classification project using anonymized credit-card transactions.

## Notebooks
- [Original experiment](Credit%20Card%20Fraud%20Detection.ipynb): initial Logistic Regression, Random Forest, SMOTE, and anomaly-detection experiments.
- [Improved evaluation](Fraud_Detection_Imbalanced_Evaluation.ipynb): stratified holdout, SMOTE applied only during training, class-weighted Random Forest comparison, average precision, ROC-AUC, precision-recall curves, validation threshold selection, and final holdout evaluation.

## Dataset
Download the anonymized Credit Card Fraud Detection dataset and place `creditcard.csv` beside the improved notebook.

## Run
Open the improved notebook in Jupyter or Colab and run its cells in order.

## Final test-set results
The following results were reported by one run of the improved notebook on its held-out test set:

| Metric | Legitimate | Fraud |
|---|---:|---:|
| Precision | 1.00 | 1.00 |
| Recall | 1.00 | 0.80 |
| F1-score | 1.00 | 0.89 |
| Support | 1,590 | 5 |

- Accuracy (rounded): 1.00
- Average precision: 1.00

The fraud recall means the model detected 4 of the 5 fraud cases in this test split and missed 1. These are run-specific results, not a guarantee of future performance.

## Evaluation and limitations
Accuracy alone is misleading for rare-event detection. The test split contains only five fraud examples, so the fraud-class metrics are highly sensitive to individual predictions and should not be treated as a reliable estimate of real-world performance. Review precision and recall together and choose thresholds based on investigation capacity and the cost of missed fraud. The example threshold maximizes validation F1; it is not a production policy. This project is educational and is not a deployed fraud prevention service. Results may vary when the notebook is rerun with a different dataset or split.
