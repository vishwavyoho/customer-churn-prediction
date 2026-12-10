import pandas as pd
import numpy as np


def create_features(data):

    data = data.copy()

    data["TotalCharges"] = pd.to_numeric(
        data["TotalCharges"],
        errors="coerce"
    )

    data["TenureGroup"] = pd.cut(
        data["tenure"],
        bins=[-1, 12, 24, 48, np.inf],
        labels=[
            "New",
            "Regular",
            "Experienced",
            "Loyal"
        ]
    )

    data["SpendPerMonth"] = (
        data["TotalCharges"] /
        data["tenure"].replace(0, np.nan)
    )

    services = [
        "PhoneService",
        "MultipleLines",
        "OnlineSecurity",
        "OnlineBackup",
        "DeviceProtection",
        "TechSupport",
        "StreamingTV",
        "StreamingMovies"
    ]

    data["ServiceCount"] = (
        data[services] == "Yes"
    ).sum(axis=1)

    data["IsNewCustomer"] = (
        data["tenure"] <= 12
    ).astype(int)

    data["HasLongContract"] = (
        data["Contract"] != "Month-to-month"
    ).astype(int)

    return data
