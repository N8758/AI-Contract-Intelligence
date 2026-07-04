from uuid import UUID
from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict


class ExceptionBase(BaseModel):
    contract_id: UUID

    reason_code: str
    severity: str = "HIGH"
    exception_type: str

    status: str = "OPEN"

    detected_by: str

    assigned_to: Optional[str] = None

    resolution: Optional[str] = None

    is_resolved: bool = False

    resolved_by: Optional[str] = None
    resolved_at: Optional[datetime] = None

    details: Optional[str] = None


class ExceptionCreate(ExceptionBase):
    pass


class ExceptionUpdate(BaseModel):
    reason_code: Optional[str] = None
    severity: Optional[str] = None
    exception_type: Optional[str] = None

    status: Optional[str] = None

    detected_by: Optional[str] = None

    assigned_to: Optional[str] = None

    resolution: Optional[str] = None

    is_resolved: Optional[bool] = None

    resolved_by: Optional[str] = None
    resolved_at: Optional[datetime] = None

    details: Optional[str] = None


class ExceptionResponse(ExceptionBase):
    id: UUID
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)