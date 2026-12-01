
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent

# Load evaluation results
df = pd.read_csv(
    PROJECT_DIR / "clustering_method_comparison.csv"
)

# Select Yeo-Johnson results
results = df[
    df["Method"] == "Yeo-Johnson + StandardScaler"
].copy()

results = results.sort_values("K")

print("YEO-JOHNSON CLUSTERING RESULTS")
print(
    results[
        ["K", "Inertia", "Silhouette",
         "Davies_Bouldin", "Calinski_Harabasz"]
    ].round(4).to_string(index=False)
)

# -------------------------------
# ELBOW METHOD
# -------------------------------

plt.figure(figsize=(8, 5))

plt.plot(
    results["K"],
    results["Inertia"],
    marker="o"
)

plt.title("Elbow Method - Yeo-Johnson + StandardScaler")
plt.xlabel("Number of Clusters (K)")
plt.ylabel("Inertia")
plt.xticks(results["K"])
plt.grid(True)

plt.savefig(
    PROJECT_DIR / "elbow_method.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# -------------------------------
# SILHOUETTE ANALYSIS
# -------------------------------

plt.figure(figsize=(8, 5))

plt.plot(
    results["K"],
    results["Silhouette"],
    marker="o"
)

plt.title("Silhouette Analysis - Yeo-Johnson + StandardScaler")
plt.xlabel("Number of Clusters (K)")
plt.ylabel("Silhouette Score")
plt.xticks(results["K"])
plt.grid(True)

plt.savefig(
    PROJECT_DIR / "silhouette_analysis.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nCHARTS SAVED SUCCESSFULLY")
print("1. elbow_method.png")
print("2. silhouette_analysis.png")
