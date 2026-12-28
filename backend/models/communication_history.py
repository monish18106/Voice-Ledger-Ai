# required imports

from __future__ import annotations

from datetime import datetime
from uuid import UUID

from sqlalchemy import DateTime
from sqlalchemy import Enum
from sqlalchemy import ForeignKey
from sqlalchemy import JSON
from sqlalchemy import String
from sqlalchemy import Text
from sqlalchemy import text

from sqlalchemy.dialects.postgresql import UUID as PGUUID

from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column

from sqlalchemy.sql import func

from database.base import Base

from models.enums import CommunicationSource
from models.enums import AIProcessingStatus


class CommunicationHistory(Base):

    __tablename__ = "communication_history"

    id: Mapped[UUID] = mapped_column(
        PGUUID(as_uuid=True),
        primary_key=True,
        server_default=text("gen_random_uuid()"),
    )

    source: Mapped[CommunicationSource] = mapped_column(
        Enum(
            CommunicationSource,
            name="communication_source",
            values_callable=lambda enum: [e.value for e in enum],
        ),
        nullable=False,
    )

    phone_number: Mapped[str | None] = mapped_column(
        String(20),
        nullable=True,
    )

    customer_name: Mapped[str | None] = mapped_column(
        String(150),
        nullable=True,
    )

    transcript: Mapped[str] = mapped_column(
        Text,
        nullable=False,
    )

    ai_status: Mapped[AIProcessingStatus] = mapped_column(
        Enum(
            AIProcessingStatus,
            name="ai_processing_status",
            values_callable=lambda enum: [e.value for e in enum],
        ),
        nullable=False,
        default=AIProcessingStatus.PROCESSING,
    )

    ai_response: Mapped[dict | None] = mapped_column(
        JSON,
        nullable=True,
    )

    order_id: Mapped[UUID | None] = mapped_column(
        PGUUID(as_uuid=True),
        ForeignKey(
            "orders.id",
            ondelete="SET NULL",
        ),
        nullable=True,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )