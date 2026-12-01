
import pandas as pd
import matplotlib.pyplot as plt

from pathlib import Path
from sklearn.preprocessing import PowerTransformer, StandardScaler

# ==================================================
# 1. LOAD RFM DATASET
# ==================================================

PROJECT_DIR = Path(__file__).resolve().parent

INPUT_FILE = PROJECT_DIR / "rfm_customer_data.csv"
OUTPUT_FILE = PROJECT_DIR / "rfm_scaled_data.csv"

CHART_DIR = PROJECT_DIR / "rfm_preprocessing_charts"
CHART_DIR.mkdir(exist_ok=True)

df = pd.read_csv(INPUT_FILE)

print("RFM DATASET LOADED SUCCESSFULLY")
print("Original dataset shape:", df.shape)


# ==================================================
# 2. SELECT RFM FEATURES
# ==================================================

rfm_features = [
    "Recency",
    "Frequency",
    "Monetary"
]

X = df[rfm_features].copy()

print("\nCHECKING MISSING VALUES:")
print(X.isnull().sum())

print("\nSKEWNESS BEFORE TRANSFORMATION:")
print(X.skew())


# ==================================================
# 3. APPLY YEO-JOHNSON TRANSFORMATION
# ==================================================

power_transformer = PowerTransformer(
    method="yeo-johnson",
    standardize=False
)

X_transformed = power_transformer.fit_transform(X)

transformed_df = pd.DataFrame(
    X_transformed,
    columns=rfm_features
)

print("\nYEO-JOHNSON TRANSFORMATION COMPLETED")

print("\nSKEWNESS AFTER TRANSFORMATION:")
print(transformed_df.skew())


# ==================================================
# 4. APPLY STANDARD SCALING
# ==================================================

scaler = StandardScaler()

X_scaled = scaler.fit_transform(X_transformed)

scaled_df = pd.DataFrame(
    X_scaled,
    columns=rfm_features
)

print("\nSTANDARD SCALING COMPLETED")

print("\nSCALED DATASET STATISTICS:")
print(scaled_df.describe())


# ==================================================
# 5. COMBINE CUSTOMER ID WITH SCALED FEATURES
# ==================================================

final_df = pd.concat(
    [
        df[["CustomerID"]].reset_index(drop=True),
        scaled_df.reset_index(drop=True)
    ],
    axis=1
)

print("\nFINAL PREPROCESSED DATASET SHAPE:")
print(final_df.shape)

print("\nFIRST 10 PREPROCESSED CUSTOMERS:")
print(final_df.head(10).to_string(index=False))


# ==================================================
# 6. VISUALIZE TRANSFORMED DISTRIBUTIONS
# ==================================================

for feature in rfm_features:

    plt.figure(figsize=(9, 5))

    plt.hist(
        transformed_df[feature],
        bins=50,
        edgecolor="black"
    )

    plt.title(f"{feature} Distribution After Yeo-Johnson")
    plt.xlabel(feature)
    plt.ylabel("Number of Customers")

    plt.tight_layout()

    plt.savefig(
        CHART_DIR / f"{feature.lower()}_transformed.png",
        dpi=300
    )

    plt.close()


# ==================================================
# 7. SAVE PREPROCESSED DATASET
# ==================================================

final_df.to_csv(
    OUTPUT_FILE,
    index=False
)

print("\nPREPROCESSED DATASET SAVED SUCCESSFULLY:")
print(OUTPUT_FILE)

print("\nTRANSFORMATION AND SCALING COMPLETED!")
