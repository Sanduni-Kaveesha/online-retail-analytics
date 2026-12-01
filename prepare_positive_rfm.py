import pandas as pd
from pathlib import Path

# Project directory
PROJECT_DIR = Path(__file__).resolve().parent

# Load original RFM dataset
INPUT_FILE = PROJECT_DIR / "rfm_customer_data.csv"

rfm = pd.read_csv(INPUT_FILE)

print("ORIGINAL RFM DATASET")
print("Shape:", rfm.shape)

# Separate customers with zero or negative Monetary values
excluded_customers = rfm[rfm["Monetary"] <= 0].copy()

# Keep customers with positive Monetary values
positive_rfm = rfm[rfm["Monetary"] > 0].copy()

# Save both datasets
positive_rfm.to_csv(
    PROJECT_DIR / "rfm_positive_customers.csv",
    index=False
)

excluded_customers.to_csv(
    PROJECT_DIR / "rfm_zero_negative_customers.csv",
    index=False
)

print("\nDATASET PREPARATION COMPLETED")

print("\nPositive Monetary customers:")
print(len(positive_rfm))

print("\nZero/Negative Monetary customers:")
print(len(excluded_customers))

print("\nPositive RFM dataset shape:")
print(positive_rfm.shape)

print("\nMissing values:")
print(positive_rfm.isnull().sum())

print("\nPositive Monetary statistics:")
print(positive_rfm["Monetary"].describe())

print("\nFiles saved successfully.")