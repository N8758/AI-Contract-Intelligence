import uuid

from sqlalchemy import Column, String, Integer, Float, DateTime, Text, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func

from backend.database.database import Base


class AgentTrace(Base):
    __tablename__ = "agent_traces"

    id = Column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
        index=True,
    )

    contract_id = Column(
        UUID(as_uuid=True),
        ForeignKey("contracts.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    trace_id = Column(
        String(100),
        unique=True,
        nullable=False,
        index=True,
    )

    agent_name = Column(
        String(100),
        nullable=False,
    )

    agent_role = Column(
        String(100),
        nullable=False,
    )

    model_name = Column(
        String(100),
        nullable=True,
    )

    prompt_version = Column(
        String(50),
        nullable=True,
    )

    step_number = Column(
        Integer,
        nullable=False,
    )

    input_hash = Column(
        String(255),
        nullable=True,
    )

    output_hash = Column(
        String(255),
        nullable=True,
    )

    input_tokens = Column(
        Integer,
        default=0,
    )

    output_tokens = Column(
        Integer,
        default=0,
    )

    total_tokens = Column(
        Integer,
        default=0,
    )

    latency_ms = Column(
        Float,
        default=0,
    )

    cost_usd = Column(
        Float,
        default=0,
    )

    retry_count = Column(
        Integer,
        default=0,
    )

    status = Column(
        String(50),
        nullable=False,
        default="SUCCESS",
    )

    error_message = Column(
        Text,
        nullable=True,
    )

    agent_metadata = Column(
        Text,
        nullable=True,
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )