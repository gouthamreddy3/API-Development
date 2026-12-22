# Calculator REST API - Documentation

## 1. Project Overview
The Calculator REST API is developed using Python and FastAPI. It performs mathematical operations through REST API endpoints and returns results to clients.

## 2. Technologies Used
- Python
- FastAPI
- Pydantic
- Uvicorn
- Pytest
- Postman

## 3. Features
- Addition
- Subtraction
- Multiplication
- Division
- Percentage
- Square Root
- Power
- Modulus

## 4. Base URL
http://127.0.0.1:8000

## 5. API Endpoints
| Operation | Method | Endpoint |
|---|---|---|
| Home | GET | / |
| Addition | POST | /api/calculator/add |
| Subtraction | POST | /api/calculator/subtract |
| Multiplication | POST | /api/calculator/multiply |
| Division | POST | /api/calculator/divide |
| Percentage | POST | /api/calculator/percentage |
| Square Root | POST | /api/calculator/sqrt |
| Power | POST | /api/calculator/power |
| Modulus | POST | /api/calculator/modulus |

## 6. Request Format
Most operations accept two numeric parameters: num1 and num2.

Example request:
```json
{
  "num1": 10,
  "num2": 5
}
```

Square root accepts one parameter: num1.

## 7. Operation Examples
| Operation | Input | Expected Result |
|---|---|---|
| Addition | 10, 5 | 15 |
| Subtraction | 10, 5 | 5 |
| Multiplication | 10, 5 | 50 |
| Division | 10, 5 | 2 |
| Percentage | 20, 50 | 10 |
| Square Root | 25 | 5 |
| Power | 2, 3 | 8 |
| Modulus | 10, 3 | 1 |

Note: Percentage calculates num1 percent of num2.

## 8. Input Validation
The API validates incoming request data. It handles missing parameters, invalid data types, null values, empty request bodies, and non-numeric inputs.

## 9. Error Handling
| Error Scenario | Status Code | Error Code |
|---|---|---|
| Invalid input | 400 | INVALID_INPUT |
| Division by zero | 400 | DIVISION_BY_ZERO |
| Negative square root | 400 | INVALID_SQUARE_ROOT |
| Modulus by zero | 400 | MODULUS_BY_ZERO |
| Incorrect endpoint | 404 | Not Found |
| Incorrect HTTP method | 405 | Method Not Allowed |

## 10. Running the Project
Install dependencies:
```bash
pip install -r requirements.txt
```

Start the server:
```bash
uvicorn app.main:app --reload
```

Open Swagger documentation:
http://127.0.0.1:8000/docs

## 11. Testing
Automated testing using Pytest:
- Total test cases: 20
- Passed: 20
- Failed: 0

Postman testing covered all eight operations and four invalid-input scenarios.

## 12. Conclusion
The Calculator REST API provides mathematical operations with input validation and error handling. The application was tested using Pytest and Postman, and all recorded test cases passed.

## 13. GitHub Repository
https://github.com/gouthamreddy3/API-Development
