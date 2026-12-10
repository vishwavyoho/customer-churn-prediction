Customer Churn Prediction

Project Overview

This machine learning project predicts customer churn in the telecommunications industry using the IBM Telco Customer Churn dataset. The objective is to identify customers who are likely to discontinue their services and support proactive customer retention strategies.

Business Objective

Identify at least 75% of actual churn customers while reducing unnecessary customer retention interventions.

Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- XGBoost
- Joblib
- Jupyter Notebook
- Git and GitHub

Dataset

- Dataset: IBM Telco Customer Churn
- Total records: 7,043
- Original columns: 21
- Training data: 80%
- Testing data: 20%
- Target variable: Churn

Project Workflow

Part 1 – Data Analysis and Model Development

- Exploratory data analysis
- Missing value handling
- Data preprocessing
- Feature engineering
- Logistic Regression
- Random Forest
- Five-fold stratified cross-validation
- Baseline model comparison

Part 2 – Model Optimization and Final Predictions

- XGBoost classification
- Class imbalance handling
- Hyperparameter tuning using RandomizedSearchCV
- Model comparison using ROC-AUC and F1-score
- Business threshold selection
- Feature importance analysis
- Final test evaluation
- Model serialization using Joblib
- Customer churn prediction script

Feature Engineering

Five additional features were created:

- TenureGroup
- SpendPerMonth
- ServiceCount
- IsNewCustomer
- HasLongContract

Model Performance

XGBoost was selected as the final model.

Metric| Score
ROC-AUC| 0.8463
F1-score| 0.6368
Precision| 54.83%
Recall| 75.94%
Accuracy| 77.00%
Classification Threshold| 0.5493

The model successfully achieved the business target of identifying at least 75% of actual churn customers.

Top Five Important Features

Feature| Importance
HasLongContract| 0.3924
InternetService_Fiber optic| 0.0809
OnlineSecurity_No| 0.0444
Contract_Two year| 0.0443
TechSupport_No| 0.0332

Contract duration was the most influential predictive feature.

Visualizations

ROC Curve

"ROC Curve" (results/roc_curve.png)

Feature Importance

"Feature Importance" (results/feature_importance.png)

Threshold Selection

"Threshold Selection" (results/threshold_selection.png)

Confusion Matrix

"Confusion Matrix" (results/confusion_matrix.png)

Project Structure

customer-churn-prediction/
├── data/
│   ├── telco_churn.csv
│   └── new_customers.csv
├── models/
│   └── best_model.joblib
├── notebooks/
│   └── churn_prediction.ipynb
├── results/
│   ├── baseline_results.csv
│   ├── model_comparison.csv
│   ├── roc_curve.png
│   ├── threshold_comparison.csv
│   ├── threshold_selection.png
│   ├── feature_importance.csv
│   ├── feature_importance.png
│   ├── final_test_results.csv
│   ├── confusion_matrix.png
│   └── predictions.csv
├── feature_engineering.py
├── predict_new.py
├── REPORT.md
├── README.md
├── requirements.txt
└── .gitignore

Installation and Execution

Create a virtual environment:

python -m venv venv

Activate the virtual environment on Windows PowerShell:

.\venv\Scripts\Activate.ps1

Install the required dependencies:

pip install -r requirements.txt

Open and execute the Jupyter Notebook:

notebooks/churn_prediction.ipynb

Run the customer prediction script from the project root:

python predict_new.py

The generated predictions will be available in:

results/predictions.csv

Prediction Output

The prediction system generates:

- Customer ID
- Churn probability
- Churn prediction (Yes or No)

The included sample customer records are intended for demonstration purposes.

Limitations

- The model relies on historical customer data.
- Customer behaviour may change over time.
- Predicted probabilities may require calibration.
- Feature importance does not establish causation.
- Detailed business intervention costs were unavailable.

Business Recommendations

- Investigate long-term contract incentives.
- Improve technical support services.
- Evaluate fiber-optic service quality.
- Offer suitable online security packages.
- Prioritize high-risk customers for retention campaigns.

Final Report

The complete project report is available in "REPORT.md" (REPORT.md).

Conclusion

The XGBoost model achieved a ROC-AUC of 0.8463 and a recall of 75.94%, successfully meeting the defined business objective. The trained model and prediction pipeline can support data-driven customer retention strategies.

Author

Vishwa V

B.Tech – Computer Science and Engineering

