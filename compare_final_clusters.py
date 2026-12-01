
import pandas as pd
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent

# Load cluster assignments
k2 = pd.read_csv(
    PROJECT_DIR / "kmeans_customer_segments_k2.csv"
)

k4 = pd.read_csv(
    PROJECT_DIR / "kmeans_customer_segments_k4.csv"
)

def analyze_clusters(df, k):

    print("\n" + "=" * 65)
    print(f"BUSINESS ANALYSIS: K = {k}")
    print("=" * 65)

    total_revenue = df["Monetary"].sum()

    profile = df.groupby("Cluster").agg(
        Customer_Count=("CustomerID", "count"),
        Average_Recency=("Recency", "mean"),
        Median_Recency=("Recency", "median"),
        Average_Frequency=("Frequency", "mean"),
        Median_Frequency=("Frequency", "median"),
        Average_Monetary=("Monetary", "mean"),
        Median_Monetary=("Monetary", "median"),
        Total_Revenue=("Monetary", "sum")
    )

    profile["Customer_Percentage"] = (
        profile["Customer_Count"] / len(df) * 100
    )

    profile["Revenue_Percentage"] = (
        profile["Total_Revenue"] / total_revenue * 100
    )

    print("\nCLUSTER BUSINESS PROFILES")
    print(profile.round(2).to_string())

    print("\nTOTAL CUSTOMERS:", len(df))
    print("TOTAL REVENUE: £", round(total_revenue, 2))

    return profile


profile_k2 = analyze_clusters(k2, 2)
profile_k4 = analyze_clusters(k4, 4)

# Save comparison
profile_k2.to_csv(
    PROJECT_DIR / "business_profile_k2.csv"
)

profile_k4.to_csv(
    PROJECT_DIR / "business_profile_k4.csv"
)

print("\nBUSINESS COMPARISON COMPLETED")
print("Saved business_profile_k2.csv")
print("Saved business_profile_k4.csv")
