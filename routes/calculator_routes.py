from fastapi import APIRouter, HTTPException
from app.schemas import CalcRequest
from app.models import History
from app.db import engine
from sqlmodel import Session


router = APIRouter(prefix="/api", tags=["calculator"])


@router.post("/calculate-save")
def calculate_and_save(data: CalcRequest):
    # basic validation
    if data.operation not in ["add", "subtract", "multiply", "divide", "modulus", "power"]:
        raise HTTPException(status_code=400, detail="Invalid operation")

    # compute
    if data.operation == "add":
        result = data.a + data.b
    elif data.operation == "subtract":
        result = data.a - data.b
    elif data.operation == "multiply":
        result = data.a * data.b
    elif data.operation == "divide":
        if data.b == 0:
            raise HTTPException(status_code=400, detail="Division by zero")
        result = data.a / data.b
    elif data.operation == "modulus":
        result = data.a % data.b
    elif data.operation == "power":
        result = data.a ** data.b

    record = History(a=data.a, b=data.b, operation=data.operation, result=result)

    with Session(engine) as session:
        session.add(record)
        session.commit()
        session.refresh(record)

    return {"status": "success", "data": record}


@router.get("/operations")
def get_operations():
    return ["add", "subtract", "multiply", "divide", "modulus", "power"]