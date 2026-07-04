from typing import List
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from backend.database.session import get_db
from backend.models.approval import Approval
from backend.schemas.approval_schema import (
    ApprovalCreate,
    ApprovalUpdate,
    ApprovalResponse,
)

router = APIRouter()


@router.post("/", response_model=ApprovalResponse, status_code=status.HTTP_201_CREATED)
def create_approval(payload: ApprovalCreate, db: Session = Depends(get_db)):
    approval = Approval(**payload.model_dump())
    db.add(approval)
    db.commit()
    db.refresh(approval)
    return approval


@router.get("/", response_model=List[ApprovalResponse])
def get_approvals(db: Session = Depends(get_db)):
    return db.query(Approval).order_by(Approval.created_at.desc()).all()


@router.get("/{approval_id}", response_model=ApprovalResponse)
def get_approval(approval_id: UUID, db: Session = Depends(get_db)):
    approval = db.query(Approval).filter(Approval.id == approval_id).first()
    if not approval:
        raise HTTPException(status_code=404, detail="Approval not found.")
    return approval


@router.put("/{approval_id}", response_model=ApprovalResponse)
def update_approval(
    approval_id: UUID,
    payload: ApprovalUpdate,
    db: Session = Depends(get_db),
):
    approval = db.query(Approval).filter(Approval.id == approval_id).first()
    if not approval:
        raise HTTPException(status_code=404, detail="Approval not found.")

    for key, value in payload.model_dump(exclude_unset=True).items():
        setattr(approval, key, value)

    db.commit()
    db.refresh(approval)
    return approval


@router.delete("/{approval_id}")
def delete_approval(approval_id: UUID, db: Session = Depends(get_db)):
    approval = db.query(Approval).filter(Approval.id == approval_id).first()
    if not approval:
        raise HTTPException(status_code=404, detail="Approval not found.")

    db.delete(approval)
    db.commit()

    return {
        "success": True,
        "message": "Approval deleted successfully."
    }
