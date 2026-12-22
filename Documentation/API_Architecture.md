# API Architecture

## Overview
API architecture describes how different components communicate through an API.

## Main Components
1. Client: Sends requests to the API.
2. API Endpoint: Receives client requests.
3. Application Logic: Processes the request.
4. Response: Returns the result to the client.

## Request and Response Flow
1. Client sends an HTTP request.
2. API receives the request.
3. Application processes the request.
4. API sends an HTTP response.
5. Client receives the response.

## Technologies Used
- Python: Programming language.
- FastAPI: API development framework.
- Pydantic: Request data validation.
- Uvicorn: ASGI server.
- Pytest: Automated testing framework.
- Postman: API testing tool.

##  Architecture Diagram

The following diagram shows how the client communicates with the FastAPI applications.

```mermaid
flowchart TD
    A[Client - Postman / Browser] --> B[HTTP Request]
    B --> C[FastAPI Application]
    C --> D[API Endpoint]
    D --> E[Request Validation]
    E --> F{API Type}
    F -->|Calculator API| G[Calculator Operations]
    F -->|Digital Clock API| H[Date, Time and Timezone Logic]
    G --> I[JSON Response]
    H --> I
    I --> J[HTTP Status Code and Response]
    J --> A
```

## Architecture Components

1. Client: Sends API requests using Postman or a browser.
2. FastAPI Application: Receives and manages HTTP requests.
3. API Endpoint: Identifies the requested operation.
4. Request Validation: Checks the incoming request data.
5. Application Logic: Performs calculator operations or retrieves date and time.
6. JSON Response: Returns the result with an HTTP status code.
