
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
ML_DIR = BASE_DIR / "ml"

# Load saved results
df = pd.read_csv(ML_DIR / "prediction_results.csv")
importance = pd.read_csv(ML_DIR / "feature_importance.csv")

# =================================
# GRAPH 1: ACTUAL VS PREDICTED
# =================================

plt.figure(figsize=(8, 6))

plt.scatter(
    df["Actual"],
    df["Predicted"],
    alpha=0.5
)

min_value = min(df["Actual"].min(), df["Predicted"].min())
max_value = max(df["Actual"].max(), df["Predicted"].max())

plt.plot(
    [min_value, max_value],
    [min_value, max_value],
    linestyle="--"
)

plt.xlabel("Actual Carbon Emission")
plt.ylabel("Predicted Carbon Emission")
plt.title("Actual vs Predicted Carbon Emissions")

plt.tight_layout()
plt.savefig(ML_DIR / "actual_vs_predicted.png", dpi=300)
plt.close()


# =================================
# GRAPH 2: FEATURE IMPORTANCE
# =================================

top_features = importance.head(10).sort_values(
    by="Importance",
    ascending=True
)

plt.figure(figsize=(10, 7))

plt.barh(
    top_features["Feature"],
    top_features["Importance"]
)

plt.xlabel("Importance Score")
plt.ylabel("Features")
plt.title("Top 10 Important Features")

plt.tight_layout()
plt.savefig(ML_DIR / "feature_importance.png", dpi=300)
plt.close()

print("Both graphs generated successfully!")

print("1. ml/actual_vs_predicted.png")
print("2. ml/feature_importance.png")
