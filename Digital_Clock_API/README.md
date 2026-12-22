# Digital Clock API

## Overview
A simple REST API that provides the current date and time in Indian Standard Time (IST).

## Features
- Get current date
- Get current time
- IST timezone support
- REST API endpoints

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
- Clock: http://127.0.0.1:8001/api/clock
- Swagger Docs: http://127.0.0.1:8001/docs

## Testing
Run automated tests using:
```powershell
$env:PYTHONPATH = "."
pytest -v
```

Result: 4 tests passed.

## Documentation
See API-Documentation.md for complete API details.
