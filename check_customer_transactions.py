
import pandas as pd
from pathlib import Path

# Load cleaned dataset
PROJECT_DIR = Path(__file__).resolve().parent
df = pd.read_csv(PROJECT_DIR / "cleaned_online_retail.csv")

# Ensure consistent data types
df["InvoiceNo"] = df["InvoiceNo"].astype(str)
df["CustomerID"] = pd.to_numeric(df["CustomerID"], errors="coerce")

# Customers and products to investigate
investigations = [
    {"customer": 12346, "stock_code": "23166"},
    {"customer": 16446, "stock_code": "23843"}
]

for item in investigations:

    customer_id = item["customer"]
    stock_code = item["stock_code"]

    print("\n" + "=" * 70)
    print("CUSTOMER ID:", customer_id)
    print("=" * 70)

    # All available transactions for this customer
    customer_data = df[df["CustomerID"] == customer_id].copy()

    print("\nCUSTOMER TRANSACTION HISTORY:")
    print(
        customer_data[
            ["InvoiceNo", "StockCode", "Description",
             "Quantity", "UnitPrice", "Revenue",
             "InvoiceDate"]
        ].sort_values("InvoiceDate").to_string(index=False)
    )

    print("\nCUSTOMER SUMMARY:")
    print("Total records:", len(customer_data))
    print("Unique invoices:", customer_data["InvoiceNo"].nunique())
    print("Total revenue:", round(customer_data["Revenue"].sum(), 2))

    # Check all records for the same product
    product_data = df[df["StockCode"].astype(str) == stock_code]

    print("\nALL RECORDS FOR PRODUCT:", stock_code)
    print(
        product_data[
            ["InvoiceNo", "CustomerID", "Description",
             "Quantity", "UnitPrice", "Revenue"]
        ].to_string(index=False)
    )
