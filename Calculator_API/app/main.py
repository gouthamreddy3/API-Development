from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field
import math

app = FastAPI(
    title="Calculator API",
    description="REST API for eight calculator operations",
    version="1.0.0"
)

class CalculatorInput(BaseModel):
    num1: float = Field(allow_inf_nan=False)
    num2: float = Field(allow_inf_nan=False)

class SquareRootInput(BaseModel):
    num1: float = Field(allow_inf_nan=False)

@app.exception_handler(RequestValidationError)
async def validation_handler(request: Request, exc: RequestValidationError):
    return JSONResponse(
        status_code=400,
        content={
            "success": False,
            "error": {
                "code": "INVALID_INPUT",
                "message": "Please provide valid numeric input"
            }
        }
    )

@app.get("/")
def home():
    return {"success": True, "message": "Calculator API is running"}

@app.post("/api/calculator/add")
def add(data: CalculatorInput):
    return {
        "success": True,
        "operation": "addition",
        "num1": data.num1,
        "num2": data.num2,
        "result": data.num1 + data.num2
    }

@app.post("/api/calculator/subtract")
def subtract(data: CalculatorInput):
    return {
        "success": True,
        "operation": "subtraction",
        "num1": data.num1,
        "num2": data.num2,
        "result": data.num1 - data.num2
    }

@app.post("/api/calculator/multiply")
def multiply(data: CalculatorInput):
    return {
        "success": True,
        "operation": "multiplication",
        "num1": data.num1,
        "num2": data.num2,
        "result": data.num1 * data.num2
    }

@app.post("/api/calculator/divide")
def divide(data: CalculatorInput):
    if data.num2 == 0:
        return JSONResponse(
            status_code=400,
            content={
                "success": False,
                "error": {
                    "code": "DIVISION_BY_ZERO",
                    "message": "Division by zero is not allowed"
                }
            }
        )
    return {
        "success": True,
        "operation": "division",
        "num1": data.num1,
        "num2": data.num2,
        "result": data.num1 / data.num2
    }

@app.post("/api/calculator/percentage")
def percentage(data: CalculatorInput):
    return {
        "success": True,
        "operation": "percentage",
        "num1": data.num1,
        "num2": data.num2,
        "result": (data.num1 * data.num2) / 100
    }

@app.post("/api/calculator/sqrt")
def square_root(data: SquareRootInput):
    if data.num1 < 0:
        return JSONResponse(
            status_code=400,
            content={
                "success": False,
                "error": {
                    "code": "INVALID_SQUARE_ROOT",
                    "message": "Square root of a negative number is not allowed"
                }
            }
        )
    return {
        "success": True,
        "operation": "square_root",
        "num1": data.num1,
        "result": math.sqrt(data.num1)
    }

@app.post("/api/calculator/power")
def power(data: CalculatorInput):
    try:
        result = data.num1 ** data.num2
        if not math.isfinite(result):
            raise ValueError()
        return {
            "success": True,
            "operation": "power",
            "num1": data.num1,
            "num2": data.num2,
            "result": result
        }
    except (OverflowError, ValueError):
        return JSONResponse(
            status_code=400,
            content={
                "success": False,
                "error": {
                    "code": "INVALID_RESULT",
                    "message": "The calculation produced an invalid result"
                }
            }
        )

@app.post("/api/calculator/modulus")
def modulus(data: CalculatorInput):
    if data.num2 == 0:
        return JSONResponse(
            status_code=400,
            content={
                "success": False,
                "error": {
                    "code": "MODULUS_BY_ZERO",
                    "message": "Modulus by zero is not allowed"
                }
            }
        )
    return {
        "success": True,
        "operation": "modulus",
        "num1": data.num1,
        "num2": data.num2,
        "result": data.num1 % data.num2
    }
