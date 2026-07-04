from uuid import UUID
from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict


class ApprovalBase(BaseModel):
    contract_id: UUID
    reviewer_id: Optional[UUID] = None

    approval_level: str = "Level 1"
    approval_role: str = "Reviewer"

    status: str = "Pending"

    decision: Optional[str] = None
    comments: Optional[str] = None

    approved_at: Optional[datetime] = None


class ApprovalCreate(ApprovalBase):
    pass


class ApprovalUpdate(BaseModel):
    approval_level: Optional[str] = None
    approval_role: Optional[str] = None

    status: Optional[str] = None
    decision: Optional[str] = None
    comments: Optional[str] = None

    approved_at: Optional[datetime] = None


class ApprovalResponse(ApprovalBase):
    id: UUID
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)