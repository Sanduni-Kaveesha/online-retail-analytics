
import pandas as pd
from pathlib import Path
from sklearn.cluster import KMeans

# Project directory
PROJECT_DIR = Path(__file__).resolve().parent

# Load original RFM data and selected preprocessed data
original = pd.read_csv(
    PROJECT_DIR / "rfm_positive_customers.csv"
)

scaled = pd.read_csv(
    PROJECT_DIR / "rfm_yeojohnson_standard.csv"
)

# Ensure both datasets have matching customers
if not original["CustomerID"].equals(scaled["CustomerID"]):
    raise ValueError("Customer IDs do not match!")

features = ["Recency", "Frequency", "Monetary"]

X = scaled[features]

all_summaries = []

print("=" * 70)
print("CUSTOMER SEGMENT ANALYSIS")
print("Method: Yeo-Johnson + StandardScaler")
print("=" * 70)

# Test K values from 2 to 8
for k in range(2, 9):

    print("\n" + "=" * 70)
    print(f"NUMBER OF CLUSTERS: K = {k}")
    print("=" * 70)

    # Train K-Means
    kmeans = KMeans(
        n_clusters=k,
        random_state=42,
        n_init=10
    )

    labels = kmeans.fit_predict(X)

    # Attach cluster labels to original RFM data
    clustered = original.copy()
    clustered["Cluster"] = labels

    # Cluster sizes
    sizes = clustered["Cluster"].value_counts().sort_index()

    print("\nCLUSTER SIZES")
    for cluster, count in sizes.items():
        percentage = (count / len(clustered)) * 100

        print(
            f"Cluster {cluster}: "
            f"{count} customers ({percentage:.2f}%)"
        )

    # Median RFM values for interpretation
    profile = clustered.groupby("Cluster")[
        features
    ].median().round(2)

    print("\nMEDIAN RFM PROFILE")
    print(profile.to_string())

    # Mean RFM values
    mean_profile = clustered.groupby("Cluster")[
        features
    ].mean().round(2)

    print("\nMEAN RFM PROFILE")
    print(mean_profile.to_string())

    # Save individual customer assignments
    output_file = PROJECT_DIR / f"kmeans_customer_segments_k{k}.csv"

    clustered.to_csv(output_file, index=False)

    # Store summary
    for cluster in range(k):

        cluster_data = clustered[
            clustered["Cluster"] == cluster
        ]

        all_summaries.append({
            "K": k,
            "Cluster": cluster,
            "Customer_Count": len(cluster_data),
            "Percentage": round(
                len(cluster_data) / len(clustered) * 100, 2
            ),
            "Median_Recency": cluster_data["Recency"].median(),
            "Median_Frequency": cluster_data["Frequency"].median(),
            "Median_Monetary": cluster_data["Monetary"].median()
        })

# Save combined summary
summary_df = pd.DataFrame(all_summaries)

summary_df.to_csv(
    PROJECT_DIR / "customer_segment_profiles.csv",
    index=False
)

print("\n" + "=" * 70)
print("SEGMENT ANALYSIS COMPLETED")
print("=" * 70)

print("Customer profiles saved to customer_segment_profiles.csv")
print("Individual cluster assignments saved for K = 2 to K = 8.")
