

import pandas as pd
from pathlib import Path

# ==================================================
# 1. LOAD CLEANED DATASET
# ==================================================

PROJECT_DIR = Path(__file__).resolve().parent

DATA_FILE = PROJECT_DIR / "cleaned_online_retail.csv"
OUTPUT_FILE = PROJECT_DIR / "rfm_customer_data.csv"

df = pd.read_csv(DATA_FILE)

df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])
df["CustomerID"] = pd.to_numeric(
    df["CustomerID"], errors="coerce"
)
df["StockCode"] = df["StockCode"].astype(str)
df["InvoiceNo"] = df["InvoiceNo"].astype(str)
df["Revenue"] = pd.to_numeric(
    df["Revenue"], errors="coerce"
)

df["Quantity"] = pd.to_numeric(
    df["Quantity"], errors="coerce"
)

df["UnitPrice"] = pd.to_numeric(
    df["UnitPrice"], errors="coerce"
)

# Customer-level analysis requires CustomerID
df = df.dropna(
    subset=[
        "CustomerID",
        "InvoiceDate",
        "Quantity",
        "UnitPrice",
        "Revenue"
    ]
).copy()

df["CustomerID"] = df["CustomerID"].astype(int)

# Identify cancellation invoices
df["IsCancelled"] = df["InvoiceNo"].str.startswith("C")

print("DATA LOADED SUCCESSFULLY")
print("Records with CustomerID:", len(df))
print("Unique customers:", df["CustomerID"].nunique())


# ==================================================
# 2. IDENTIFY FULLY CANCELLED PURCHASE LINES
# ==================================================

positive_sales = df[
    (~df["IsCancelled"]) & (df["Quantity"] > 0)
].copy()

cancellation_sales = df[
    df["IsCancelled"] & (df["Quantity"] < 0)
].copy()

# Preserve original row IDs before sorting and merging
positive_sales["_original_row"] = positive_sales.index

match_columns = [
    "CustomerID",
    "StockCode",
    "Quantity",
    "UnitPrice"
]

# Sort transactions by date
positive_sales = positive_sales.sort_values("InvoiceDate")

cancellation_sales = cancellation_sales.sort_values(
    "InvoiceDate"
)

# Assign sequence numbers to repeated matching transactions
positive_sales["_match_order"] = (
    positive_sales.groupby(match_columns).cumcount()
)

cancellation_sales["Quantity"] = (
    cancellation_sales["Quantity"].abs()
)

cancellation_sales["_match_order"] = (
    cancellation_sales.groupby(match_columns).cumcount()
)

# Match purchase records with cancellation records
matched_records = positive_sales[
    [
        "_original_row",
        "CustomerID",
        "StockCode",
        "Quantity",
        "UnitPrice",
        "_match_order",
        "InvoiceDate"
    ]
].merge(
    cancellation_sales[
        [
            "CustomerID",
            "StockCode",
            "Quantity",
            "UnitPrice",
            "_match_order",
            "InvoiceDate"
        ]
    ],
    on=match_columns + ["_match_order"],
    how="inner",
    suffixes=("_purchase", "_cancellation")
)

# Only accept cancellations occurring after purchases
matched_records = matched_records[
    matched_records["InvoiceDate_cancellation"]
    >= matched_records["InvoiceDate_purchase"]
]

# Get actual original purchase row IDs
cancelled_original_indices = set(
    matched_records["_original_row"]
)

# Remove fully cancelled purchase lines
valid_sales = positive_sales[
    ~positive_sales["_original_row"].isin(
        cancelled_original_indices
    )
].copy()

print("\nCANCELLATION MATCHING")
print("Matched cancellation pairs:", len(matched_records))
print(
    "Fully cancelled purchase lines:",
    len(cancelled_original_indices)
)


# ==================================================
# 3. CALCULATE RECENCY
# ==================================================

# Use the day after the latest transaction as reference date
reference_date = (
    df["InvoiceDate"].max().normalize()
    + pd.Timedelta(days=1)
)

recency = (
    valid_sales.groupby("CustomerID")["InvoiceDate"]
    .max()
    .reset_index()
)

recency["Recency"] = (
    reference_date
    - recency["InvoiceDate"].dt.normalize()
).dt.days

recency = recency[
    ["CustomerID", "Recency"]
]


# ==================================================
# 4. CALCULATE FREQUENCY
# ==================================================

frequency = (
    valid_sales.groupby("CustomerID")["InvoiceNo"]
    .nunique()
    .reset_index()
)

frequency.columns = [
    "CustomerID",
    "Frequency"
]


# ==================================================
# 5. CALCULATE NET MONETARY VALUE
# ==================================================

# Purchases and returns/cancellations are included.
# Negative revenue reduces the customer's net spending.

monetary = (
    df.groupby("CustomerID")["Revenue"]
    .sum()
    .reset_index()
)

monetary.columns = [
    "CustomerID",
    "Monetary"
]


# ==================================================
# 6. COMBINE RFM METRICS
# ==================================================

rfm = recency.merge(
    frequency,
    on="CustomerID",
    how="inner"
)

rfm = rfm.merge(
    monetary,
    on="CustomerID",
    how="left"
)

rfm["Monetary"] = rfm["Monetary"].round(2)

rfm = rfm.sort_values(
    "CustomerID"
).reset_index(drop=True)


# ==================================================
# 7. DISPLAY RESULTS
# ==================================================

print("\nRFM DATASET SHAPE:")
print(rfm.shape)

print("\nFIRST 10 CUSTOMERS:")
print(rfm.head(10).to_string(index=False))

print("\nRFM STATISTICAL SUMMARY:")
print(
    rfm[["Recency", "Frequency", "Monetary"]].describe()
)

print("\nMISSING VALUES:")
print(rfm.isnull().sum())

print("\nCUSTOMERS WITH ZERO OR NEGATIVE NET MONETARY VALUE:")
print((rfm["Monetary"] <= 0).sum())

print("\nCHECKING INVESTIGATED CUSTOMERS:")

for customer_id in [12346, 16446]:

    customer_result = rfm[
        rfm["CustomerID"] == customer_id
    ]

    print("\nCustomer:", customer_id)

    if customer_result.empty:
        print("No remaining completed purchases.")
    else:
        print(customer_result.to_string(index=False))


# ==================================================
# 8. SAVE RFM DATASET
# ==================================================

rfm.to_csv(
    OUTPUT_FILE,
    index=False
)

print("\nRFM DATASET SAVED SUCCESSFULLY:")
print(OUTPUT_FILE)

print("\nRFM CUSTOMER ANALYSIS PREPARATION COMPLETED!")
