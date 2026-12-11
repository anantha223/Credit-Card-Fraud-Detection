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

The following results are from the improved notebook's final Logistic Regression + SMOTE pipeline, evaluated on the untouched stratified holdout set after selecting the classification threshold on validation data:

| Metric | Legitimate | Fraud |
|---|---:|---:|
| Precision | 1.00 | 0.79 |
| Recall | 1.00 | 0.82 |
| F1-score | 1.00 | 0.80 |
| Support | 56,864 | 98 |

- Accuracy (rounded): 1.00
- Average precision: 0.7249

The holdout set contains 98 fraud cases. The model's fraud-class recall of 0.82 indicates that it detected approximately 82% of those fraud cases at the selected threshold. Accuracy is rounded and should not be interpreted alone because the dataset is highly imbalanced. These are run-specific results, not a guarantee of future performance.

## Evaluation and limitations
Accuracy alone is misleading for rare-event detection. The test split contains only five fraud examples, so the fraud-class metrics are highly sensitive to individual predictions and should not be treated as a reliable estimate of real-world performance. Review precision and recall together and choose thresholds based on investigation capacity and the cost of missed fraud. The example threshold maximizes validation F1; it is not a production policy. This project is educational and is not a deployed fraud prevention service. Results may vary when the notebook is rerun with a different dataset or split.
