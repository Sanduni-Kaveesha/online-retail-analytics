
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# ==================================================
# 1. LOAD RFM DATASET
# ==================================================

PROJECT_DIR = Path(__file__).resolve().parent

DATA_FILE = PROJECT_DIR / "rfm_customer_data.csv"

CHART_DIR = PROJECT_DIR / "rfm_analysis_charts"
CHART_DIR.mkdir(exist_ok=True)

df = pd.read_csv(DATA_FILE)

print("RFM DATASET LOADED SUCCESSFULLY")

print("Dataset shape:", df.shape)


# ==================================================
# 2. DESCRIPTIVE STATISTICS
# ==================================================

print("\nRFM DESCRIPTIVE STATISTICS")

print(
    df[["Recency", "Frequency", "Monetary"]].describe()
)

print("\nSKEWNESS OF RFM FEATURES")

print(
    df[["Recency", "Frequency", "Monetary"]].skew()
)


# ==================================================
# 3. HISTOGRAMS
# ==================================================

features = ["Recency", "Frequency", "Monetary"]

for feature in features:

    plt.figure(figsize=(9, 5))

    plt.hist(
        df[feature],
        bins=50,
        edgecolor="black"
    )

    plt.title(f"Distribution of {feature}")
    plt.xlabel(feature)
    plt.ylabel("Number of Customers")

    plt.tight_layout()

    plt.savefig(
        CHART_DIR / f"{feature.lower()}_distribution.png",
        dpi=300
    )

    plt.show()


# ==================================================
# 4. BOXPLOTS
# ==================================================

for feature in features:

    plt.figure(figsize=(9, 4))

    plt.boxplot(
        df[feature],
        vert=False
    )

    plt.title(f"Boxplot of {feature}")
    plt.xlabel(feature)

    plt.tight_layout()

    plt.savefig(
        CHART_DIR / f"{feature.lower()}_boxplot.png",
        dpi=300
    )

    plt.show()


# ==================================================
# 5. CHECK EXTREME VALUES
# ==================================================

print("\nTOP 10 CUSTOMERS BY MONETARY")

print(
    df.nlargest(10, "Monetary")[
        ["CustomerID", "Monetary"]
    ].to_string(index=False)
)

print("\nTOP 10 CUSTOMERS BY FREQUENCY")

print(
    df.nlargest(10, "Frequency")[
        ["CustomerID", "Frequency"]
    ].to_string(index=False)
)


# ==================================================
# 6. SAVE ANALYSIS RESULTS
# ==================================================

print("\nRFM DISTRIBUTION ANALYSIS COMPLETED")

print("Charts saved in:")
print(CHART_DIR)
