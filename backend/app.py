import joblib
import pandas as pd
from pathlib import Path


from flask import Flask, jsonify, request

from flask_cors import CORS
from backend.services.validation import validate_calculator_input
from backend.services.emissions import calculate_total_emissions

app = Flask(__name__)
CORS(app)
# Load trained ML model
BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "ml" / "carbon_model.pkl"

ml_model = joblib.load(MODEL_PATH)

@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "status": "success",
        "message": "CarbonSense Backend is running!"
    })


@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy",
        "project": "CarbonSense",
        "backend": "Flask"
    })


@app.route("/api/calculate", methods=["POST"])
def calculate():
    try:
        data = request.get_json(silent=True)

        if not isinstance(data, dict):
            return jsonify({
                "status": "error",
                "message": "Please send valid JSON data."
            }), 400
        data = validate_calculator_input(data)
        result = calculate_total_emissions(
            monthly_kwh=data.get("monthly_kwh", 0),
            car_km=data.get("car_km", 0),
            scooter_km=data.get("scooter_km", 0),
            bus_km=data.get("bus_km", 0),
            metro_km=data.get("metro_km", 0),
            rice_kg=data.get("rice_kg", 0),
            mutton_kg=data.get("mutton_kg", 0),
            milk_kg=data.get("milk_kg", 0),
            household_members=data.get("household_members", 1)
        )

        return jsonify({
            "status": "success",
            "data": result
        }), 200

    except (ValueError, TypeError, KeyError) as error:
        return jsonify({
            "status": "error",
            "message": str(error)
        }), 400

@app.route("/api/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json(silent=True)

        if not isinstance(data, dict):
            return jsonify({
                "status": "error",
                "message": "Please send valid JSON data."
            }), 400

        features = [
            "Body Type",
            "Sex",
            "Diet",
            "How Often Shower",
            "Heating Energy Source",
            "Transport",
            "Vehicle Type",
            "Social Activity",
            "Monthly Grocery Bill",
            "Frequency of Traveling by Air",
            "Vehicle Monthly Distance Km",
            "Waste Bag Size",
            "Waste Bag Weekly Count",
            "How Long TV PC Daily Hour",
            "How Many New Clothes Monthly",
            "How Long Internet Daily Hour",
            "Energy efficiency",
            "Recycling",
            "Cooking_With"
        ]

        missing = [feature for feature in features if feature not in data]

        if missing:
            return jsonify({
                "status": "error",
                "message": "Missing required features.",
                "missing_features": missing
            }), 400

        input_data = pd.DataFrame(
            [[data[feature] for feature in features]],
            columns=features
        )

        prediction = float(ml_model.predict(input_data)[0])

        return jsonify({
            "status": "success",
            "predicted_carbon_emission": round(prediction, 2),
            "model": "Random Forest Regression"
        }), 200

    except (ValueError, TypeError, KeyError) as error:
        return jsonify({
            "status": "error",
            "message": str(error)
        }), 400
if __name__ == "__main__":
    app.run(debug=True, port=5000)
