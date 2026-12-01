
import pandas as pd
from pathlib import Path
from sklearn.preprocessing import PowerTransformer

# ==================================================
# 1. LOAD RFM DATASET
# ==================================================

PROJECT_DIR = Path(__file__).resolve().parent

df = pd.read_csv(
    PROJECT_DIR / "rfm_customer_data.csv"
)

print("RFM DATASET LOADED")
print("Total customers:", len(df))


# ==================================================
# 2. APPLY YEO-JOHNSON TRANSFORMATION
# ==================================================

transformer = PowerTransformer(
    method="yeo-johnson",
    standardize=False
)

transformed_values = transformer.fit_transform(
    df[["Monetary"]]
)

df["Transformed_Monetary"] = transformed_values

print("\nYEO-JOHNSON LAMBDA:")
print(transformer.lambdas_[0])


# ==================================================
# 3. ORIGINAL MONETARY STATISTICS
# ==================================================

print("\nORIGINAL MONETARY STATISTICS")

print(df["Monetary"].describe(
    percentiles=[0.01, 0.05, 0.25, 0.50, 0.75, 0.95, 0.99]
))


# ==================================================
# 4. TRANSFORMED MONETARY STATISTICS
# ==================================================

print("\nTRANSFORMED MONETARY STATISTICS")

print(df["Transformed_Monetary"].describe(
    percentiles=[0.01, 0.05, 0.25, 0.50, 0.75, 0.95, 0.99]
))

print("\nTRANSFORMED MONETARY SKEWNESS:")
print(df["Transformed_Monetary"].skew())


# ==================================================
# 5. TOP 10 TRANSFORMED MONETARY VALUES
# ==================================================

print("\nTOP 10 TRANSFORMED MONETARY CUSTOMERS")

print(
    df.nlargest(10, "Transformed_Monetary")[
        [
            "CustomerID",
            "Monetary",
            "Transformed_Monetary"
        ]
    ].to_string(index=False)
)


# ==================================================
# 6. BOTTOM 10 TRANSFORMED MONETARY VALUES
# ==================================================

print("\nBOTTOM 10 TRANSFORMED MONETARY CUSTOMERS")

print(
    df.nsmallest(10, "Transformed_Monetary")[
        [
            "CustomerID",
            "Monetary",
            "Transformed_Monetary"
        ]
    ].to_string(index=False)
)


# ==================================================
# 7. CHECK EXTREME STANDARDIZED VALUES
# ==================================================

print("\nCUSTOMERS WITH ABSOLUTE STANDARDIZED MONETARY VALUE > 3")

standardized = (
    df["Transformed_Monetary"]
    - df["Transformed_Monetary"].mean()
) / df["Transformed_Monetary"].std()

df["Standardized_Monetary"] = standardized

extreme_customers = df[
    df["Standardized_Monetary"].abs() > 3
]

print(
    extreme_customers[
        [
            "CustomerID",
            "Monetary",
            "Transformed_Monetary",
            "Standardized_Monetary"
        ]
    ].to_string(index=False)
)

print("\nTOTAL EXTREME CUSTOMERS:", len(extreme_customers))

print("\nMONETARY OUTLIER INVESTIGATION COMPLETED")
