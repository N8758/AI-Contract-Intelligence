from uuid import UUID
from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict


class AuditBase(BaseModel):
    contract_id: UUID

    agent_name: str
    agent_role: str

    action: str
    status: str

    reason_code: Optional[str] = None

    model_name: Optional[str] = None
    prompt_version: Optional[str] = None

    tokens_input: float = 0
    tokens_output: float = 0
    total_tokens: float = 0

    cost_usd: float = 0
    latency_ms: float = 0
    retries: float = 0

    input_hash: Optional[str] = None
    output_hash: Optional[str] = None

    details: Optional[str] = None


class AuditCreate(AuditBase):
    pass


class AuditUpdate(BaseModel):
    agent_name: Optional[str] = None
    agent_role: Optional[str] = None

    action: Optional[str] = None
    status: Optional[str] = None

    reason_code: Optional[str] = None

    model_name: Optional[str] = None
    prompt_version: Optional[str] = None

    tokens_input: Optional[float] = None
    tokens_output: Optional[float] = None
    total_tokens: Optional[float] = None

    cost_usd: Optional[float] = None
    latency_ms: Optional[float] = None
    retries: Optional[float] = None

    input_hash: Optional[str] = None
    output_hash: Optional[str] = None

    details: Optional[str] = None


class AuditResponse(AuditBase):
    id: UUID
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)