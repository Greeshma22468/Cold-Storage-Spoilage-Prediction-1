
from fastapi.testclient import TestClient
from api import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200


def test_prediction():

    data = {
        "temperature": 4,
        "humidity": 70,
        "storage_duration": 5,
        "cooling_efficiency": 95,
        "temperature_variation": 0.3
    }

    response = client.post("/predict", json=data)

    assert response.status_code == 200
    assert response.json()["risk_class"] in ["High", "Normal"]


def test_invalid_duration():

    data = {
        "temperature": 4,
        "humidity": 70,
        "storage_duration": -5,
        "cooling_efficiency": 95,
        "temperature_variation": 0.3
    }

    response = client.post("/predict", json=data)

    assert response.status_code == 422


def test_invalid_humidity():

    data = {
        "temperature": 4,
        "humidity": 120,
        "storage_duration": 5,
        "cooling_efficiency": 95,
        "temperature_variation": 0.3
    }

    response = client.post("/predict", json=data)

    assert response.status_code == 422
