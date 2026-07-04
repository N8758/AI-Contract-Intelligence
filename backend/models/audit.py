import uuid

from sqlalchemy import Column, String, Text, DateTime, Float, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func

from backend.database.database import Base


class Audit(Base):
    __tablename__ = "audit_logs"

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

    agent_name = Column(
        String(100),
        nullable=False,
    )

    agent_role = Column(
        String(100),
        nullable=False,
    )

    action = Column(
        String(255),
        nullable=False,
    )

    status = Column(
        String(100),
        nullable=False,
    )

    reason_code = Column(
        String(100),
        nullable=True,
    )

    model_name = Column(
        String(100),
        nullable=True,
    )

    prompt_version = Column(
        String(50),
        nullable=True,
    )

    tokens_input = Column(
        Float,
        default=0,
    )

    tokens_output = Column(
        Float,
        default=0,
    )

    total_tokens = Column(
        Float,
        default=0,
    )

    cost_usd = Column(
        Float,
        default=0,
    )

    latency_ms = Column(
        Float,
        default=0,
    )

    retries = Column(
        Float,
        default=0,
    )

    input_hash = Column(
        String(255),
        nullable=True,
    )

    output_hash = Column(
        String(255),
        nullable=True,
    )

    details = Column(
        Text,
        nullable=True,
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )