from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from backend.database.session import get_db
from backend.models.trace import AgentTrace

router = APIRouter()


@router.get("/")
def get_traces(db: Session = Depends(get_db)):
    traces = (
        db.query(AgentTrace)
        .order_by(AgentTrace.created_at.desc())
        .all()
    )

    return traces