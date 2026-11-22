
import pandas as pd
from pathlib import Path

# Dataset location
DATASET_PATH = Path(__file__).resolve().parent.parent / "dataset" / "processed_carbon_data.csv"


df = pd.read_csv(DATASET_PATH)

print("\n===== CARBONSENSE DATASET REPORT =====")

print("\n1. Dataset Shape:")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

print("\n2. Column Names:")
print(df.columns.tolist())

print("\n3. Data Types:")
print(df.dtypes)

print("\n4. Missing Values:")
print(df.isnull().sum())

print("\n5. Duplicate Records:")
print(df.duplicated().sum())

print("\n6. CarbonEmission Statistics:")
print(df["CarbonEmission"].describe())

print("\n7. First 5 Records:")
print(df.head())

print("\n===== VALIDATION COMPLETE =====")
