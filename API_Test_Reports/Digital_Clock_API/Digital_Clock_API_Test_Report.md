# Digital Clock API - Test Report

## 1. Project Details
- Project: Digital Clock API
- Technology: Python and FastAPI
- Testing Tools: Pytest, Postman and Swagger UI

## 2. Automated Testing
- Total test cases: 9
- Passed: 9
- Failed: 0
- Status: Passed

## 3. Postman Testing
| Test Scenario | Method | Expected Status | Result |
|---|---|---|---|
| Welcome Endpoint | GET | 200 OK | Pass |
| Get Current Date and Time | GET | 200 OK | Pass |
| Get Current Clock | GET | 200 OK | Pass |
| Get Time by Timezone | GET | 200 OK | Pass |
| Get 12-Hour Format | GET | 200 OK | Pass |
| Get 24-Hour Format | GET | 200 OK | Pass |
| Invalid Timezone | GET | 400 Bad Request | Pass |
| Invalid Endpoint | GET | 404 Not Found | Pass |

## 4. Swagger Testing
All six API endpoints were verified successfully using Swagger UI.

## 5. Test Summary
All 9 automated test cases and 8 Postman requests were executed successfully.

## 6. Defect Report
No defects were identified during testing.

## 7. Conclusion
The Digital Clock API is working as expected. It provides current date and time, timezone selection, and 12-hour and 24-hour time formats.
