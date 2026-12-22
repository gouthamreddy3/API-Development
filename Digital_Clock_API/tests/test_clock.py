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

def test_current_clock():
    response = client.get("/api/clock/current")
    data = response.json()
    assert response.status_code == 200
    assert data["success"] is True
    assert data["timezone"] == "Asia/Kolkata"

def test_clock_timezone():
    response = client.get("/api/clock/timezone?timezone=Asia/Kolkata")
    data = response.json()
    assert response.status_code == 200
    assert data["success"] is True
    assert data["timezone"] == "Asia/Kolkata"

def test_invalid_timezone():
    response = client.get("/api/clock/timezone?timezone=Invalid/Timezone")
    assert response.status_code == 400
    assert response.json()["detail"]["error"]["code"] == "INVALID_TIMEZONE"

def test_12_hour_format():
    response = client.get("/api/clock/format/12h")
    data = response.json()
    assert response.status_code == 200
    assert data["format"] == "12-hour"
    assert len(data["time"]) == 11

def test_24_hour_format():
    response = client.get("/api/clock/format/24h")
    data = response.json()
    assert response.status_code == 200
    assert data["format"] == "24-hour"
    assert len(data["time"]) == 8
