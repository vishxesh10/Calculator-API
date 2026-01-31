from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class CalcRequest(BaseModel):
    a: float
    b: float
    operation: str


class HistoryResponse(BaseModel):
    id: int
    a: float
    b: float
    operation: str
    result: float
    timestamp: datetime

    class Config:
        from_attributes = True