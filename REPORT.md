Customer Churn Prediction – Final Report

Prepared by: Vishwa V
Project: Week 2 – Machine Learning Assessment

1. Problem Statement

Customer churn is a major challenge in the telecommunications industry. This project aims to predict customers who are likely to discontinue their services, enabling companies to implement proactive customer retention strategies.

2. Dataset

The IBM Telco Customer Churn dataset contains 7,043 customer records and 21 columns, including demographic information, service subscriptions, contract details, monthly charges and churn status. The dataset was divided into 80% training data and 20% testing data.

3. Methodology

- Performed exploratory data analysis and data preprocessing.
- Created five additional features through feature engineering.
- Trained Logistic Regression, Random Forest and XGBoost models.
- Applied five-fold stratified cross-validation.
- Optimized hyperparameters using RandomizedSearchCV.
- Selected XGBoost and adjusted the classification threshold to 0.5493.
- Saved the trained model using Joblib and developed a customer prediction script.

4. Results

Evaluation Metric| Result
Best Model| XGBoost
ROC-AUC| 0.8463
F1-score| 0.6368
Precision| 54.83%
Recall| 75.94%
Accuracy| 77.00%

The model achieved the business objective of identifying at least 75% of actual churn customers. Contract duration was identified as the most influential predictive feature.

5. Limitations

The model relies on historical customer data, and customer behaviour may change over time. Class imbalance, probability calibration and the absence of detailed business cost information may affect real-world performance.

6. Business Recommendations

The company should investigate long-term contract incentives, improve technical support, evaluate fiber-optic service quality and offer suitable online security packages. Customers with high predicted churn risk can be prioritized for retention campaigns.

7. Conclusion

The XGBoost model successfully achieved the defined business objective with a recall of 75.94% and a ROC-AUC of 0.8463. The developed prediction system can support data-driven customer retention decisions.
