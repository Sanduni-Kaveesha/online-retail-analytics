
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
from sklearn.decomposition import PCA

# --------------------------------------------------
# 1. LOAD DATA
# --------------------------------------------------

project_folder = Path(__file__).parent

segments_file = project_folder / "final_customer_segments.csv"
scaled_file = project_folder / "rfm_yeojohnson_standard.csv"

df = pd.read_csv(segments_file)
scaled_df = pd.read_csv(scaled_file)

print("DATA LOADED SUCCESSFULLY")
print("Customer records:", len(df))

# --------------------------------------------------
# 2. CREATE OUTPUT FOLDER
# --------------------------------------------------

output_folder = project_folder / "final_visualizations"
output_folder.mkdir(parents=True, exist_ok=True)

# --------------------------------------------------
# 3. CUSTOMER DISTRIBUTION CHART
# --------------------------------------------------

customer_counts = df["Segment"].value_counts()

plt.figure(figsize=(11, 6))
customer_counts.plot(kind="bar")

plt.title("Customer Distribution by Segment")
plt.xlabel("Customer Segment")
plt.ylabel("Number of Customers")
plt.xticks(rotation=25, ha="right")
plt.tight_layout()

plt.savefig(output_folder / "customer_distribution.png", dpi=300)
plt.close()

print("1. Customer distribution chart saved.")

# --------------------------------------------------
# 4. REVENUE CONTRIBUTION CHART
# --------------------------------------------------

revenue = df.groupby("Segment")["Monetary"].sum()

plt.figure(figsize=(8, 8))
plt.pie(
    revenue,
    labels=revenue.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Revenue Contribution by Customer Segment")
plt.tight_layout()

plt.savefig(output_folder / "revenue_contribution.png", dpi=300)
plt.close()

print("2. Revenue contribution chart saved.")

# --------------------------------------------------
# 5. RFM COMPARISON CHART
# --------------------------------------------------

rfm_means = df.groupby("Segment")[
    ["Recency", "Frequency", "Monetary"]
].mean()

fig, axes = plt.subplots(1, 3, figsize=(18, 6))

for i, column in enumerate(["Recency", "Frequency", "Monetary"]):
    rfm_means[column].plot(kind="bar", ax=axes[i])

    axes[i].set_title(f"Average {column} by Segment")
    axes[i].set_xlabel("Customer Segment")
    axes[i].set_ylabel(f"Average {column}")
    axes[i].tick_params(axis="x", rotation=45)

plt.tight_layout()
plt.savefig(output_folder / "rfm_segment_comparison.png", dpi=300)
plt.close()

print("3. RFM comparison chart saved.")

# --------------------------------------------------
# 6. PCA CLUSTER VISUALIZATION
# --------------------------------------------------

# Match scaled records to the customer IDs in final dataset.
if "CustomerID" in scaled_df.columns:
    scaled_features = scaled_df.set_index("CustomerID").loc[
        df["CustomerID"], ["Recency", "Frequency", "Monetary"]
    ].to_numpy()
else:
    scaled_features = scaled_df[
        ["Recency", "Frequency", "Monetary"]
    ].to_numpy()

pca = PCA(n_components=2)
pca_result = pca.fit_transform(scaled_features)

plt.figure(figsize=(10, 7))

scatter = plt.scatter(
    pca_result[:, 0],
    pca_result[:, 1],
    c=df["Cluster"],
    alpha=0.6
)

plt.title("Customer Segments Visualized Using PCA")
plt.xlabel("Principal Component 1")
plt.ylabel("Principal Component 2")
plt.colorbar(scatter, label="Cluster")
plt.tight_layout()

plt.savefig(output_folder / "pca_customer_clusters.png", dpi=300)
plt.close()

print("4. PCA cluster visualization saved.")

# --------------------------------------------------
# 7. COMPLETION
# --------------------------------------------------

print("\nALL VISUALIZATIONS CREATED SUCCESSFULLY!")
print("Charts saved in:", output_folder)
