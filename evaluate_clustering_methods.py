
import pandas as pd
from pathlib import Path

from sklearn.cluster import KMeans
from sklearn.metrics import (
    silhouette_score,
    davies_bouldin_score,
    calinski_harabasz_score
)

# Project directory
PROJECT_DIR = Path(__file__).resolve().parent

# Load the three preprocessed datasets
datasets = {
    "Log1p + StandardScaler": pd.read_csv(
        PROJECT_DIR / "rfm_log_standard.csv"
    ),

    "Yeo-Johnson + StandardScaler": pd.read_csv(
        PROJECT_DIR / "rfm_yeojohnson_standard.csv"
    ),

    "Log1p + RobustScaler": pd.read_csv(
        PROJECT_DIR / "rfm_log_robust.csv"
    )
}

features = ["Recency", "Frequency", "Monetary"]

results = []

# Test different numbers of clusters
k_values = range(2, 9)

for method_name, df in datasets.items():

    X = df[features]

    print("\n" + "=" * 60)
    print("METHOD:", method_name)
    print("=" * 60)

    for k in k_values:

        kmeans = KMeans(
            n_clusters=k,
            random_state=42,
            n_init=10
        )

        labels = kmeans.fit_predict(X)

        # Evaluate clustering quality
        silhouette = silhouette_score(
            X,
            labels,
            sample_size=1000,
            random_state=42
        )

        db_index = davies_bouldin_score(X, labels)

        ch_index = calinski_harabasz_score(X, labels)

        results.append({
            "Method": method_name,
            "K": k,
            "Inertia": kmeans.inertia_,
            "Silhouette": silhouette,
            "Davies_Bouldin": db_index,
            "Calinski_Harabasz": ch_index
        })

        print(
            f"K={k} | "
            f"Inertia={kmeans.inertia_:.2f} | "
            f"Silhouette={silhouette:.4f} | "
            f"Davies-Bouldin={db_index:.4f} | "
            f"Calinski-Harabasz={ch_index:.2f}"
        )

# Create comparison table
results_df = pd.DataFrame(results)

# Save results
results_df.to_csv(
    PROJECT_DIR / "clustering_method_comparison.csv",
    index=False
)

print("\n" + "=" * 60)
print("CLUSTERING EVALUATION COMPLETED")
print("=" * 60)

print("\nBEST SILHOUETTE RESULT FOR EACH METHOD")

best_results = results_df.loc[
    results_df.groupby("Method")["Silhouette"].idxmax()
]

print(best_results.to_string(index=False))

print("\nFull comparison saved to:")
print("clustering_method_comparison.csv")
