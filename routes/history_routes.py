from fastapi import APIRouter, HTTPException
from app.models import History
from app.db import engine
from sqlmodel import Session, select
from typing import List


router = APIRouter(prefix="/api", tags=["history"])


@router.get("/history", response_model=List[History])
def get_history():
    with Session(engine) as session:
        query = select(History).order_by(History.id.desc())
        rows = session.exec(query).all()
        return rows


@router.delete("/history")
def clear_history():
    with Session(engine) as session:
        statement = select(History)
        records = session.exec(statement).all()
        for record in records:
            session.delete(record)
        session.commit()
        return {"status": "success", "message": "All records deleted"}


@router.delete("/history/{record_id}")
def delete_record(record_id: int):
    with Session(engine) as session:
        record = session.get(History, record_id)
        if not record:
            raise HTTPException(status_code=404, detail="Record not found")
        session.delete(record)
        session.commit()
        return {"status": "success", "message": "Record deleted"}


@router.put("/history/{record_id}")
def update_record(record_id: int, payload: History):
    with Session(engine) as session:
        record = session.get(History, record_id)
        if not record:
            raise HTTPException(status_code=404, detail="Record not found")
        record.a = payload.a
        record.b = payload.b
        record.operation = payload.operation
        record.result = payload.result
        session.add(record)
        session.commit()
        session.refresh(record)
        return {"status": "success", "data": record}
