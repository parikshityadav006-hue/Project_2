
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.ensemble import RandomForestRegressor
from sklearn.dummy import DummyRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# Load dataset
df = pd.read_csv("dataset/processed_carbon_data.csv")

# Select compatible features
features = [
    "Transport",
    "Vehicle Monthly Distance Km",
    "Diet"
]

target = "CarbonEmission"

X = df[features]
y = df[target]

# Preprocessing
categorical_features = ["Transport", "Diet"]
numeric_features = ["Vehicle Monthly Distance Km"]

preprocessor = ColumnTransformer([
    ("num", SimpleImputer(strategy="median"), numeric_features),
    ("cat", Pipeline([
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("encoder", OneHotEncoder(handle_unknown="ignore"))
    ]), categorical_features)
])

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Baseline
baseline = DummyRegressor(strategy="mean")
baseline.fit(X_train, y_train)
baseline_predictions = baseline.predict(X_test)

# Train compatible model
model = Pipeline([
    ("preprocessor", preprocessor),
    ("regressor", RandomForestRegressor(
        n_estimators=150,
        random_state=42,
        n_jobs=-1
    ))
])

model.fit(X_train, y_train)
predictions = model.predict(X_test)

# Evaluate
print("\nBASELINE RESULTS")
print("MAE:", mean_absolute_error(y_test, baseline_predictions))
print("RMSE:", mean_squared_error(y_test, baseline_predictions) ** 0.5)
print("R2:", r2_score(y_test, baseline_predictions))

print("\nQUICK MODEL RESULTS")
print("MAE:", mean_absolute_error(y_test, predictions))
print("RMSE:", mean_squared_error(y_test, predictions) ** 0.5)
print("R2:", r2_score(y_test, predictions))

# Save separately
joblib.dump(model, "ml/quick_model.pkl")

print("\nQuick model saved successfully!")
