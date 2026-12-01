
import pandas as pd
from pathlib import Path

from sklearn.preprocessing import (
    StandardScaler,
    RobustScaler,
    PowerTransformer
)

# Project directory
PROJECT_DIR = Path(__file__).resolve().parent

# Load positive RFM dataset
df = pd.read_csv(PROJECT_DIR / "rfm_positive_customers.csv")

features = ["Recency", "Frequency", "Monetary"]

X = df[features].copy()

print("ORIGINAL DATASET")
print("Shape:", X.shape)

print("\nORIGINAL SKEWNESS")
print(X.skew())

# --------------------------------------------------
# METHOD 1: LOG1P + STANDARD SCALER
# --------------------------------------------------

X_log = X.copy()
X_log[features] = X_log[features].apply(
    lambda column: __import__("numpy").log1p(column)
)

method1 = pd.DataFrame(
    StandardScaler().fit_transform(X_log),
    columns=features
)

# --------------------------------------------------
# METHOD 2: YEO-JOHNSON + STANDARD SCALER
# --------------------------------------------------

power_transformer = PowerTransformer(
    method="yeo-johnson",
    standardize=False
)

X_power = power_transformer.fit_transform(X)

method2 = pd.DataFrame(
    StandardScaler().fit_transform(X_power),
    columns=features
)

# --------------------------------------------------
# METHOD 3: LOG1P + ROBUST SCALER
# --------------------------------------------------

method3 = pd.DataFrame(
    RobustScaler().fit_transform(X_log),
    columns=features
)

# --------------------------------------------------
# COMPARE SKEWNESS
# --------------------------------------------------

comparison = pd.DataFrame({
    "Original": X.skew(),
    "Log1p_StandardScaler": method1.skew(),
    "YeoJohnson_StandardScaler": method2.skew(),
    "Log1p_RobustScaler": method3.skew()
})

print("\nSKEWNESS COMPARISON")
print(comparison.round(4))

# --------------------------------------------------
# COMPARE EXTREME STANDARDIZED VALUES
# --------------------------------------------------

print("\nNUMBER OF VALUES WITH ABSOLUTE VALUE > 3")

for name, dataset in {
    "Log1p + StandardScaler": method1,
    "Yeo-Johnson + StandardScaler": method2,
    "Log1p + RobustScaler": method3
}.items():

    count = (dataset[features].abs() > 3).sum()

    print(f"\n{name}")
    print(count)

# --------------------------------------------------
# SAVE RESULTS
# --------------------------------------------------

method1.insert(0, "CustomerID", df["CustomerID"])
method2.insert(0, "CustomerID", df["CustomerID"])
method3.insert(0, "CustomerID", df["CustomerID"])

method1.to_csv(
    PROJECT_DIR / "rfm_log_standard.csv",
    index=False
)

method2.to_csv(
    PROJECT_DIR / "rfm_yeojohnson_standard.csv",
    index=False
)

method3.to_csv(
    PROJECT_DIR / "rfm_log_robust.csv",
    index=False
)

print("\nALL THREE PREPROCESSING DATASETS SAVED SUCCESSFULLY.")
