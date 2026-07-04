from uuid import UUID
from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict


class TraceBase(BaseModel):
    contract_id: UUID

    trace_id: str

    agent_name: str
    agent_role: str

    model_name: Optional[str] = None
    prompt_version: Optional[str] = None

    step_number: int

    input_hash: Optional[str] = None
    output_hash: Optional[str] = None

    input_tokens: int = 0
    output_tokens: int = 0
    total_tokens: int = 0

    latency_ms: float = 0
    cost_usd: float = 0

    retry_count: int = 0

    status: str = "SUCCESS"

    error_message: Optional[str] = None

    agent_metadata: Optional[str] = None


class TraceCreate(TraceBase):
    pass


class TraceUpdate(BaseModel):
    agent_name: Optional[str] = None
    agent_role: Optional[str] = None

    model_name: Optional[str] = None
    prompt_version: Optional[str] = None

    step_number: Optional[int] = None

    input_hash: Optional[str] = None
    output_hash: Optional[str] = None

    input_tokens: Optional[int] = None
    output_tokens: Optional[int] = None
    total_tokens: Optional[int] = None

    latency_ms: Optional[float] = None
    cost_usd: Optional[float] = None

    retry_count: Optional[int] = None

    status: Optional[str] = None

    error_message: Optional[str] = None

    agent_metadata: Optional[str] = None


class TraceResponse(TraceBase):
    id: UUID
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)