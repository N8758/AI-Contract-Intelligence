from typing import List
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from backend.database.session import get_db
from backend.models.audit import Audit
from backend.schemas.audit_schema import (
    AuditCreate,
    AuditUpdate,
    AuditResponse,
)

router = APIRouter()


@router.post("/", response_model=AuditResponse, status_code=status.HTTP_201_CREATED)
def create_audit(payload: AuditCreate, db: Session = Depends(get_db)):
    audit = Audit(**payload.model_dump())
    db.add(audit)
    db.commit()
    db.refresh(audit)
    return audit


@router.get("/", response_model=List[AuditResponse])
def get_audits(db: Session = Depends(get_db)):
    return db.query(Audit).order_by(Audit.created_at.desc()).all()


@router.get("/{audit_id}", response_model=AuditResponse)
def get_audit(audit_id: UUID, db: Session = Depends(get_db)):
    audit = db.query(Audit).filter(Audit.id == audit_id).first()
    if not audit:
        raise HTTPException(status_code=404, detail="Audit record not found.")
    return audit


@router.put("/{audit_id}", response_model=AuditResponse)
def update_audit(audit_id: UUID, payload: AuditUpdate, db: Session = Depends(get_db)):
    audit = db.query(Audit).filter(Audit.id == audit_id).first()
    if not audit:
        raise HTTPException(status_code=404, detail="Audit record not found.")

    for key, value in payload.model_dump(exclude_unset=True).items():
        setattr(audit, key, value)

    db.commit()
    db.refresh(audit)
    return audit


@router.delete("/{audit_id}")
def delete_audit(audit_id: UUID, db: Session = Depends(get_db)):
    audit = db.query(Audit).filter(Audit.id == audit_id).first()
    if not audit:
        raise HTTPException(status_code=404, detail="Audit record not found.")

    db.delete(audit)
    db.commit()

    return {
        "success": True,
        "message": "Audit record deleted successfully."
    }
