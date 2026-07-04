import uuid

from sqlalchemy import Column, String, Text, DateTime, Boolean, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func

from backend.database.database import Base


class ExceptionRecord(Base):
    __tablename__ = "exception_queue"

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

    reason_code = Column(
        String(100),
        nullable=False,
    )

    severity = Column(
        String(50),
        nullable=False,
        default="HIGH",
    )

    exception_type = Column(
        String(100),
        nullable=False,
    )

    status = Column(
        String(50),
        nullable=False,
        default="OPEN",
    )

    detected_by = Column(
        String(100),
        nullable=False,
    )

    assigned_to = Column(
        String(255),
        nullable=True,
    )

    resolution = Column(
        Text,
        nullable=True,
    )

    is_resolved = Column(
        Boolean,
        default=False,
    )

    resolved_by = Column(
        String(255),
        nullable=True,
    )

    resolved_at = Column(
        DateTime(timezone=True),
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

    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )