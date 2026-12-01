
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path


# =====================================================
# STEP 1: PROJECT PATHS
# =====================================================

PROJECT_DIR = Path(__file__).resolve().parent

DATA_FILE = PROJECT_DIR / "Online Retail.xlsx"

CHARTS_DIR = PROJECT_DIR / "charts"
CHARTS_DIR.mkdir(exist_ok=True)

CLEANED_FILE = PROJECT_DIR / "cleaned_online_retail.csv"


# =====================================================
# STEP 2: LOAD DATASET
# =====================================================

df = pd.read_excel(DATA_FILE)

print("\nFIRST 5 RECORDS:")
print(df.head())

print("\nDATASET SHAPE:")
print(df.shape)

print("\nCOLUMN NAMES:")
print(df.columns.tolist())

print("\nDATASET INFORMATION:")
df.info()

print("\nMISSING VALUES:")
print(df.isnull().sum())

print("\nDUPLICATE RECORDS:")
print(df.duplicated().sum())


# =====================================================
# STEP 3: STATISTICAL SUMMARY
# =====================================================

print("\nSTATISTICAL SUMMARY:")
print(df.describe())

print("\nQUANTITY ANALYSIS:")
print("Negative quantities:", (df["Quantity"] < 0).sum())
print("Zero quantities:", (df["Quantity"] == 0).sum())

print("\nUNIT PRICE ANALYSIS:")
print("Negative prices:", (df["UnitPrice"] < 0).sum())
print("Zero prices:", (df["UnitPrice"] == 0).sum())


# =====================================================
# STEP 4: REMOVE DUPLICATE RECORDS
# =====================================================

print("\nDUPLICATES BEFORE CLEANING:")
print(df.duplicated().sum())

df = df.drop_duplicates()

print("\nDUPLICATES AFTER CLEANING:")
print(df.duplicated().sum())

print("\nSHAPE AFTER DUPLICATE REMOVAL:")
print(df.shape)


# =====================================================
# STEP 5: HANDLE MISSING DESCRIPTIONS
# =====================================================

df["Description"] = df["Description"].fillna("Unknown Product")

print("\nMISSING VALUES AFTER HANDLING DESCRIPTIONS:")
print(df.isnull().sum())


# =====================================================
# STEP 6: INVESTIGATE QUANTITY AND PRICE VALUES
# =====================================================

print("\nNEGATIVE QUANTITIES:")
print((df["Quantity"] < 0).sum())

print("\nZERO QUANTITIES:")
print((df["Quantity"] == 0).sum())

print("\nNEGATIVE UNIT PRICES:")
print((df["UnitPrice"] < 0).sum())

print("\nZERO UNIT PRICES:")
print((df["UnitPrice"] == 0).sum())


# =====================================================
# STEP 7: REMOVE NEGATIVE UNIT PRICE RECORDS
# =====================================================

negative_price_records = df[df["UnitPrice"] < 0]

print("\nNEGATIVE UNIT PRICE RECORDS:")
print(negative_price_records)

df = df[df["UnitPrice"] >= 0].copy()


# =====================================================
# STEP 8: CALCULATE REVENUE
# =====================================================

df["Revenue"] = df["Quantity"] * df["UnitPrice"]

print("\nREVENUE SUMMARY:")
print(df["Revenue"].describe())

print("\nDATASET SHAPE AFTER CLEANING:")
print(df.shape)

print("\nFINAL MISSING VALUES:")
print(df.isnull().sum())

print("\nFINAL DUPLICATE COUNT:")
print(df.duplicated().sum())


# =====================================================
# STEP 9: IDENTIFY CANCELLED INVOICES
# =====================================================

df["IsCancelled"] = (
    df["InvoiceNo"].astype(str).str.startswith("C")
)

print("\nCANCELLATION ANALYSIS:")

print("Cancelled invoice records:",
      df["IsCancelled"].sum())

print("Normal invoice records:",
      (~df["IsCancelled"]).sum())

print("Unique cancelled invoices:",
      df.loc[df["IsCancelled"], "InvoiceNo"].nunique())


# =====================================================
# STEP 10: ANALYSE RETURNS
# =====================================================

print("\nRETURN ANALYSIS:")

print("Negative quantity records:",
      (df["Quantity"] < 0).sum())

print("Revenue from negative quantity records:",
      round(df.loc[df["Quantity"] < 0, "Revenue"].sum(), 2))

print("\nSAMPLE RETURN RECORDS:")
print(df[df["Quantity"] < 0].head(10))


# =====================================================
# STEP 11: ANALYSE CANCELLED INVOICES
# =====================================================

cancelled_df = df[df["IsCancelled"]].copy()

print("\nSAMPLE CANCELLED INVOICES:")
print(cancelled_df.head(10))

print("\nCANCELLED INVOICE REVENUE:")
print(round(cancelled_df["Revenue"].sum(), 2))


# =====================================================
# STEP 12: DATASET OVERVIEW
# =====================================================

print("\nDATASET OVERVIEW:")

print("Total records:", len(df))

print("Unique invoices:",
      df["InvoiceNo"].nunique())

print("Unique products:",
      df["StockCode"].nunique())

print("Unique countries:",
      df["Country"].nunique())

print("Unique customers:",
      df["CustomerID"].nunique())


# =====================================================
# STEP 13: SEPARATE NORMAL INVOICES
# =====================================================

sales_df = df[~df["IsCancelled"]].copy()

print("\nNORMAL INVOICE ANALYSIS:")

print("Normal invoice records:", len(sales_df))

print("Negative quantities in normal invoices:",
      (sales_df["Quantity"] < 0).sum())

print("Revenue from normal invoices:",
      round(sales_df["Revenue"].sum(), 2))


# =====================================================
# STEP 14: SEPARATE POSITIVE SALES
# =====================================================

positive_sales_df = sales_df[
    sales_df["Quantity"] > 0
].copy()

print("\nPOSITIVE SALES ANALYSIS:")

print("Positive sales records:", len(positive_sales_df))

print("Positive sales revenue:",
      round(positive_sales_df["Revenue"].sum(), 2))


# =====================================================
# STEP 15: INVESTIGATE NEGATIVE QUANTITIES
# =====================================================

negative_sales = sales_df[
    sales_df["Quantity"] < 0
].copy()

print("\nNEGATIVE QUANTITY ANALYSIS:")

print("Number of negative quantity records:",
      len(negative_sales))

print("Revenue from negative quantity records:",
      round(negative_sales["Revenue"].sum(), 2))

print("Negative quantity records with zero revenue:",
      (negative_sales["Revenue"] == 0).sum())


# =====================================================
# STEP 16: INVESTIGATE HIGH REVENUE TRANSACTIONS
# =====================================================

print("\nHIGH REVENUE TRANSACTIONS:")

high_revenue = df[df["Revenue"] >= 50000]

print(
    high_revenue[
        ["InvoiceNo", "StockCode", "Description",
         "Quantity", "UnitPrice", "Revenue", "Country"]
    ].to_string(index=False)
)


# =====================================================
# STEP 17: ANALYSE SERVICE-RELATED ENTRIES
# =====================================================

print("\nSERVICE-RELATED ENTRIES:")

service_entries = positive_sales_df[
    positive_sales_df["Description"].str.contains(
        "POSTAGE|MANUAL", case=False, na=False
    )
]

service_revenue = (
    service_entries.groupby("Description")["Revenue"]
    .sum()
    .sort_values(ascending=False)
)

print(service_revenue.round(2))


# =====================================================
# STEP 18: TOP 10 REGULAR PRODUCTS
# =====================================================

regular_products = positive_sales_df[
    ~positive_sales_df["Description"].str.contains(
        "POSTAGE|MANUAL", case=False, na=False
    )
].copy()

top_products = (
    regular_products
    .groupby(["StockCode", "Description"])["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTOP 10 REGULAR PRODUCTS BY REVENUE:")
print(top_products.round(2))


# =====================================================
# STEP 19: TOP 10 COUNTRIES
# =====================================================

top_countries = (
    positive_sales_df
    .groupby("Country")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTOP 10 COUNTRIES BY REVENUE:")
print(top_countries.round(2))


# =====================================================
# STEP 20: MONTHLY SALES ANALYSIS
# =====================================================

sales_df["Month"] = (
    sales_df["InvoiceDate"].dt.to_period("M")
)

monthly_sales = (
    sales_df.groupby("Month")["Revenue"].sum()
)

print("\nMONTHLY NET REVENUE:")
print(monthly_sales.round(2))


# =====================================================
# STEP 21: CHECK SALES DATE RANGE
# =====================================================

print("\nSALES DATE RANGE:")

print("First transaction:",
      df["InvoiceDate"].min())

print("Last transaction:",
      df["InvoiceDate"].max())


# =====================================================
# STEP 22: MONTHLY SALES TREND CHART
# =====================================================

plt.figure(figsize=(12, 6))

plt.plot(
    monthly_sales.index.astype(str),
    monthly_sales.values,
    marker="o"
)

plt.title("Monthly Net Revenue")
plt.xlabel("Month")
plt.ylabel("Revenue (£)")

plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()

plt.savefig(
    CHARTS_DIR / "monthly_sales.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close()


# =====================================================
# STEP 23: TOP PRODUCTS CHART
# =====================================================

plt.figure(figsize=(12, 6))

top_products.sort_values().plot(kind="barh")

plt.title("Top 10 Regular Products by Revenue")
plt.xlabel("Revenue (£)")
plt.ylabel("Product")

plt.tight_layout()

plt.savefig(
    CHARTS_DIR / "top_products.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close()


# =====================================================
# STEP 24: TOP COUNTRIES CHART
# =====================================================

plt.figure(figsize=(12, 6))

top_countries.sort_values().plot(kind="barh")

plt.title("Top 10 Countries by Revenue")
plt.xlabel("Revenue (£)")
plt.ylabel("Country")

plt.tight_layout()

plt.savefig(
    CHARTS_DIR / "top_countries.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close()


# =====================================================
# STEP 25: SAVE CLEANED DATASET
# =====================================================

df.to_csv(CLEANED_FILE, index=False)

print("\nCLEANED DATASET SAVED:")
print(CLEANED_FILE)


# =====================================================
# STEP 26: FINAL PROJECT SUMMARY
# =====================================================

print("\n" + "=" * 50)
print("DATA ANALYSIS COMPLETED SUCCESSFULLY")
print("=" * 50)

print("\nTotal cleaned records:", len(df))

print("Total customers with CustomerID:",
      df["CustomerID"].nunique())

print("Total unique products:",
      df["StockCode"].nunique())

print("Total countries:",
      df["Country"].nunique())

print("Total positive sales revenue:",
      round(positive_sales_df["Revenue"].sum(), 2))

print("\nCHARTS SAVED IN:")
print(CHARTS_DIR)

print("\nALL TASKS COMPLETED SUCCESSFULLY!")
