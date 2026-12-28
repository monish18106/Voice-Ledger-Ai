# required imports

from __future__ import annotations

from datetime import datetime
from uuid import UUID
from sqlalchemy import text
from sqlalchemy import DateTime, Enum, ForeignKey, Integer, Text, UniqueConstraint
from sqlalchemy.dialects.postgresql import UUID as PGUUID
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func

from database.base import Base
from models.enums import CallStatus


class Call(Base):
    __tablename__ = "calls"

    __table_args__ = (
        UniqueConstraint(
            "provider_name",
            "provider_call_id",
            name="unique_provider_call",
        ),
    )

    id: Mapped[UUID] = mapped_column(
    PGUUID(as_uuid=True),
    primary_key=True,
    server_default=text("gen_random_uuid()"),
)

    provider_name: Mapped[str] = mapped_column(
        Text,
        nullable=False,
    )

    provider_call_id: Mapped[str] = mapped_column(
        Text,
        nullable=False,
        index=True,
    )

    caller_number: Mapped[str] = mapped_column(
        Text,
        nullable=False,
    )

    receiver_number: Mapped[str] = mapped_column(
        Text,
        nullable=False,
    )

    recording_url: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    transcript: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    call_status: Mapped[CallStatus] = mapped_column(
    Enum(
        CallStatus,
        name="call_status",
        values_callable=lambda enum: [e.value for e in enum],
    ),
    nullable=False,
    )

    start_time: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )

    end_time: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )

    duration_seconds: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True,
    )

    customer_id: Mapped[UUID | None] = mapped_column(
    PGUUID(as_uuid=True),
    ForeignKey("customers.id", ondelete="SET NULL"),
    nullable=True,
)

    customer = relationship("Customer")

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )