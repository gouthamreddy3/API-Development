# Digital Clock API

## Overview
A REST API that provides the current date and time with timezone selection and different time formats.

## Features
- Get current date and time
- Get date and time for a selected timezone
- Support for 12-hour format
- Support for 24-hour format
- Invalid timezone error handling

## Technologies
- Python
- FastAPI
- Uvicorn
- Pytest

## Installation
```powershell
pip install -r requirements.txt
```

## Run the API
```powershell
uvicorn app.main:app --reload --port 8001
```

## API URLs
- Welcome: http://127.0.0.1:8001/
- Current date and time: http://127.0.0.1:8001/api/clock
- Current clock: http://127.0.0.1:8001/api/clock/current
- Timezone: http://127.0.0.1:8001/api/clock/timezone?timezone=Asia/Kolkata
- 12-hour format: http://127.0.0.1:8001/api/clock/format/12h
- 24-hour format: http://127.0.0.1:8001/api/clock/format/24h
- Swagger Docs: http://127.0.0.1:8001/docs

## Testing
Run automated tests using:
```powershell
$env:PYTHONPATH = "."
pytest -v
```

Result: 9 tests passed.

## Documentation
See API-Documentation.md for complete API details.
