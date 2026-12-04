import uuid
from sqlalchemy import (
    Column,
    String,
    Text,
    DateTime,
    Float,
    Boolean,
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy import ForeignKey
from sqlalchemy.sql import func

from backend.database.database import Base


class Contract(Base):
    __tablename__ = "contracts"

    id = Column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
        index=True,
    )

    organization_id = Column(
        UUID(as_uuid=True),
        ForeignKey("organizations.id"),
        nullable=False,
        index=True,
    )

    contract_number = Column(
        String(100),
        unique=True,
        nullable=False,
        index=True,
    )

    vendor_name = Column(
        String(255),
        nullable=False,
        index=True,
    )

    contract_title = Column(
        String(255),
        nullable=False,
    )

    contract_type = Column(
        String(100),
        nullable=False,
    )

    source_type = Column(
        String(50),
        nullable=False,
    )

    source_file = Column(
        String(500),
        nullable=True,
    )

    owner = Column(
        String(255),
        nullable=True,
    )

    status = Column(
        String(50),
        nullable=False,
        default="draft",
    )

    approval_status = Column(
        String(50),
        nullable=False,
        default="pending",
    )

    review_status = Column(
        String(50),
        nullable=False,
        default="not_reviewed",
    )

    risk_level = Column(
        String(50),
        nullable=True,
    )

    confidence_score = Column(
        Float,
        default=0.0,
    )

    contract_value = Column(
        Float,
        default=0.0,
    )

    currency = Column(
        String(20),
        default="USD",
    )

    effective_date = Column(
        DateTime(timezone=True),
        nullable=True,
    )

    expiry_date = Column(
        DateTime(timezone=True),
        nullable=True,
    )

    summary = Column(
        Text,
        nullable=True,
    )

    worker_output = Column(
        Text,
        nullable=True,
    )

    verifier_output = Column(
        Text,
        nullable=True,
    )

    notes = Column(
        Text,
        nullable=True,
    )

    prompt_injection_detected = Column(
        Boolean,
        default=False,
    )

    exception_reason = Column(
        String(255),
        nullable=True,
    )

    owner_id = Column(
        UUID(as_uuid=True),
        nullable=True,
    )

    created_by = Column(
        UUID(as_uuid=True),
        nullable=True,
    )

    updated_by = Column(
        UUID(as_uuid=True),
        nullable=True,
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )