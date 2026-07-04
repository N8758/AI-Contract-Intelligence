from typing import List
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.database.session import get_db
from backend.models.exception import ExceptionRecord
from backend.schemas.exception_schema import ExceptionResponse

router = APIRouter()


@router.get("/", response_model=List[ExceptionResponse])
def get_exceptions(db: Session = Depends(get_db)):
    return (
        db.query(ExceptionRecord)
        .order_by(ExceptionRecord.created_at.desc())
        .all()
    )


@router.get("/{exception_id}", response_model=ExceptionResponse)
def get_exception(exception_id: UUID, db: Session = Depends(get_db)):
    exception = (
        db.query(ExceptionRecord)
        .filter(ExceptionRecord.id == exception_id)
        .first()
    )

    if exception is None:
        raise HTTPException(
            status_code=404,
            detail="Exception not found."
        )

    return exception