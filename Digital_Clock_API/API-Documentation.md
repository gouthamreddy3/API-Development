# Digital Clock API Documentation

## 1. Project Overview
The Digital Clock API provides the current date and time in different formats and timezones.

## 2. Technologies Used
- Python
- FastAPI
- Uvicorn
- Pytest
- Postman

## 3. Base URL
http://127.0.0.1:8001

## 4. API Endpoints
| Method | Endpoint | Description |
|---|---|---|
| GET | / | Welcome message |
| GET | /api/clock | Current date and time in IST |
| GET | /api/clock/current | Get current date and time |
| GET | /api/clock/timezone | Get date and time for a selected timezone |
| GET | /api/clock/format/12h | Get time in 12-hour format |
| GET | /api/clock/format/24h | Get time in 24-hour format |

## 5. Timezone API
Endpoint: GET /api/clock/timezone

Example request:
```
/api/clock/timezone?timezone=Asia/Kolkata
```

You can replace Asia/Kolkata with another valid timezone.

## 6. Sample Response
```json
{
  "success": true,
  "date": "2026-12-22",
  "time": "21:23:51",
  "timezone": "Asia/Kolkata"
}
```

## 7. Date and Time Formats
- Date: YYYY-MM-DD
- 12-hour time: HH:MM:SS AM/PM
- 24-hour time: HH:MM:SS
- Default timezone: Asia/Kolkata (IST)

## 8. Error Handling
- Invalid endpoint returns 404 Not Found.
- Invalid timezone returns 400 Bad Request.

## 9. How to Run
```powershell
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8001
```

## 10. Testing
- Automated tests: 9 passed.
- Swagger UI: All six endpoints verified successfully.
- Postman testing: Existing collection will be updated.

## 11. Conclusion
The Digital Clock API provides current date and time through REST API endpoints, with timezone selection and 12-hour and 24-hour formats.
