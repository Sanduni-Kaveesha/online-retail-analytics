
import pandas as pd
from pathlib import Path
from sklearn.cluster import KMeans

PROJECT_DIR = Path(__file__).resolve().parent

# Load original RFM dataset
original = pd.read_csv(
    PROJECT_DIR / "rfm_positive_customers.csv"
)

# Load selected preprocessed dataset
scaled = pd.read_csv(
    PROJECT_DIR / "rfm_yeojohnson_standard.csv"
)

# Check customer alignment
if not original["CustomerID"].equals(scaled["CustomerID"]):
    raise ValueError("Customer IDs do not match!")

features = ["Recency", "Frequency", "Monetary"]

X = scaled[features]

# Train final K-Means model
final_model = KMeans(
    n_clusters=4,
    random_state=42,
    n_init=10
)

cluster_labels = final_model.fit_predict(X)

# Add cluster assignments to original RFM data
final_data = original.copy()
final_data["Cluster"] = cluster_labels

# Assign meaningful business names
cluster_names = {
    0: "At-Risk Low-Value Customers",
    1: "Regular Moderate-Value Customers",
    2: "High-Value Active Customers",
    3: "Recent Occasional Customers"
}

final_data["Segment"] = final_data["Cluster"].map(
    cluster_names
)

# Save final customer segmentation
final_data.to_csv(
    PROJECT_DIR / "final_customer_segments.csv",
    index=False
)

# Create final segment summary
summary = final_data.groupby(
    ["Cluster", "Segment"]
).agg(
    Customer_Count=("CustomerID", "count"),
    Average_Recency=("Recency", "mean"),
    Average_Frequency=("Frequency", "mean"),
    Average_Monetary=("Monetary", "mean"),
    Total_Revenue=("Monetary", "sum")
).reset_index()

summary["Customer_Percentage"] = (
    summary["Customer_Count"] /
    len(final_data) * 100
)

summary["Revenue_Percentage"] = (
    summary["Total_Revenue"] /
    final_data["Monetary"].sum() * 100
)

summary = summary.round(2)

summary.to_csv(
    PROJECT_DIR / "final_segment_summary.csv",
    index=False
)

print("=" * 65)
print("FINAL K-MEANS MODEL COMPLETED")
print("=" * 65)

print("\nSelected number of clusters: 4")
print("Preprocessing: Yeo-Johnson + StandardScaler")
print("Algorithm: K-Means")
print("Random state: 42")

print("\nFINAL CUSTOMER SEGMENT SUMMARY")
print(summary.to_string(index=False))

print("\nTotal customers:", len(final_data))

print("\nSaved files:")
print("1. final_customer_segments.csv")
print("2. final_segment_summary.csv")
