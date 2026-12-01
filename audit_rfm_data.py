
import pandas as pd
import numpy as np
from pathlib import Path

# --------------------------------------------------
# 1. LOAD PROJECT DATASETS
# --------------------------------------------------

project_folder = Path(__file__).parent

files = {
    "Original RFM": "rfm_customer_data.csv",
    "Positive RFM": "rfm_positive_customers.csv",
    "Zero/Negative RFM": "rfm_zero_negative_customers.csv",
    "Final Segments": "final_customer_segments.csv"
}

datasets = {}

print("=" * 60)
print("RFM DATA QUALITY AUDIT")
print("=" * 60)

for name, filename in files.items():

    file_path = project_folder / filename

    if not file_path.exists():
        raise FileNotFoundError(f"Missing file: {filename}")

    datasets[name] = pd.read_csv(file_path)

    print(f"\n{name} loaded successfully")
    print("Rows:", len(datasets[name]))
    print("Columns:", list(datasets[name].columns))

# --------------------------------------------------
# 2. CHECK MISSING VALUES
# --------------------------------------------------

print("\n\n1. MISSING VALUE CHECK")
print("-" * 60)

for name, df in datasets.items():

    missing = df.isnull().sum().sum()

    print(f"{name}: {missing} missing values")

# --------------------------------------------------
# 3. CHECK DUPLICATE CUSTOMER IDs
# --------------------------------------------------

print("\n\n2. DUPLICATE CUSTOMER ID CHECK")
print("-" * 60)

for name, df in datasets.items():

    if "CustomerID" in df.columns:

        duplicate_count = df["CustomerID"].duplicated().sum()

        print(f"{name}: {duplicate_count} duplicate CustomerIDs")

# --------------------------------------------------
# 4. CHECK RFM VALUE VALIDITY
# --------------------------------------------------

print("\n\n3. RFM VALUE VALIDITY CHECK")
print("-" * 60)

rfm_columns = ["Recency", "Frequency", "Monetary"]

for name in ["Original RFM", "Positive RFM", "Final Segments"]:

    df = datasets[name]

    print(f"\n{name}")

    for column in rfm_columns:

        if column not in df.columns:
            print(f"{column}: MISSING COLUMN")
            continue

        print(
            f"{column} - "
            f"Minimum: {df[column].min()}, "
            f"Maximum: {df[column].max()}"
        )

    if all(column in df.columns for column in rfm_columns):

        print("Non-positive Frequency:", (df["Frequency"] <= 0).sum())
        print("Non-positive Monetary:", (df["Monetary"] <= 0).sum())
        print("Negative Recency:", (df["Recency"] < 0).sum())

# --------------------------------------------------
# 5. CHECK CUSTOMER ID CONSISTENCY
# --------------------------------------------------

print("\n\n4. CUSTOMER ID CONSISTENCY CHECK")
print("-" * 60)

original_ids = set(datasets["Original RFM"]["CustomerID"])
positive_ids = set(datasets["Positive RFM"]["CustomerID"])
excluded_ids = set(datasets["Zero/Negative RFM"]["CustomerID"])
final_ids = set(datasets["Final Segments"]["CustomerID"])

print("Original RFM customers:", len(original_ids))
print("Positive RFM customers:", len(positive_ids))
print("Zero/Negative customers:", len(excluded_ids))
print("Final segmented customers:", len(final_ids))

print("\nPositive customers missing from final segments:",
      len(positive_ids - final_ids))

print("Unexpected customers in final segments:",
      len(final_ids - positive_ids))

print("Positive and excluded ID overlap:",
      len(positive_ids & excluded_ids))

print("Original IDs not classified as positive or excluded:",
      len(original_ids - (positive_ids | excluded_ids)))

print("Original IDs accounted for by positive and excluded:",
      len(original_ids & (positive_ids | excluded_ids)))

# --------------------------------------------------
# 6. CHECK SEGMENT LABELS
# --------------------------------------------------

print("\n\n5. CUSTOMER SEGMENT CHECK")
print("-" * 60)

if "Cluster" in datasets["Final Segments"].columns:

    print("Cluster counts:")
    print(datasets["Final Segments"]["Cluster"].value_counts().sort_index())

if "Segment" in datasets["Final Segments"].columns:

    print("\nSegment names:")
    print(datasets["Final Segments"]["Segment"].value_counts())

# --------------------------------------------------
# 7. CHECK FINAL REVENUE TOTAL
# --------------------------------------------------

print("\n\n6. REVENUE CONSISTENCY CHECK")
print("-" * 60)

positive_revenue = datasets["Positive RFM"]["Monetary"].sum()
final_revenue = datasets["Final Segments"]["Monetary"].sum()

print(f"Positive RFM total revenue: {positive_revenue:.2f}")
print(f"Final segmented total revenue: {final_revenue:.2f}")
print(f"Revenue difference: {positive_revenue - final_revenue:.2f}")

# --------------------------------------------------
# 8. SAVE AUDIT SUMMARY
# --------------------------------------------------

audit_results = {
    "Dataset": [],
    "Rows": [],
    "Missing_Values": [],
    "Duplicate_CustomerIDs": []
}

for name, df in datasets.items():

    audit_results["Dataset"].append(name)
    audit_results["Rows"].append(len(df))
    audit_results["Missing_Values"].append(df.isnull().sum().sum())

    if "CustomerID" in df.columns:
        duplicates = df["CustomerID"].duplicated().sum()
    else:
        duplicates = "CustomerID column missing"

    audit_results["Duplicate_CustomerIDs"].append(duplicates)

audit_df = pd.DataFrame(audit_results)

output_file = project_folder / "rfm_data_quality_audit.csv"
audit_df.to_csv(output_file, index=False)

print("\n\nAUDIT COMPLETED SUCCESSFULLY")
print("Audit report saved to:", output_file)
print("=" * 60)
