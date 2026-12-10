import pandas as pd
import joblib

from pathlib import Path
from feature_engineering import create_features


BASE_DIR = Path(__file__).resolve().parent


# Load trained model

artifact = joblib.load(
    BASE_DIR / "models/best_model.joblib"
)

model = artifact["model"]
threshold = artifact["threshold"]
feature_columns = artifact["feature_columns"]


# Load new customer data

customers = pd.read_csv(
    BASE_DIR / "data/new_customers.csv"
)


# Apply feature engineering

features = create_features(customers)

X_new = features[feature_columns]


# Generate predictions

probabilities = model.predict_proba(X_new)[:, 1]

predictions = (
    probabilities >= threshold
).astype(int)


# Create results table

results = pd.DataFrame({
    "customerID": customers["customerID"],
    "Churn_Probability": probabilities.round(4),
    "Churn_Prediction": predictions
})

results["Churn_Prediction"] = (
    results["Churn_Prediction"].map({
        1: "Yes",
        0: "No"
    })
)


# Save predictions

output_dir = BASE_DIR / "results"

output_dir.mkdir(exist_ok=True)

results.to_csv(
    output_dir / "predictions.csv",
    index=False
)


# Display results

print("Model:", artifact["model_name"])

print("Threshold:", round(threshold, 4))

print("\nCustomer Predictions:")

print(results.to_string(index=False))

print("\nPredictions saved successfully!")
