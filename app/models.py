from typing import Optional
from sqlmodel import SQLModel, Field
from datetime import datetime


class History(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    a: float
    b: float
    operation: str
    result: float
    timestamp: datetime = Field(default_factory=datetime.utcnow)


# future: User model can be added here