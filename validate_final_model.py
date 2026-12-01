
import pandas as pd
import numpy as np

from pathlib import Path
from sklearn.cluster import KMeans
from sklearn.metrics import (
    silhouette_score,
    davies_bouldin_score,
    calinski_harabasz_score,
    adjusted_rand_score
)

# --------------------------------------------------
# 1. LOAD DATA
# --------------------------------------------------

project_folder = Path(__file__).parent

segments_file = project_folder / "final_customer_segments.csv"
scaled_file = project_folder / "rfm_yeojohnson_standard.csv"

df = pd.read_csv(segments_file)
scaled_df = pd.read_csv(scaled_file)

print("DATA LOADED SUCCESSFULLY")
print("Number of customers:", len(df))

# --------------------------------------------------
# 2. PREPARE SCALED FEATURES
# --------------------------------------------------

features = ["Recency", "Frequency", "Monetary"]

if "CustomerID" in scaled_df.columns:
    scaled_df = scaled_df.set_index("CustomerID")
    scaled_df = scaled_df.loc[df["CustomerID"]]
    X = scaled_df[features].to_numpy()
else:
    if len(scaled_df) != len(df):
        raise ValueError(
            "The scaled dataset and final customer dataset "
            "have different numbers of rows."
        )

    X = scaled_df[features].to_numpy()

if not np.isfinite(X).all():
    raise ValueError("The scaled data contains missing or infinite values.")

print("Scaled features prepared:", X.shape)

# --------------------------------------------------
# 3. TEST DIFFERENT RANDOM SEEDS
# --------------------------------------------------

random_seeds = [0, 21, 42, 100, 2026]

all_labels = []
results = []

print("\nK-MEANS MODEL VALIDATION")
print("-" * 60)

for seed in random_seeds:

    model = KMeans(
        n_clusters=4,
        random_state=seed,
        n_init=10
    )

    labels = model.fit_predict(X)
    all_labels.append(labels)

    silhouette = silhouette_score(
        X,
        labels,
        sample_size=1000,
        random_state=42
    )

    db_score = davies_bouldin_score(X, labels)
    ch_score = calinski_harabasz_score(X, labels)

    results.append({
        "Random_Seed": seed,
        "Inertia": model.inertia_,
        "Silhouette": silhouette,
        "Davies_Bouldin": db_score,
        "Calinski_Harabasz": ch_score
    })

    print(f"\nRandom Seed: {seed}")
    print(f"Inertia: {model.inertia_:.2f}")
    print(f"Silhouette Score: {silhouette:.4f}")
    print(f"Davies-Bouldin Score: {db_score:.4f}")
    print(f"Calinski-Harabasz Score: {ch_score:.2f}")

    print("Cluster sizes:")
    print(pd.Series(labels).value_counts().sort_index().to_dict())

# --------------------------------------------------
# 4. COMPARE CLUSTERING STABILITY
# --------------------------------------------------

print("\n\nCLUSTER STABILITY COMPARISON")
print("-" * 60)

ari_scores = []

for i in range(len(random_seeds)):
    for j in range(i + 1, len(random_seeds)):

        ari = adjusted_rand_score(
            all_labels[i],
            all_labels[j]
        )

        ari_scores.append(ari)

        print(
            f"Seed {random_seeds[i]} vs "
            f"Seed {random_seeds[j]}: ARI = {ari:.4f}"
        )

average_ari = np.mean(ari_scores)

print("\nAverage Adjusted Rand Index:", round(average_ari, 4))

# --------------------------------------------------
# 5. SAVE VALIDATION RESULTS
# --------------------------------------------------

results_df = pd.DataFrame(results)

results_file = project_folder / "model_validation_results.csv"
results_df.to_csv(results_file, index=False)

print("\nVALIDATION RESULTS SAVED")
print(results_file)

print("\nMODEL VALIDATION COMPLETED!")
