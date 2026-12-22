# Digital Clock API Documentation

## 1. Project Overview
The Digital Clock API provides the current date and time in Indian Standard Time (IST).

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
| GET | /api/clock | Get current date and time |

## 5. Sample Response
```json
{
  "success": true,
  "date": "2026-12-22",
  "time": "21:23:51",
  "timezone": "Asia/Kolkata"
}
```

## 6. Date and Time Format
- Date: YYYY-MM-DD
- Time: HH:MM:SS (24-hour format)
- Timezone: Asia/Kolkata (IST)

## 7. Error Handling
- Invalid endpoint returns 404 Not Found.

## 8. How to Run
```powershell
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8001
```

## 9. Testing
- Automated tests: 4 passed.
- Postman tests: 3 requests tested successfully.

## 10. Conclusion
The Digital Clock API successfully provides the current Indian date and time through REST API endpoints.
