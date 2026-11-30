from backend.app import app


def test_health_endpoint():
    client = app.test_client()

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json["status"] == "healthy"


def test_calculate_valid_input():
    client = app.test_client()

    response = client.post(
        "/api/calculate",
        json={
            "monthly_kwh": 150,
            "car_km": 300,
            "household_members": 2
        }
    )

    assert response.status_code == 200
    assert response.json["status"] == "success"
    assert "combined_indicator_kg" in response.json["data"]


def test_calculate_negative_input():
    client = app.test_client()

    response = client.post(
        "/api/calculate",
        json={"monthly_kwh": -100}
    )

    assert response.status_code == 400
    assert response.json["status"] == "error"


def test_calculate_invalid_json():
    client = app.test_client()

    response = client.post(
        "/api/calculate",
        data="invalid data",
        content_type="application/json"
    )

    assert response.status_code == 400
    assert response.json["status"] == "error"