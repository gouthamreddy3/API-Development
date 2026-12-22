from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["message"] == "Welcome to Digital Clock API"

def test_clock():
    response = client.get("/api/clock")
    data = response.json()
    assert response.status_code == 200
    assert data["success"] is True
    assert "date" in data
    assert "time" in data
    assert data["timezone"] == "Asia/Kolkata"

def test_clock_date_format():
    response = client.get("/api/clock")
    assert len(response.json()["date"]) == 10

def test_clock_time_format():
    response = client.get("/api/clock")
    time_value = response.json()["time"]
    assert len(time_value) == 8
    assert time_value.count(":") == 2
