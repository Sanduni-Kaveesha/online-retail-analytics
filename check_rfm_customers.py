
import pandas as pd
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent

df = pd.read_csv(
    PROJECT_DIR / "rfm_customer_data.csv"
)

# Display customers with zero or negative Monetary values
problem_customers = df[df["Monetary"] <= 0]

print("CUSTOMERS WITH ZERO OR NEGATIVE MONETARY VALUES")

print(problem_customers.to_string(index=False))

print("\nTOTAL:", len(problem_customers))

# Check customers with very high Monetary values
print("\nTOP 10 CUSTOMERS BY MONETARY VALUE")

print(
    df.nlargest(10, "Monetary")[
        ["CustomerID", "Recency", "Frequency", "Monetary"]
    ].to_string(index=False)
)

# Check RFM dataset size
print("\nRFM DATASET INFORMATION")

print("Total customers:", len(df))
print("Missing values:", df.isnull().sum().sum())
