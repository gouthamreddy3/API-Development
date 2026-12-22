from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_home():
    response = client.get("/")
    assert response.status_code == 200


def test_add():
    response = client.post("/api/calculator/add", json={"num1": 10, "num2": 5})
    assert response.status_code == 200
    assert response.json()["result"] == 15


def test_subtract():
    response = client.post("/api/calculator/subtract", json={"num1": 10, "num2": 5})
    assert response.status_code == 200
    assert response.json()["result"] == 5


def test_multiply():
    response = client.post("/api/calculator/multiply", json={"num1": 10, "num2": 5})
    assert response.status_code == 200
    assert response.json()["result"] == 50


def test_divide():
    response = client.post("/api/calculator/divide", json={"num1": 10, "num2": 5})
    assert response.status_code == 200
    assert response.json()["result"] == 2


def test_divide_by_zero():
    response = client.post("/api/calculator/divide", json={"num1": 10, "num2": 0})
    assert response.status_code == 400


def test_percentage():
    response = client.post("/api/calculator/percentage", json={"num1": 20, "num2": 50})
    assert response.status_code == 200
    assert response.json()["result"] == 10


def test_square_root():
    response = client.post("/api/calculator/sqrt", json={"num1": 25})
    assert response.status_code == 200
    assert response.json()["result"] == 5


def test_negative_square_root():
    response = client.post("/api/calculator/sqrt", json={"num1": -25})
    assert response.status_code == 400


def test_power():
    response = client.post("/api/calculator/power", json={"num1": 2, "num2": 3})
    assert response.status_code == 200
    assert response.json()["result"] == 8


def test_modulus():
    response = client.post("/api/calculator/modulus", json={"num1": 10, "num2": 3})
    assert response.status_code == 200
    assert response.json()["result"] == 1


def test_modulus_by_zero():
    response = client.post("/api/calculator/modulus", json={"num1": 10, "num2": 0})
    assert response.status_code == 400


def test_missing_parameter():
    response = client.post("/api/calculator/add", json={"num1": 10})
    assert response.status_code == 400


def test_invalid_data_type():
    response = client.post("/api/calculator/add", json={"num1": "hello", "num2": 5})
    assert response.status_code == 400


def test_null_value():
    response = client.post("/api/calculator/add", json={"num1": None, "num2": 5})
    assert response.status_code == 400


def test_empty_body():
    response = client.post("/api/calculator/add", json={})
    assert response.status_code == 400


def test_invalid_endpoint():
    response = client.get("/api/calculator/unknown")
    assert response.status_code == 404


def test_wrong_http_method():
    response = client.get("/api/calculator/add")
    assert response.status_code == 405


def test_decimal_values():
    response = client.post("/api/calculator/add", json={"num1": 2.5, "num2": 1.5})
    assert response.status_code == 200
    assert response.json()["result"] == 4.0


def test_zero_boundary():
    response = client.post("/api/calculator/add", json={"num1": 0, "num2": 0})
    assert response.status_code == 200
    assert response.json()["result"] == 0
