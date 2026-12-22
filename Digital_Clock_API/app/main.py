from fastapi import FastAPI, HTTPException
from datetime import datetime
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

app = FastAPI(title="Digital Clock API", version="1.0.0")

DEFAULT_TIMEZONE = "Asia/Kolkata"

@app.get("/")
def home():
    return {"message": "Welcome to Digital Clock API"}

@app.get("/api/clock")
def get_clock():
    current_time = datetime.now(ZoneInfo(DEFAULT_TIMEZONE))
    return {
        "success": True,
        "date": current_time.strftime("%Y-%m-%d"),
        "time": current_time.strftime("%H:%M:%S"),
        "timezone": DEFAULT_TIMEZONE
    }

@app.get("/api/clock/current")
def get_current_clock():
    current_time = datetime.now(ZoneInfo(DEFAULT_TIMEZONE))
    return {
        "success": True,
        "date": current_time.strftime("%Y-%m-%d"),
        "time": current_time.strftime("%H:%M:%S"),
        "timezone": DEFAULT_TIMEZONE
    }

@app.get("/api/clock/timezone")
def get_clock_by_timezone(timezone: str = DEFAULT_TIMEZONE):
    try:
        current_time = datetime.now(ZoneInfo(timezone))
    except (ZoneInfoNotFoundError, ValueError):
        raise HTTPException(
            status_code=400,
            detail={
                "success": False,
                "error": {
                    "code": "INVALID_TIMEZONE",
                    "message": "The requested timezone is not valid"
                }
            }
        )
    return {
        "success": True,
        "date": current_time.strftime("%Y-%m-%d"),
        "time": current_time.strftime("%H:%M:%S"),
        "timezone": timezone
    }

@app.get("/api/clock/format/12h")
def get_12_hour_clock():
    current_time = datetime.now(ZoneInfo(DEFAULT_TIMEZONE))
    return {
        "success": True,
        "date": current_time.strftime("%Y-%m-%d"),
        "time": current_time.strftime("%I:%M:%S %p"),
        "timezone": DEFAULT_TIMEZONE,
        "format": "12-hour"
    }

@app.get("/api/clock/format/24h")
def get_24_hour_clock():
    current_time = datetime.now(ZoneInfo(DEFAULT_TIMEZONE))
    return {
        "success": True,
        "date": current_time.strftime("%Y-%m-%d"),
        "time": current_time.strftime("%H:%M:%S"),
        "timezone": DEFAULT_TIMEZONE,
        "format": "24-hour"
    }
