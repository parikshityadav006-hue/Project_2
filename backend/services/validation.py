import math


NUMERIC_FIELDS = [
    "monthly_kwh",
    "car_km",
    "scooter_km",
    "bus_km",
    "metro_km",
    "rice_kg",
    "mutton_kg",
    "milk_kg"
]


def validate_calculator_input(data):
    cleaned_data = {}

    for field in NUMERIC_FIELDS:
        value = data.get(field, 0)

        try:
            value = float(value)
        except (ValueError, TypeError):
            raise ValueError(f"{field} must be a valid number.")

        if not math.isfinite(value):
            raise ValueError(f"{field} must be a finite number.")

        if value < 0:
            raise ValueError(f"{field} cannot be negative.")

        cleaned_data[field] = value

    members = data.get("household_members", 1)

    try:
        members = float(members)
    except (ValueError, TypeError):
        raise ValueError("Household members must be a valid number.")

    if not math.isfinite(members) or members < 1:
        raise ValueError("Household members must be at least 1.")

    if not members.is_integer():
        raise ValueError("Household members must be a whole number.")

    cleaned_data["household_members"] = int(members)

    return cleaned_data