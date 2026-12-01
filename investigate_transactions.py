
import pandas as pd
from pathlib import Path

# Load the cleaned dataset
PROJECT_DIR = Path(__file__).resolve().parent
DATA_FILE = PROJECT_DIR / "cleaned_online_retail.csv"

df = pd.read_csv(DATA_FILE)

# Convert InvoiceDate back to datetime
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

# Investigate the two unusually large transactions
target_invoices = ["541431", "581483"]

print("\nUNUSUALLY LARGE TRANSACTION INVESTIGATION")

for invoice in target_invoices:

    invoice_data = df[
        df["InvoiceNo"].astype(str) == invoice
    ].copy()

    print("\n" + "=" * 60)
    print("INVOICE:", invoice)
    print("=" * 60)

    print("\nTRANSACTION DETAILS:")

    print(
        invoice_data[
            ["InvoiceNo", "StockCode", "Description",
             "Quantity", "UnitPrice", "Revenue",
             "InvoiceDate", "CustomerID", "Country"]
        ].to_string(index=False)
    )

    print("\nINVOICE SUMMARY:")
    print("Number of records:", len(invoice_data))
    print("Total quantity:", invoice_data["Quantity"].sum())
    print("Total revenue: £", round(invoice_data["Revenue"].sum(), 2))
    print("Invoice date:", invoice_data["InvoiceDate"].min())
    print("Customer ID:", invoice_data["CustomerID"].iloc[0])
    print("Country:", invoice_data["Country"].iloc[0])
