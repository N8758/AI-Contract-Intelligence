from uuid import UUID
from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict


class ContractBase(BaseModel):
    organization_id: UUID
    contract_number: str
    vendor_name: str
    contract_title: str
    contract_type: str
    source_type: str

    source_file: Optional[str] = None
    owner: Optional[str] = None

    status: str = "draft"
    approval_status: str = "pending"
    review_status: str = "not_reviewed"

    risk_level: Optional[str] = None
    confidence_score: float = 0.0

    contract_value: float = 0.0
    currency: str = "USD"

    effective_date: Optional[datetime] = None
    expiry_date: Optional[datetime] = None

    summary: Optional[str] = None
    worker_output: Optional[str] = None
    verifier_output: Optional[str] = None

    notes: Optional[str] = None

    prompt_injection_detected: bool = False
    exception_reason: Optional[str] = None


class ContractCreate(ContractBase):
    pass


class ContractUpdate(BaseModel):
    vendor_name: Optional[str] = None
    contract_title: Optional[str] = None
    contract_type: Optional[str] = None
    source_type: Optional[str] = None
    source_file: Optional[str] = None
    owner: Optional[str] = None

    status: Optional[str] = None
    approval_status: Optional[str] = None
    review_status: Optional[str] = None

    risk_level: Optional[str] = None
    confidence_score: Optional[float] = None

    contract_value: Optional[float] = None
    currency: Optional[str] = None

    effective_date: Optional[datetime] = None
    expiry_date: Optional[datetime] = None

    summary: Optional[str] = None
    worker_output: Optional[str] = None
    verifier_output: Optional[str] = None

    notes: Optional[str] = None

    prompt_injection_detected: Optional[bool] = None
    exception_reason: Optional[str] = None


class ContractResponse(ContractBase):
    id: UUID
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)