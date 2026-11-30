import pytest

from backend.services.validation import validate_calculator_input


def test_valid_input():
    data = {
        "monthly_kwh": 150,
        "car_km": 300,
        "household_members": 2
    }

    result = validate_calculator_input(data)

    assert result["monthly_kwh"] == 150
    assert result["car_km"] == 300
    assert result["household_members"] == 2


def test_negative_value_rejected():
    data = {"monthly_kwh": -100}

    with pytest.raises(ValueError):
        validate_calculator_input(data)


def test_zero_household_rejected():
    data = {"household_members": 0}

    with pytest.raises(ValueError):
        validate_calculator_input(data)


def test_text_input_rejected():
    data = {"monthly_kwh": "hello"}

    with pytest.raises(ValueError):
        validate_calculator_input(data)


def test_nan_rejected():
    data = {"monthly_kwh": float("nan")}

    with pytest.raises(ValueError):
        validate_calculator_input(data)