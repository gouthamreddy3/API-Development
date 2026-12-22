from fastapi import FastAPI
from datetime import datetime
from zoneinfo import ZoneInfo

app = FastAPI(title="Digital Clock API", version="1.0.0")

@app.get("/")
def home():
    return {"message": "Welcome to Digital Clock API"}

@app.get("/api/clock")
def get_clock():
    current_time = datetime.now(ZoneInfo("Asia/Kolkata"))
    return {
        "success": True,
        "date": current_time.strftime("%Y-%m-%d"),
        "time": current_time.strftime("%H:%M:%S"),
        "timezone": "Asia/Kolkata"
    }
