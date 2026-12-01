
import pandas as pd
from pathlib import Path

# ==================================================
# 1. LOAD ORIGINAL CLEANED DATASET
# ==================================================

PROJECT_DIR = Path(__file__).resolve().parent

DATA_FILE = PROJECT_DIR / "cleaned_online_retail.csv"
RFM_FILE = PROJECT_DIR / "rfm_customer_data.csv"

df = pd.read_csv(DATA_FILE)
rfm = pd.read_csv(RFM_FILE)

df["CustomerID"] = pd.to_numeric(
    df["CustomerID"], errors="coerce"
)

df["Revenue"] = pd.to_numeric(
    df["Revenue"], errors="coerce"
)

df["InvoiceNo"] = df["InvoiceNo"].astype(str)

# ==================================================
# 2. IDENTIFY ZERO OR NEGATIVE MONETARY CUSTOMERS
# ==================================================

problem_customers = rfm[
    rfm["Monetary"] <= 0
]["CustomerID"].tolist()

print("CUSTOMERS TO INVESTIGATE:")
print(problem_customers)

# ==================================================
# 3. INVESTIGATE THEIR TRANSACTIONS
# ==================================================

results = []

for customer_id in problem_customers:

    customer_data = df[
        df["CustomerID"] == customer_id
    ].copy()

    positive_revenue = customer_data.loc[
        customer_data["Revenue"] > 0,
        "Revenue"
    ].sum()

    negative_revenue = customer_data.loc[
        customer_data["Revenue"] < 0,
        "Revenue"
    ].sum()

    total_revenue = customer_data["Revenue"].sum()

    purchase_invoices = customer_data[
        ~customer_data["InvoiceNo"].str.startswith("C")
    ]["InvoiceNo"].nunique()

    cancellation_invoices = customer_data[
        customer_data["InvoiceNo"].str.startswith("C")
    ]["InvoiceNo"].nunique()

    results.append({
        "CustomerID": customer_id,
        "Positive_Revenue": round(positive_revenue, 2),
        "Negative_Revenue": round(negative_revenue, 2),
        "Net_Revenue": round(total_revenue, 2),
        "Purchase_Invoices": purchase_invoices,
        "Cancellation_Invoices": cancellation_invoices,
        "Transaction_Rows": len(customer_data)
    })

# ==================================================
# 4. DISPLAY INVESTIGATION RESULTS
# ==================================================

result_df = pd.DataFrame(results)

print("\nNEGATIVE / ZERO MONETARY CUSTOMER ANALYSIS")

print(
    result_df.to_string(index=False)
)

print("\nINVESTIGATION COMPLETED")
