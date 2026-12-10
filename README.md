Customer Churn Prediction

Project Overview

This machine learning project predicts whether a telecom customer is likely to discontinue their service.

Dataset

IBM Telco Customer Churn Dataset

- Total records: 7,043
- Original columns: 21
- Target variable: Churn
- Training data: 80%
- Testing data: 20%

Task 1 – Data and EDA

- Data loading and inspection
- Missing value analysis
- Duplicate detection
- Class balance analysis
- Train-test split
- Five EDA visualizations
- Metric selection

Task 2 – Features and Baseline Models

- Five engineered features
- ColumnTransformer
- Preprocessing Pipeline
- Logistic Regression
- Random Forest Classifier
- Five-fold cross-validation
- ROC-AUC and F1-score evaluation

Bonus Challenge

Dummy Classifier baseline comparison.

Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Jupyter Notebook
- Git

Results

Model evaluation results are available in "results/baseline_results.csv".

Conclusion

The project establishes baseline machine learning models for customer churn prediction while preventing data leakage through preprocessing pipelines and cross-validation.

The held-out test dataset is reserved for final evaluation.
