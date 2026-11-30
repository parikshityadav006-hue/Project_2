
import pandas as pd
import numpy as np
import joblib

from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder

from sklearn.ensemble import RandomForestRegressor
from sklearn.dummy import DummyRegressor

from sklearn.metrics import mean_absolute_error
from sklearn.metrics import mean_squared_error
from sklearn.metrics import r2_score


# ==========================================
# 1. LOAD DATASET
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATASET_PATH = BASE_DIR / "dataset" / "processed_carbon_data.csv"
MODEL_PATH = BASE_DIR / "ml" / "carbon_model.pkl"

df = pd.read_csv(DATASET_PATH)

print("Dataset loaded successfully!")
print("Dataset shape:", df.shape)


# ==========================================
# 2. SEPARATE FEATURES AND TARGET
# ==========================================

TARGET = "CarbonEmission"

# Convert target to numeric
df[TARGET] = pd.to_numeric(df[TARGET], errors="coerce")

# Remove records with missing target values
df = df.dropna(subset=[TARGET])

X = df.drop(columns=[TARGET])
y = df[TARGET]

print("\nInput features:", X.shape[1])
print("Target variable:", TARGET)


# ==========================================
# 3. IDENTIFY COLUMN TYPES
# ==========================================

numeric_features = X.select_dtypes(
    include=["number"]
).columns.tolist()

categorical_features = X.select_dtypes(
    exclude=["number"]
).columns.tolist()

print("\nNumerical features:", numeric_features)
print("\nCategorical features:", categorical_features)


# ==========================================
# 4. PREPROCESSING PIPELINE
# ==========================================

# Numerical columns:
# Replace missing values with median

numeric_transformer = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="median"))
])


# Categorical columns:
# Replace missing values with most frequent value
# Convert categories into numerical columns

categorical_transformer = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore"))
])


# Combine both transformations

preprocessor = ColumnTransformer(
    transformers=[
        ("num", numeric_transformer, numeric_features),
        ("cat", categorical_transformer, categorical_features)
    ]
)


# ==========================================
# 5. TRAIN-TEST SPLIT
# ==========================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)

print("\nTraining records:", X_train.shape[0])
print("Testing records:", X_test.shape[0])


# ==========================================
# 6. BASELINE MODEL
# ==========================================

baseline_model = Pipeline(steps=[
    ("preprocessor", preprocessor),
    ("regressor", DummyRegressor(strategy="mean"))
])

baseline_model.fit(X_train, y_train)

baseline_predictions = baseline_model.predict(X_test)


# ==========================================
# 7. RANDOM FOREST REGRESSION
# ==========================================

rf_model = Pipeline(steps=[
    ("preprocessor", preprocessor),
    ("regressor", RandomForestRegressor(
        n_estimators=200,
        max_depth=None,
        min_samples_leaf=2,
        max_features=0.8,
        random_state=42,
        n_jobs=-1
    ))
])

print("\nTraining Random Forest Model...")

rf_model.fit(X_train, y_train)

rf_predictions = rf_model.predict(X_test)


# ==========================================
# EXTRA: OVERFITTING CHECK
# ==========================================

train_predictions = rf_model.predict(X_train)

train_r2 = r2_score(y_train, train_predictions)
test_r2 = r2_score(y_test, rf_predictions)

print("\nOVERFITTING CHECK")
print("------------------------------")
print("Training R2:", round(train_r2, 4))
print("Testing R2 :", round(test_r2, 4))


# ==========================================
# FEATURE IMPORTANCE
# ==========================================

preprocessor_fitted = rf_model.named_steps["preprocessor"]

feature_names = preprocessor_fitted.get_feature_names_out()

importances = rf_model.named_steps["regressor"].feature_importances_

importance_df = pd.DataFrame({
    "Feature": feature_names,
    "Importance": importances
})

importance_df = importance_df.sort_values(
    by="Importance",
    ascending=False
)

print("\nTOP 10 IMPORTANT FEATURES")
print(importance_df.head(10).to_string(index=False))

importance_df.to_csv(
    BASE_DIR / "ml" / "feature_importance.csv",
    index=False
)


# ==========================================
# ACTUAL VS PREDICTED RESULTS
# ==========================================

prediction_df = pd.DataFrame({
    "Actual": y_test.values,
    "Predicted": rf_predictions
})

prediction_df.to_csv(
    BASE_DIR / "ml" / "prediction_results.csv",
    index=False
)

print("\nFeature importance and prediction results saved!")

# ==========================================
# 8. MODEL EVALUATION
# ==========================================

def evaluate_model(name, actual, predicted):

    mae = mean_absolute_error(actual, predicted)

    rmse = np.sqrt(
        mean_squared_error(actual, predicted)
    )

    r2 = r2_score(actual, predicted)

    print(f"\n{name}")
    print("-" * 35)
    print(f"MAE  : {mae:.2f}")
    print(f"RMSE : {rmse:.2f}")
    print(f"R2   : {r2:.4f}")

    return mae, rmse, r2


baseline_results = evaluate_model(
    "BASELINE MODEL",
    y_test,
    baseline_predictions
)

rf_results = evaluate_model(
    "RANDOM FOREST MODEL",
    y_test,
    rf_predictions
)


# ==========================================
# 9. COMPARE MODELS
# ==========================================

print("\nMODEL COMPARISON")
print("=" * 40)

if rf_results[0] < baseline_results[0]:
    print("Random Forest improved upon baseline MAE.")
else:
    print("Random Forest did not improve upon baseline MAE.")

print("Baseline MAE:", round(baseline_results[0], 2))
print("Random Forest MAE:", round(rf_results[0], 2))


joblib.dump(rf_model, MODEL_PATH)

print("\nModel saved successfully!")
print("Model location:", MODEL_PATH)

print("\nTRAINING COMPLETED!")
